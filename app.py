from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import os
import hashlib
import threading
from datetime import datetime, timedelta
import smtplib
import ssl
import random
from email.message import EmailMessage
import pandas as pd
from recommender import get_search_results, get_recommendations, initialize_model, evaluate_recommendations, get_search_results_with_ap, preprocess_text, preprocess_description_text
from fix_db import get_evaluation_from_db, save_evaluation_to_db, get_map_overall, get_all_evaluations, create_evaluations_table, populate_all_evaluations, get_ground_truth_from_db, calculate_ap_from_db, migrate_evaluations_table
from batik_model import BatikData
from db_adapter import DB_CONFIG, DATABASE_ERROR_CLASSES, DATABASE_INTEGRITY_ERROR_CLASSES, connect_database, get_db_backend, using_sqlite



from add_watermarks_helper import add_watermark_to_file


def load_env_file(env_path='.env'):
    if not os.path.exists(env_path):
        return

    try:
        with open(env_path, 'r', encoding='utf-8') as env_file:
            for raw_line in env_file:
                line = raw_line.strip()
                if not line or line.startswith('#') or '=' not in line:
                    continue

                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")

                if key:
                    os.environ[key] = value
    except OSError:
        pass


load_env_file()

app = Flask(__name__)
app.secret_key = "secret_key_aman_123"
app.config['UPLOAD_FOLDER'] = 'static/image'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SMTP_EMAIL'] = os.getenv('SMTP_EMAIL', '')
app.config['SMTP_APP_PASSWORD'] = os.getenv('SMTP_APP_PASSWORD', '')
app.config['SMTP_SERVER'] = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
app.config['SMTP_PORT'] = int(os.getenv('SMTP_PORT', '465'))
app.jinja_env.auto_reload = True

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])


# ================= DATABASE =================

DEFAULT_SUPERADMIN_USERNAME = os.getenv("SUPERADMIN_USERNAME", "superadmin")
DEFAULT_SUPERADMIN_EMAIL = os.getenv("SUPERADMIN_EMAIL", "superadmin@batik.local")
DEFAULT_SUPERADMIN_PASSWORD = os.getenv("SUPERADMIN_PASSWORD", "superadmin123")
DEFAULT_STORE_ADMIN_USERNAME = os.getenv("STORE_ADMIN_USERNAME", "admintoko")
DEFAULT_STORE_ADMIN_EMAIL = os.getenv("STORE_ADMIN_EMAIL", "admintoko@batik.local")
DEFAULT_STORE_ADMIN_PASSWORD = os.getenv("STORE_ADMIN_PASSWORD", "admintoko123")
DEFAULT_STORE_NAME = os.getenv("STORE_ADMIN_STORE_NAME", "Toko Batik Madura")
DEFAULT_STORE_ADDRESS = os.getenv("STORE_ADMIN_STORE_ADDRESS", "Tanjung Bumi, Bangkalan")


MODEL_CACHE_SIGNATURE = None
MODEL_CACHE_LOCK = threading.Lock()
RECOMMENDER_MODEL_VERSION = "v2"
DB_BOOTSTRAPPED = False
DB_BOOTSTRAP_LOCK = threading.Lock()
def _ensure_column(cursor, table_name, column_name, definition):
    if using_sqlite():
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        existing_columns = {str(column.get('name', '')) for column in columns}

        if column_name not in existing_columns:
            cursor.execute(
                f"ALTER TABLE \"{table_name}\" ADD COLUMN \"{column_name}\" {definition}"
            )
        return

    cursor.execute(
        """
        SELECT COUNT(*) AS total
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = %s
          AND TABLE_NAME = %s
          AND COLUMN_NAME = %s
        """,
        (DB_CONFIG["database"], table_name, column_name)
    )
    result = cursor.fetchone() or {}

    if int(result.get("total", 0)) == 0:
        cursor.execute(
            f"ALTER TABLE `{table_name}` ADD COLUMN `{column_name}` {definition}"
        )


def _normalize_price(raw_value):
    digits = ''.join(ch for ch in str(raw_value or '') if ch.isdigit())
    return int(digits) if digits else 0


def _ensure_default_admin_account(cursor, role, username, email, password, nama_toko, alamat_toko):
    cursor.execute(
        "SELECT id FROM admin WHERE role=%s ORDER BY id ASC LIMIT 1",
        (role,)
    )
    existing_admin = cursor.fetchone()
    if existing_admin:
        return int(existing_admin["id"])

    cursor.execute(
        """
        INSERT INTO admin
        (username, email, password_hash, role, is_active, nama_toko, alamat_toko)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            username,
            email,
            generate_password_hash(password),
            role,
            1,
            nama_toko,
            alamat_toko,
        )
    )
    return int(cursor.lastrowid)


def _seed_initial_batik_data(cursor, admin_id):
    cursor.execute("SELECT COUNT(*) AS total FROM batik")
    batik_count = cursor.fetchone() or {}
    if int(batik_count.get("total", 0)) > 0:
        return

    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Data_batik.csv")
    if not os.path.exists(csv_path):
        return

    try:
        batik_df = pd.read_csv(csv_path, sep=';').fillna('')
    except Exception as error:
        print(f"Gagal membaca data awal batik: {error}")
        return

    batik_df.columns = [str(column).strip() for column in batik_df.columns]

    rows_to_insert = []
    for _, row in batik_df.iterrows():
        nama_motif = str(row.get("Motif Batik", "")).strip()
        if not nama_motif:
            continue

        deskripsi = str(row.get("Deskripsi", "")).strip()
        rows_to_insert.append((
            nama_motif,
            str(row.get("Ukuran (Meter)", "")).strip(),
            str(row.get("Bahan Kain", "")).strip(),
            str(row.get("Jenis Pewarnaan", "")).strip(),
            str(row.get("Kualitas", "")).strip(),
            _normalize_price(row.get("Harga (rupiah)", "")),
            str(row.get("Peruntukan Umum", "")).strip(),
            str(row.get("Warna Dominan", "")).strip().rstrip('.'),
            deskripsi,
            None,
            admin_id,
            preprocess_description_text(deskripsi),
            "https://shopee.co.id/",
            "https://www.tokopedia.com/",
        ))

    if rows_to_insert:
        cursor.executemany(
            """
            INSERT INTO batik
            (nama_motif, ukuran, bahan_kain, jenis_pewarnaan, kualitas, harga, peruntukan, warna_dominan, deskripsi, image_url, admin_id, deskripsi_preprocessed, shopee_link, tokopedia_link)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            rows_to_insert
        )


def bootstrap_database():
    global DB_BOOTSTRAPPED

    if DB_BOOTSTRAPPED:
        return

    with DB_BOOTSTRAP_LOCK:
        if DB_BOOTSTRAPPED:
            return

        backend = get_db_backend()

        try:
            if backend == "mysql":
                server_conn = connect_database(include_database=False, force_backend="mysql")
                try:
                    with server_conn.cursor() as cursor:
                        cursor.execute(
                            f"CREATE DATABASE IF NOT EXISTS `{DB_CONFIG['database']}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
                        )
                finally:
                    server_conn.close()

            conn = connect_database(force_backend=backend)
            try:
                with conn.cursor() as cursor:
                    if backend == "sqlite":
                        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS admin (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                username TEXT NOT NULL UNIQUE,
                                email TEXT NOT NULL UNIQUE,
                                password_hash TEXT NOT NULL,
                                role TEXT NOT NULL,
                                is_active INTEGER NOT NULL DEFAULT 1,
                                nama_toko TEXT DEFAULT NULL,
                                alamat_toko TEXT DEFAULT NULL,
                                profile_photo TEXT DEFAULT NULL,
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            )
                            """
                        )

                        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS batik (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                nama_motif TEXT NOT NULL,
                                ukuran TEXT DEFAULT NULL,
                                bahan_kain TEXT DEFAULT NULL,
                                jenis_pewarnaan TEXT DEFAULT NULL,
                                kualitas TEXT DEFAULT NULL,
                                harga INTEGER NOT NULL DEFAULT 0,
                                peruntukan TEXT DEFAULT NULL,
                                warna_dominan TEXT DEFAULT NULL,
                                deskripsi TEXT DEFAULT NULL,
                                image_url TEXT DEFAULT NULL,
                                admin_id INTEGER NOT NULL,
                                deskripsi_preprocessed TEXT DEFAULT NULL,
                                shopee_link TEXT DEFAULT NULL,
                                tokopedia_link TEXT DEFAULT NULL,
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                FOREIGN KEY (admin_id) REFERENCES admin(id) ON DELETE CASCADE
                            )
                            """
                        )

                        _ensure_column(cursor, "admin", "is_active", "INTEGER NOT NULL DEFAULT 1")
                        _ensure_column(cursor, "admin", "profile_photo", "TEXT DEFAULT NULL")
                        _ensure_column(cursor, "batik", "deskripsi_preprocessed", "TEXT DEFAULT NULL")
                        _ensure_column(cursor, "batik", "shopee_link", "TEXT DEFAULT NULL")
                        _ensure_column(cursor, "batik", "tokopedia_link", "TEXT DEFAULT NULL")
                    else:
                        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS admin (
                                id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                                username VARCHAR(100) NOT NULL UNIQUE,
                                email VARCHAR(150) NOT NULL UNIQUE,
                                password_hash VARCHAR(255) NOT NULL,
                                role VARCHAR(50) NOT NULL,
                                is_active TINYINT(1) NOT NULL DEFAULT 1,
                                nama_toko VARCHAR(150) DEFAULT NULL,
                                alamat_toko TEXT DEFAULT NULL,
                                profile_photo VARCHAR(255) DEFAULT NULL,
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
                            """
                        )

                        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS batik (
                                id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                                nama_motif VARCHAR(150) NOT NULL,
                                ukuran VARCHAR(100) DEFAULT NULL,
                                bahan_kain VARCHAR(100) DEFAULT NULL,
                                jenis_pewarnaan VARCHAR(100) DEFAULT NULL,
                                kualitas VARCHAR(100) DEFAULT NULL,
                                harga BIGINT UNSIGNED NOT NULL DEFAULT 0,
                                peruntukan TEXT DEFAULT NULL,
                                warna_dominan VARCHAR(255) DEFAULT NULL,
                                deskripsi TEXT DEFAULT NULL,
                                image_url VARCHAR(255) DEFAULT NULL,
                                admin_id INT UNSIGNED NOT NULL,
                                deskripsi_preprocessed TEXT DEFAULT NULL,
                                shopee_link VARCHAR(255) DEFAULT NULL,
                                tokopedia_link VARCHAR(255) DEFAULT NULL,
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                CONSTRAINT fk_batik_admin FOREIGN KEY (admin_id) REFERENCES admin(id) ON DELETE CASCADE
                            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
                            """
                        )

                        _ensure_column(cursor, "admin", "is_active", "TINYINT(1) NOT NULL DEFAULT 1")
                        _ensure_column(cursor, "admin", "profile_photo", "VARCHAR(255) DEFAULT NULL")
                        _ensure_column(cursor, "batik", "deskripsi_preprocessed", "TEXT DEFAULT NULL")
                        _ensure_column(cursor, "batik", "shopee_link", "VARCHAR(255) DEFAULT NULL")
                        _ensure_column(cursor, "batik", "tokopedia_link", "VARCHAR(255) DEFAULT NULL")

                    super_admin_id = _ensure_default_admin_account(
                        cursor,
                        role="super_admin",
                        username=DEFAULT_SUPERADMIN_USERNAME,
                        email=DEFAULT_SUPERADMIN_EMAIL,
                        password=DEFAULT_SUPERADMIN_PASSWORD,
                        nama_toko="Super Admin",
                        alamat_toko="-",
                    )

                    store_admin_id = _ensure_default_admin_account(
                        cursor,
                        role="admin_toko",
                        username=DEFAULT_STORE_ADMIN_USERNAME,
                        email=DEFAULT_STORE_ADMIN_EMAIL,
                        password=DEFAULT_STORE_ADMIN_PASSWORD,
                        nama_toko=DEFAULT_STORE_NAME,
                        alamat_toko=DEFAULT_STORE_ADDRESS,
                    )

                    _seed_initial_batik_data(cursor, store_admin_id or super_admin_id)
                conn.commit()
            finally:
                conn.close()
        except DATABASE_ERROR_CLASSES as error:
            raise RuntimeError(
                f"Gagal menginisialisasi database. Detail: {error}"
            ) from error

        DB_BOOTSTRAPPED = True


def get_db():
    bootstrap_database()
    return connect_database()


def _build_batik_model_signature(all_batiks):
    if not all_batiks:
        return f"EMPTY:{RECOMMENDER_MODEL_VERSION}"

    parts = []
    for item in all_batiks:
        parts.append(
            "|".join([
                str(item.get('id', '')),
                str(item.get('nama_motif', '')),
                str(item.get('harga', '')),
                str(item.get('peruntukan', '')),
                str(item.get('bahan_kain', '')),
                str(item.get('jenis_pewarnaan', '')),
                str(item.get('warna_dominan', item.get('warna', ''))),
            ])
        )

    parts.sort()
    joined = "\n".join(parts)
    payload = f"{RECOMMENDER_MODEL_VERSION}\n{joined}"
    return hashlib.md5(payload.encode('utf-8')).hexdigest()


def ensure_recommender_model_initialized(all_batiks):
    global MODEL_CACHE_SIGNATURE

    if not all_batiks:
        return

    signature = _build_batik_model_signature(all_batiks)

    with MODEL_CACHE_LOCK:
        if MODEL_CACHE_SIGNATURE == signature:
            return

        batik_df = pd.DataFrame(all_batiks)
        batik_df['asal_daerah'] = 'Madura'
        batik_df = batik_df.rename(columns={'warna_dominan': 'warna'})

        initialize_model(batik_df)
        MODEL_CACHE_SIGNATURE = signature


def ensure_admin_status_column():
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            definition = "INTEGER NOT NULL DEFAULT 1" if using_sqlite() else "TINYINT(1) NOT NULL DEFAULT 1"
            _ensure_column(cursor, "admin", "is_active", definition)
            conn.commit()
    finally:
        conn.close()


def _clear_forgot_password_session():
    session.pop('forgot_password_email', None)
    session.pop('forgot_password_otp', None)
    session.pop('forgot_password_otp_expiry', None)
    session.pop('forgot_password_verified', None)
    session.modified = True


def send_otp_email(to_email, otp_code):
    smtp_user = (app.config.get('SMTP_EMAIL') or '').strip()
    smtp_password = (app.config.get('SMTP_APP_PASSWORD') or '').strip().replace(' ', '')
    smtp_server = (app.config.get('SMTP_SERVER') or '').strip()
    smtp_port = int(app.config.get('SMTP_PORT') or 465)

    if not smtp_user or not smtp_password:
        print("SMTP_EMAIL / SMTP_APP_PASSWORD belum di-set")
        return False

    message = EmailMessage()
    message["Subject"] = "OTP Reset Password - E-Katalog Batik"
    message["From"] = smtp_user
    message["To"] = to_email
    message.set_content(
        f"""
Halo,

Kode OTP reset password Anda adalah: {otp_code}

Kode ini berlaku selama 10 menit.
Jika Anda tidak meminta reset password, abaikan email ini.

Terima kasih.
""".strip()
    )

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
            server.login(smtp_user, smtp_password)
            server.send_message(message)
        return True
    except Exception as error:
        print(f"Gagal kirim OTP: {error}")
        return False


# ================= HELPER =================

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def save_image_with_watermark(file_storage):
    safe_name = secure_filename(file_storage.filename)
    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S%f')}_{safe_name}"
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file_storage.save(file_path)

    if not add_watermark_to_file(file_path):
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except OSError:
            pass
        return None

    return filename


def get_salam():
    hour = datetime.now().hour
    if 5 <= hour < 11:
        return "Selamat pagi"
    elif 11 <= hour < 15:
        return "Selamat siang"
    elif 15 <= hour < 18:
        return "Selamat sore"
    else:
        return "Selamat malam"


def slugify(text):
    return text.replace(' ', '-').lower()


app.jinja_env.globals.update(slugify=slugify)


# ================= WELCOME / HOME =================

@app.route("/")
def welcome():
    session.pop('katalog_evaluations', None)
    session.modified = True

    response = make_response(render_template("welcome.html"))
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


@app.route('/clear_katalog_map_session', methods=['POST'])
def clear_katalog_map_session():
    session.pop('katalog_evaluations', None)
    session.modified = True
    return ('', 204)


# ================= REGISTER =================

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        nama_toko = request.form["nama_toko"]
        alamat_toko = request.form["alamat_toko"]

        hashed_password = generate_password_hash(password)

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO admin
                    (username, email, password_hash, role, nama_toko, alamat_toko)
                    VALUES (%s,%s,%s,%s,%s,%s)
                """, (
                    username,
                    email,
                    hashed_password,
                    "admin_toko",
                    nama_toko,
                    alamat_toko
                ))
                conn.commit()
        except DATABASE_INTEGRITY_ERROR_CLASSES:
            flash("Username atau email telah digunakan, silakan gunakan yang lain", "danger")
            return render_template("register.html")
        finally:
            conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")


# ================= LOGIN =================

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        ensure_admin_status_column()

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM admin WHERE username=%s", (username,))
                user = cursor.fetchone()

            if user and check_password_hash(user["password_hash"], password):
                if user.get("role") == "admin_toko" and int(user.get("is_active", 1)) != 1:
                    flash("Akun Anda dinonaktifkan oleh super admin", "danger")
                    return render_template("login.html")

                session["login"] = True
                session.modified = True
                session["user_id"] = user["id"]
                session.modified = True
                session["role"] = user["role"]
                session.modified = True
                session["nama_toko"] = user.get("nama_toko")
                session.modified = True
                session["username"] = user.get("username")
                session.modified = True
                session["alamat_toko"] = user.get("alamat_toko")
                session.modified = True
                session["profile_photo"] = user.get("profile_photo")
                session.modified = True
                session.permanent = True
                session.modified = True

                if user["role"] == "super_admin":
                    return redirect(url_for("superadmin_dashboard"))
                else:
                    return redirect(url_for("admin_dashboard"))

            flash("Username atau password salah", "danger")
        finally:
            conn.close()

    return render_template("login.html")


@app.route("/forgot_password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()

        if not email:
            flash("Email wajib diisi", "danger")
            return render_template("forgot_password.html")

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, email FROM admin WHERE email=%s", (email,))
                user = cursor.fetchone()
        finally:
            conn.close()

        if not user:
            flash("Email tidak terdaftar", "danger")
            return render_template("forgot_password.html")

        otp_code = f"{random.randint(100000, 999999)}"
        expiry_dt = datetime.now() + timedelta(minutes=10)

        if not send_otp_email(user["email"], otp_code):
            flash("Gagal mengirim OTP. Periksa konfigurasi email server.", "danger")
            return render_template("forgot_password.html")

        session['forgot_password_email'] = user["email"]
        session['forgot_password_otp'] = otp_code
        session['forgot_password_otp_expiry'] = expiry_dt.isoformat()
        session['forgot_password_verified'] = False
        session.modified = True

        flash("OTP berhasil dikirim ke email Anda", "success")
        return redirect(url_for("verify_otp"))

    return render_template("forgot_password.html")


@app.route("/verify_otp", methods=["GET", "POST"])
def verify_otp():
    target_email = session.get('forgot_password_email')
    if not target_email:
        flash("Silakan request OTP terlebih dahulu", "warning")
        return redirect(url_for("forgot_password"))

    if request.method == "POST":
        otp_input = request.form.get("otp", "").strip()
        otp_saved = session.get('forgot_password_otp')
        expiry_text = session.get('forgot_password_otp_expiry')

        if not otp_saved or not expiry_text:
            flash("OTP tidak valid. Silakan request ulang.", "danger")
            return redirect(url_for("forgot_password"))

        try:
            expiry_dt = datetime.fromisoformat(expiry_text)
        except Exception:
            _clear_forgot_password_session()
            flash("Sesi OTP tidak valid. Silakan request ulang.", "danger")
            return redirect(url_for("forgot_password"))

        if datetime.now() > expiry_dt:
            _clear_forgot_password_session()
            flash("OTP sudah kedaluwarsa. Silakan request ulang.", "warning")
            return redirect(url_for("forgot_password"))

        if otp_input != otp_saved:
            flash("OTP salah", "danger")
            return render_template("verify_otp.html", email=target_email)

        session['forgot_password_verified'] = True
        session.modified = True
        flash("OTP valid. Silakan atur password baru.", "success")
        return redirect(url_for("reset_password"))

    return render_template("verify_otp.html", email=target_email)


@app.route("/reset_password", methods=["GET", "POST"])
def reset_password():
    target_email = session.get('forgot_password_email')
    is_verified = bool(session.get('forgot_password_verified'))

    if not target_email or not is_verified:
        flash("Akses reset password tidak valid. Silakan verifikasi OTP terlebih dahulu.", "warning")
        return redirect(url_for("forgot_password"))

    if request.method == "POST":
        new_password = request.form.get("new_password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not new_password or not confirm_password:
            flash("Password dan konfirmasi password wajib diisi", "danger")
            return render_template("reset_password.html")

        if new_password != confirm_password:
            flash("Konfirmasi password tidak cocok", "danger")
            return render_template("reset_password.html")

        if len(new_password) < 6:
            flash("Password minimal 6 karakter", "danger")
            return render_template("reset_password.html")

        new_hash = generate_password_hash(new_password)

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE admin SET password_hash=%s WHERE email=%s",
                    (new_hash, target_email)
                )
                conn.commit()
        finally:
            conn.close()

        _clear_forgot_password_session()
        flash("Password berhasil direset. Silakan login.", "success")
        return redirect(url_for("login"))

    return render_template("reset_password.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ================= ADMIN DASHBOARD =================

@app.route("/admin", methods=["GET", "POST"])
def admin_dashboard():
    if not session.get("login") or session.get("role") != "admin_toko":
        return redirect(url_for("login"))

    search_query = (request.form.get('q', '')).strip()

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            if search_query:
                keyword = f"%{search_query}%"
                cursor.execute("""
                    SELECT batik.*, admin.nama_toko
                    FROM batik
                    JOIN admin ON batik.admin_id = admin.id
                    WHERE batik.admin_id = %s
                    AND (
                        batik.nama_motif LIKE %s
                        OR batik.bahan_kain LIKE %s
                        OR batik.peruntukan LIKE %s
                        OR batik.jenis_pewarnaan LIKE %s
                        OR batik.warna_dominan LIKE %s
                        OR batik.deskripsi LIKE %s
                    )
                    ORDER BY batik.id DESC
                """, (session["user_id"], keyword, keyword, keyword, keyword, keyword, keyword))
            else:
                cursor.execute("""
                    SELECT batik.*, admin.nama_toko
                    FROM batik
                    JOIN admin ON batik.admin_id = admin.id
                    WHERE batik.admin_id = %s
                    ORDER BY batik.id DESC
                """, (session["user_id"],))

            admin_batiks = cursor.fetchall()

    finally:
        conn.close()

    batiks_scores = [(b, None) for b in admin_batiks]

    return render_template(
        "admin_dashboard.html",
        batiks_scores=batiks_scores,
        salam=get_salam(),
        nama_toko=session.get("nama_toko", "Admin"),
        search_query=search_query
    )


# ================= SUPER ADMIN =================

@app.route("/superadmin")
def superadmin_dashboard():
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    ensure_admin_status_column()

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) AS total_admin FROM admin WHERE role='admin_toko'")
            total_admin_row = cursor.fetchone() or {}

            cursor.execute("SELECT COUNT(*) AS total_produk FROM batik")
            total_produk_row = cursor.fetchone() or {}

            total_admin = int(total_admin_row.get("total_admin", 0))
            total_produk = int(total_produk_row.get("total_produk", 0))
    finally:
        conn.close()

    return render_template(
        "superadmin_home.html",
        total_admin=total_admin,
        total_produk=total_produk,
        active_menu="dashboard"
    )


@app.route("/superadmin/admins")
def superadmin_admins():
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    ensure_admin_status_column()

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, username, nama_toko, alamat_toko, is_active FROM admin WHERE role='admin_toko'"
            )
            admins = cursor.fetchall()
    finally:
        conn.close()

    return render_template("superadmin_dashboard.html", admins=admins, active_menu="admins")


@app.route("/superadmin/produk")
def superadmin_products():
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT
                    batik.id,
                    batik.image_url,
                    batik.nama_motif,
                    batik.bahan_kain,
                    batik.peruntukan,
                    batik.harga,
                    admin.nama_toko,
                    admin.username
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
                ORDER BY batik.id DESC
            """)
            products = cursor.fetchall()
    finally:
        conn.close()

    return render_template("superadmin_products.html", products=products, active_menu="products")


# ================= TAMBAH ADMIN =================

@app.route("/tambah_admin", methods=["GET", "POST"])
def tambah_admin():
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    # Clear flash messages when accessing the page
    session.pop('_flashes', None)

    # Jika method POST tapi tidak ada data form (tombol klik dari dashboard)
    if request.method == "POST" and not request.form:
        return render_template("tambah_admin.html")

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        nama_toko = request.form.get("nama_toko", "").strip()
        alamat_toko = request.form.get("alamat_toko", "").strip()

        # Validasi backend
        errors = []
        
        if not username:
            errors.append("Username wajib diisi")
        
        if not email:
            errors.append("Email wajib diisi")
        
        if not password:
            errors.append("Password wajib diisi")
        
        if not confirm_password:
            errors.append("Konfirmasi password wajib diisi")
        elif password != confirm_password:
            errors.append("Konfirmasi password tidak cocok, silah cek lagi")
        
        if not nama_toko:
            errors.append("Nama toko wajib diisi")
        
        if not alamat_toko:
            errors.append("Alamat toko wajib diisi")

        # Cek apakah username atau email sudah terdaftar
        conn = get_db()
        try:
            with conn.cursor() as cursor:
                # Cek username
                cursor.execute("SELECT id FROM admin WHERE username = %s", (username,))
                if cursor.fetchone():
                    errors.append("Username telah digunakan, silakan gunakan username lain")
                
                # Cek email
                cursor.execute("SELECT id FROM admin WHERE email = %s", (email,))
                if cursor.fetchone():
                    errors.append("Email telah digunakan, silakan gunakan email lain")
        finally:
            conn.close()

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template("tambah_admin.html", form_data={
                'username': username,
                'email': email,
                'nama_toko': nama_toko,
                'alamat_toko': alamat_toko
            })

        hashed_password = generate_password_hash(password)

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO admin
                    (username, email, password_hash, role, nama_toko, alamat_toko)
                    VALUES (%s,%s,%s,%s,%s,%s)
                """, (
                    username,
                    email,
                    hashed_password,
                    "admin_toko",
                    nama_toko,
                    alamat_toko
                ))
                conn.commit()
        except DATABASE_INTEGRITY_ERROR_CLASSES:
            flash("Username atau email telah digunakan, silakan gunakan yang lain", "danger")
            return render_template("tambah_admin.html")
        finally:
            conn.close()

        return redirect(url_for("superadmin_admins"))

    return render_template("tambah_admin.html")


# ================= KATALOG =================

@app.route("/katalog", methods=["GET", "POST"])
def katalog():
    conn = None
    bahan_options = []
    peruntukan_options = []
    all_batiks = []
    batiks_scores = []
    top10_results = []
    top10_names = []
    stores = []
    search_query = request.args.get('q', request.form.get('q', '')).strip()
    selected_bahan = request.args.get('bahan', request.form.get('bahan', '')).strip()
    selected_peruntukan = request.args.get('peruntukan', request.form.get('peruntukan', '')).strip()
    selected_harga_range = request.args.get('harga_range', request.form.get('harga_range', '')).strip()
    show_map = request.args.get('show_map', request.form.get('show_map', '')).strip()
    form_action = request.form.get('action', '').strip()
    is_search_active = bool(search_query or selected_bahan or selected_peruntukan or selected_harga_range)
    active_search_label = search_query
    evaluation_results = None
    map_overall_results = None

    session_evaluations = session.get('katalog_evaluations', {})
    session_last_feedback = session.pop('katalog_last_feedback', None)
    if not isinstance(session_evaluations, dict):
        session_evaluations = {}
        session['katalog_evaluations'] = {}
        session.modified = True

    # ================= RESET MAP SESSION =================
    clear_map = request.args.get('clear_map', request.form.get('clear_map', '')).strip()
    if clear_map == '1':
        session['katalog_evaluations'] = {}
        session.modified = True
        return redirect(url_for('katalog'))

    try:
        conn = get_db()
        with conn.cursor() as cursor:
            cursor.execute("SELECT DISTINCT bahan_kain FROM batik ORDER BY bahan_kain")
            bahan_results = cursor.fetchall()
            bahan_options = [row['bahan_kain'] for row in bahan_results if row['bahan_kain']]

            cursor.execute("SELECT DISTINCT peruntukan FROM batik ORDER BY peruntukan")
            peruntukan_results = cursor.fetchall()
            peruntukan_options = [row['peruntukan'] for row in peruntukan_results if row['peruntukan']]

            cursor.execute("""
                SELECT batik.*, admin.nama_toko, admin.alamat_toko
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
                WHERE batik.image_url IS NOT NULL AND batik.image_url != ''
            """)
            all_batiks = cursor.fetchall()

        ranking_terms = []

        def to_harga_query_token(harga_range):
            if not harga_range:
                return ""

            if harga_range == "1000000-":
                return "harga_1000000_up"

            try:
                min_price, max_price = map(int, harga_range.split('-'))
                return f"harga_{min_price}_{max_price}"
            except Exception:
                return ""

        if search_query:
            ranking_terms.append(search_query)
        if selected_bahan:
            ranking_terms.append(selected_bahan)
        if selected_peruntukan:
            ranking_terms.append(selected_peruntukan)
        harga_query_token = to_harga_query_token(selected_harga_range)
        if harga_query_token:
            ranking_terms.append(harga_query_token)

        effective_query = " ".join(ranking_terms).strip()
        if not effective_query and is_search_active:
            effective_query = "batik"

        active_search_label = search_query
        if not active_search_label:
            label_parts = []
            if selected_bahan:
                label_parts.append(f"Bahan: {selected_bahan}")
            if selected_peruntukan:
                label_parts.append(f"Peruntukan: {selected_peruntukan}")
            if selected_harga_range:
                label_parts.append(f"Harga: {selected_harga_range}")
            active_search_label = " | ".join(label_parts)
        if not active_search_label:
            active_search_label = effective_query

        # Checklist user (POST) + restore centang terakhir setelah PRG redirect (GET)
        user_selected_relevant = set(request.form.getlist("relevant_items"))
        if request.method == "GET" and is_search_active and isinstance(session_last_feedback, dict):
            restored_ids = session_last_feedback.get("selected_ids", [])
            if isinstance(restored_ids, list):
                user_selected_relevant = {str(item_id) for item_id in restored_ids}
        feedback_submitted = request.method == "POST" and form_action == "save_feedback" and is_search_active

        # ================= MODE TAMPILKAN MAP =================
        if show_map == '1':
            all_evals = list(session_evaluations.values())

            def _safe_ap_value(item):
                try:
                    return float((item or {}).get('ap_score', 0))
                except (TypeError, ValueError, AttributeError):
                    return 0.0

            map_score = (
                sum(_safe_ap_value(e) for e in all_evals) / len(all_evals)
                if all_evals else 0.0
            )

            evaluation_results = {
                "map_score": map_score,
                "ap_scores": [_safe_ap_value(e) for e in all_evals],
                "queries": all_evals,
                "num_queries": len(all_evals),
                "type": "map_overall"
            }

            map_overall_results = {
                "map_score": map_score,
                "ap_scores": [_safe_ap_value(e) for e in all_evals],
                "queries": all_evals,
                "num_queries": len(all_evals),
                "type": "map_overall"
            }

            batiks_scores = [(b, None, None, None, False) for b in all_batiks]

        # ================= MODE SEARCH =================
        elif is_search_active:
            ensure_recommender_model_initialized(all_batiks)

            results = get_search_results(effective_query, top_n=len(all_batiks))
            batiks_scores = []
            batik_by_id = {
                int(b['id']): b
                for b in all_batiks
                if b.get('id') is not None
            }
            batik_by_name = {
                b.get('nama_motif'): b
                for b in all_batiks
                if b.get('nama_motif')
            }

            # Tampilkan semua hasil ranking
            for position, res in enumerate(results, 1):
                selected_batik = None

                result_id = res.get('id')
                if result_id is not None:
                    try:
                        selected_batik = batik_by_id.get(int(result_id))
                    except (TypeError, ValueError):
                        selected_batik = None

                if selected_batik is None:
                    selected_batik = batik_by_name.get(res.get('nama_motif'))

                if selected_batik is None:
                    continue

                is_checked = str(selected_batik.get('id', '')) in user_selected_relevant
                is_match = bool(res.get('is_match', False))
                batiks_scores.append((
                    selected_batik,
                    float(res.get('cosine_score', res.get('score', 0))),
                    0,
                    position,
                    is_checked,
                    is_match
                ))

            # Pertahankan urutan dari recommender (peruntukan dulu, lalu similarity)

            # ================= AP@K DARI CHECKLIST USER =================
            # AP@K = (1/N) * Σ_{k=1..K} Precision(k) * rel(k)
            # N dihitung dari item yang dicentang user pada daftar ranking saat ini.
            displayed_ids = {
                str(item[0].get('id', ''))
                for item in batiks_scores
            }

            relevant_checked_ids = {
                str(item_id)
                for item_id in user_selected_relevant
                if str(item_id) in displayed_ids
            }

            relevant_total = len(relevant_checked_ids)

            if relevant_total == 0:
                ap_score = 0.0
            else:
                retrieved_relevant_count = 0
                precision_sum = 0.0

                for rank, item in enumerate(batiks_scores, 1):
                    item_id = str(item[0].get('id', ''))
                    rel_k = 1 if (item_id in relevant_checked_ids) else 0

                    if rel_k == 1:
                        retrieved_relevant_count += 1

                    precision_at_k = (retrieved_relevant_count / rank) if rank > 0 else 0.0
                    precision_sum += precision_at_k * rel_k

                ap_score = precision_sum / relevant_total

            # Simpan ke sesi MAP hanya saat tombol submit ditekan
            if feedback_submitted:
                evaluation_results = {
                    "ap_score": float(ap_score),
                    "query": active_search_label,
                    "num_relevant_items": int(relevant_total),
                    "type": "ap_per_query"
                }

                session_key = active_search_label or effective_query
                session_evaluations[session_key] = {
                    "query": active_search_label,
                    "ap_score": float(ap_score),
                    "num_relevant_items": int(relevant_total)
                }
                session['katalog_evaluations'] = session_evaluations
                session.modified = True

                try:
                    num_non_relevant_items = max(0, len(batiks_scores) - int(relevant_total))
                    save_evaluation_to_db(
                        session_key,
                        float(ap_score),
                        int(relevant_total),
                        int(num_non_relevant_items)
                    )
                except Exception as db_err:
                    app.logger.error(f"Failed to save evaluation to database: {db_err}")

                all_evals = list(session_evaluations.values())

                def _safe_ap_value(item):
                    try:
                        return float((item or {}).get('ap_score', 0))
                    except (TypeError, ValueError, AttributeError):
                        return 0.0

                map_score = (
                    sum(_safe_ap_value(e) for e in all_evals) / len(all_evals)
                    if all_evals else 0.0
                )
                map_overall_results = {
                    "map_score": map_score,
                    "ap_scores": [_safe_ap_value(e) for e in all_evals],
                    "queries": all_evals,
                    "num_queries": len(all_evals),
                    "type": "map_overall"
                }

                session['katalog_last_feedback'] = {
                    "evaluation_results": evaluation_results,
                    "map_overall_results": map_overall_results,
                    "selected_ids": sorted(relevant_checked_ids)
                }
                session.modified = True

                redirect_params = {}
                if search_query:
                    redirect_params['q'] = search_query
                if selected_bahan:
                    redirect_params['bahan'] = selected_bahan
                if selected_peruntukan:
                    redirect_params['peruntukan'] = selected_peruntukan
                if selected_harga_range:
                    redirect_params['harga_range'] = selected_harga_range

                return redirect(url_for('katalog', **redirect_params))

        # ================= MODE DEFAULT / FILTER =================
        else:
            batiks_scores = [(b, None, None, None, False) for b in all_batiks]

        # ================= FILTER DROPDOWN =================
        filtered_pairs = []
        for item in batiks_scores:
            batik = item[0]

            if selected_bahan and batik['bahan_kain'] != selected_bahan:
                continue
            if selected_peruntukan and batik['peruntukan'] != selected_peruntukan:
                continue
            if selected_harga_range:
                harga_raw = batik.get('harga')
                try:
                    harga = float(harga_raw)
                except (TypeError, ValueError):
                    continue

                if selected_harga_range == "1000000-":
                    if harga < 1000000:
                        continue
                else:
                    try:
                        min_price, max_price = map(int, selected_harga_range.split('-'))
                        if not (min_price <= harga <= max_price):
                            continue
                    except:
                        pass

            filtered_pairs.append(item)

        batiks_scores = filtered_pairs

        # ================= KUMPULKAN TOKO =================
        stores = []
        store_names = set()
        for item in batiks_scores:
            batik = item[0]
            if batik['nama_toko'] and batik['nama_toko'] not in store_names:
                stores.append({
                    'nama_toko': batik['nama_toko'],
                    'alamat_toko': batik.get('alamat_toko', 'Alamat tidak tersedia')
                })
                store_names.add(batik['nama_toko'])

        if is_search_active:
            top10_results = batiks_scores[:10]
        else:
            top10_results = batiks_scores
        top10_names = [item[0]['nama_motif'] for item in top10_results]

    except DATABASE_ERROR_CLASSES as e:
        app.logger.error(f"Failed to load katalog data: {e}")
        flash("Database sedang tidak tersedia. Menampilkan data kosong sementara.", "warning")

    finally:
        try:
            if conn:
                conn.close()
        except:
            pass

    if request.method == "GET" and is_search_active and show_map != '1' and isinstance(session_last_feedback, dict):
        if evaluation_results is None:
            evaluation_results = session_last_feedback.get("evaluation_results")
        if map_overall_results is None:
            map_overall_results = session_last_feedback.get("map_overall_results")

    if not is_search_active and show_map != '1':
        evaluation_results = None
        map_overall_results = None

    response = make_response(render_template(
        "katalog.html",
        batiks_scores=batiks_scores,
        top10_results=top10_results,
        top10_names=top10_names,
        bahan_options=bahan_options,
        peruntukan_options=peruntukan_options,
        search_query=search_query,
        selected_bahan=selected_bahan,
        selected_peruntukan=selected_peruntukan,
        selected_harga_range=selected_harga_range,
        is_search_active=is_search_active,
        active_search_label=active_search_label,
        stores=stores,
        evaluation_results=evaluation_results,
        map_overall_results=map_overall_results
    ))
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response
# ================= DETAIL BATIK =================

@app.route("/batik/<nama_motif>")
def detail_batik(nama_motif):
    # Convert slug back to name
    nama_motif = nama_motif.replace('-', ' ')
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT batik.*, admin.nama_toko, admin.profile_photo
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
                WHERE batik.nama_motif = %s
                ORDER BY CASE WHEN batik.image_url IS NOT NULL AND batik.image_url != '' THEN 0 ELSE 1 END,
                         batik.id DESC
                LIMIT 1
            """, (nama_motif,))
            batik = cursor.fetchone()
    finally:
        conn.close()

    if not batik:
        return "Batik not found", 404

    raw_deskripsi = batik.get('deskripsi', '')
    if raw_deskripsi:
        batik['deskripsi_preprocessed'] = preprocess_description_text(raw_deskripsi)

    # Content-based recommendations using cosine similarity
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT batik.*, admin.nama_toko
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
            """)
            all_batiks = cursor.fetchall()

        # Initialize recommendations in session if not exists
        if 'recommendations' not in session:
            session['recommendations'] = {}

        # Always recalculate recommendations with pure cosine similarity (tanpa bonus/manual override)
        ensure_recommender_model_initialized(all_batiks)
        recommended_motifs = get_recommendations(
            batik['nama_motif'],
            top_n=max(20, len(all_batiks))
        )
        tfidf_results = recommended_motifs.get('results', [])

        # Siapkan lookup motif yang punya gambar agar kartu rekomendasi selalu bisa dirender
        batik_with_image_by_name = {}
        for item in all_batiks:
            name = item.get('nama_motif')
            if not name or not item.get('image_url'):
                continue

            prev = batik_with_image_by_name.get(name)
            prev_id = int(prev.get('id', 0)) if prev and prev.get('id') is not None else 0
            curr_id = int(item.get('id', 0)) if item.get('id') is not None else 0
            if prev is None or curr_id >= prev_id:
                batik_with_image_by_name[name] = item

        recommended_data = []
        recommendations = []
        seen_recommendation_names = set()
        for rec in tfidf_results:
            rec_name = rec.get('nama_motif')
            if rec_name == batik['nama_motif']:
                continue
            if not rec_name or rec_name in seen_recommendation_names:
                continue

            target_batik = batik_with_image_by_name.get(rec_name)
            if not target_batik:
                continue

            sim_score = rec.get('similarity_score', rec.get('cosine_score', 0.0))
            sim_score = float(sim_score) if sim_score is not None else 0.0

            recommended_data.append((rec_name, sim_score))
            seen_recommendation_names.add(rec_name)

            b_with_score = dict(target_batik)
            b_with_score['similarity_score'] = sim_score
            recommendations.append(b_with_score)
            
# jumlah rekomendasi di anda suka
            if len(recommended_data) >= 4:
                break

        session['recommendations'][batik['nama_motif']] = recommended_data
        session.modified = True


    finally:
        conn.close()

    return render_template("detail_batik.html", batik=batik, recommendations=recommendations)


@app.route("/toko/<int:admin_id>")
def toko_detail(admin_id):
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT batik.*, admin.nama_toko, admin.alamat_toko
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
                WHERE batik.admin_id = %s
            """, (admin_id,))
            batiks = cursor.fetchall()

            if batiks:
                store = {
                    'nama_toko': batiks[0]['nama_toko'],
                    'alamat_toko': batiks[0]['alamat_toko']
                }
            else:
                store = None
    finally:
        conn.close()

    if not batiks:
        return "No batik found for this store", 404

    return render_template("toko_detail.html", batiks=batiks, store=store)


# ================= KONTAK =================

@app.route("/kontak")
def kontak():
    conn = None
    admins = []
    try:
        conn = get_db()
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT username, nama_toko, alamat_toko
                FROM admin
                WHERE role='admin_toko'
            """)
            admins = cursor.fetchall()
    except DATABASE_ERROR_CLASSES as e:
        app.logger.error(f"Failed to load contact admins: {e}")
    finally:
        if conn:
            conn.close()

    return render_template("kontak.html", admins=admins)


@app.route("/email")
def email_redirect():
    gmail_compose_url = (
        "https://mail.google.com/mail/?view=cm&fs=1"
        "&to=batiktanjungb@gmail.com"
        "&su=Pertanyaan%20Batik%20Tanjung%20Bumi"
    )
    return redirect(gmail_compose_url)


# ================= TAMBAH BATIK =================

@app.route("/tambah_batik", methods=["GET", "POST"])
def tambah_batik():
    if not session.get("login") or session.get("role") != "admin_toko":
        return redirect(url_for("login"))

    if request.method == "GET":
        session.pop('_flashes', None)

    if request.method == "POST":
        form_data = BatikData.from_form(request.form, admin_id=session["user_id"])

        # Validasi: Cek apakah batik sudah ada di toko ini
        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT id FROM batik 
                    WHERE nama_motif = %s AND admin_id = %s
                """, (form_data.nama_motif, session["user_id"]))
                existing_batik = cursor.fetchone()
                
                if existing_batik:
                    flash("Batik sudah ada di toko ini. Silakan memasukkan batik lain", "danger")
                    return render_template("tambah_batik.html")
        finally:
            conn.close()

        file = request.files.get("gambar")
        filename = None

        if file and allowed_file(file.filename):
            filename = save_image_with_watermark(file)
            if not filename:
                flash("Gagal menambahkan watermark pada gambar. Silakan coba gambar lain.", "danger")
                return redirect(url_for("tambah_batik"))

        # Preprocess deskripsi
        deskripsi_preprocessed = preprocess_description_text(form_data.deskripsi)
        batik_data = BatikData.from_form(
            request.form,
            admin_id=session["user_id"],
            image_url=filename,
            deskripsi_preprocessed=deskripsi_preprocessed
        )

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO batik
                    (nama_motif, ukuran, bahan_kain, jenis_pewarnaan, kualitas, harga, peruntukan, warna_dominan, deskripsi, image_url, admin_id, deskripsi_preprocessed, shopee_link, tokopedia_link)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, batik_data.to_insert_tuple())
                conn.commit()
        finally:
            conn.close()

        return redirect(url_for("admin_dashboard"))

    return render_template("tambah_batik.html")


# ================= EDIT BATIK =================

@app.route("/edit_batik/<int:id>", methods=["GET", "POST"])
def edit_batik(id):
    if not session.get("login") or session.get("role") != "admin_toko":
        return redirect(url_for("login"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:

            if request.method == "POST":
                form_data = BatikData.from_form(request.form, admin_id=session["user_id"])

                file = request.files.get("gambar")

                # Preprocess deskripsi
                deskripsi_preprocessed = preprocess_description_text(form_data.deskripsi)

                if file and allowed_file(file.filename):
                    filename = save_image_with_watermark(file)
                    if not filename:
                        flash("Gagal menambahkan watermark pada gambar. Silakan coba gambar lain.", "danger")
                        return redirect(url_for("edit_batik", id=id))

                    batik_data = BatikData.from_form(
                        request.form,
                        admin_id=session["user_id"],
                        image_url=filename,
                        deskripsi_preprocessed=deskripsi_preprocessed
                    )

                    cursor.execute("""
                        UPDATE batik SET
                        nama_motif=%s,
                        ukuran=%s,
                        deskripsi=%s,
                        bahan_kain=%s,
                        jenis_pewarnaan=%s,
                        kualitas=%s,
                        peruntukan=%s,
                        warna_dominan=%s,
                        harga=%s,
                        image_url=%s,
                        deskripsi_preprocessed=%s,
                        shopee_link=%s,
                        tokopedia_link=%s
                        WHERE id=%s AND admin_id=%s
                    """, batik_data.to_update_tuple(id, include_image=True))
                else:
                    batik_data = BatikData.from_form(
                        request.form,
                        admin_id=session["user_id"],
                        deskripsi_preprocessed=deskripsi_preprocessed
                    )

                    cursor.execute("""
                        UPDATE batik SET
                        nama_motif=%s,
                        ukuran=%s,
                        deskripsi=%s,
                        bahan_kain=%s,
                        jenis_pewarnaan=%s,
                        kualitas=%s,
                        peruntukan=%s,
                        warna_dominan=%s,
                        harga=%s,
                        deskripsi_preprocessed=%s,
                        shopee_link=%s,
                        tokopedia_link=%s
                        WHERE id=%s AND admin_id=%s
                    """, batik_data.to_update_tuple(id, include_image=False))

                conn.commit()
                return redirect(url_for("admin_dashboard"))

            cursor.execute(
                "SELECT * FROM batik WHERE id=%s AND admin_id=%s",
                (id, session["user_id"])
            )
            batik = cursor.fetchone()

            if not batik:
                flash("Data batik tidak ditemukan atau tidak dapat diakses.", "danger")
                return redirect(url_for("admin_dashboard"))

    finally:
        conn.close()

    return render_template("edit_batik.html", batik=batik)


# ================= EDIT ADMIN =================

@app.route("/edit_admin/<int:id>", methods=["GET", "POST"])
def edit_admin(id):
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            if request.method == "POST":
                username = request.form.get("username", "").strip()
                email = request.form.get("email", "").strip()
                nama_toko = request.form.get("nama_toko", "").strip()
                alamat_toko = request.form.get("alamat_toko", "").strip()
                old_profile_photo = None

                cursor.execute("SELECT profile_photo FROM admin WHERE id=%s", (id,))
                old_admin_row = cursor.fetchone() or {}
                old_profile_photo = old_admin_row.get("profile_photo")

                # Validasi backend
                errors = []
                
                if not username:
                    errors.append("Username wajib diisi")
                
                if not email:
                    errors.append("Email wajib diisi")
                
                if not nama_toko:
                    errors.append("Nama toko wajib diisi")
                
                if not alamat_toko:
                    errors.append("Alamat toko wajib diisi")

                # Cek apakah username atau email sudah terdaftar (kecuali admin yang sedang di-edit)
                cursor.execute("SELECT id FROM admin WHERE username = %s AND id != %s", (username, id))
                if cursor.fetchone():
                    errors.append("Username telah digunakan, silakan gunakan username lain")
                
                cursor.execute("SELECT id FROM admin WHERE email = %s AND id != %s", (email, id))
                if cursor.fetchone():
                    errors.append("Email telah digunakan, silakan gunakan email lain")

                if errors:
                    for error in errors:
                        flash(error, "danger")
                    # Ambil data admin untuk ditampilkan kembali di form
                    cursor.execute("SELECT * FROM admin WHERE id=%s", (id,))
                    admin = cursor.fetchone()
                    return render_template("edit_admin.html", admin=admin)

                file = request.files.get("profile_photo")
                profile_photo = None

                if file and allowed_file(file.filename):
                    profile_photo = save_image_with_watermark(file)
                    if not profile_photo:
                        flash("Gagal menambahkan watermark pada foto profil. Silakan coba gambar lain.", "danger")
                        cursor.execute("SELECT * FROM admin WHERE id=%s", (id,))
                        admin = cursor.fetchone()
                        return render_template("edit_admin.html", admin=admin)

                if profile_photo:
                    cursor.execute("""
                        UPDATE admin SET
                        username=%s,
                        email=%s,
                        nama_toko=%s,
                        alamat_toko=%s,
                        profile_photo=%s
                        WHERE id=%s
                    """, (
                        username,
                        email,
                        nama_toko,
                        alamat_toko,
                        profile_photo,
                        id
                    ))

                    if old_profile_photo and old_profile_photo != profile_photo:
                        cursor.execute(
                            "SELECT COUNT(*) AS total FROM admin WHERE profile_photo=%s AND id!=%s",
                            (old_profile_photo, id)
                        )
                        usage = cursor.fetchone() or {}
                        if int(usage.get("total", 0)) == 0:
                            old_photo_path = os.path.join(app.config['UPLOAD_FOLDER'], os.path.basename(old_profile_photo))
                            if os.path.exists(old_photo_path):
                                try:
                                    os.remove(old_photo_path)
                                except OSError:
                                    pass
                else:
                    cursor.execute("""
                        UPDATE admin SET
                        username=%s,
                        email=%s,
                        nama_toko=%s,
                        alamat_toko=%s
                        WHERE id=%s
                    """, (
                        username,
                        email,
                        nama_toko,
                        alamat_toko,
                        id
                    ))

                conn.commit()
                return redirect(url_for("superadmin_admins"))

            cursor.execute(
                "SELECT * FROM admin WHERE id=%s",
                (id,)
            )
            admin = cursor.fetchone()

    finally:
        conn.close()

    return render_template("edit_admin.html", admin=admin, active_menu="admins")


@app.route("/toggle_admin_status/<int:id>", methods=["POST"])
def toggle_admin_status(id):
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    ensure_admin_status_column()

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, is_active FROM admin WHERE id=%s AND role='admin_toko'",
                (id,)
            )
            admin_row = cursor.fetchone()

            if not admin_row:
                flash("Admin toko tidak ditemukan", "warning")
                return redirect(url_for("superadmin_dashboard"))

            current_status = int(admin_row.get("is_active", 1))
            new_status = 0 if current_status == 1 else 1

            cursor.execute(
                "UPDATE admin SET is_active=%s WHERE id=%s AND role='admin_toko'",
                (new_status, id)
            )
            conn.commit()

            if new_status == 0:
                flash("Akun admin toko berhasil dinonaktifkan", "success")
            else:
                flash("Akun admin toko berhasil diaktifkan kembali", "success")
    finally:
        conn.close()

    return redirect(url_for("superadmin_admins"))


# ================= HAPUS ADMIN =================

@app.route("/hapus_admin/<int:id>")
def hapus_admin(id):
    if not session.get("login") or session.get("role") != "super_admin":
        return redirect(url_for("login"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM batik WHERE admin_id=%s",
                (id,)
            )
            cursor.execute(
                "DELETE FROM admin WHERE id=%s AND role='admin_toko'",
                (id,)
            )
            conn.commit()
    except DATABASE_ERROR_CLASSES:
        conn.rollback()
        flash("Gagal menghapus admin. Data masih terhubung dengan tabel lain.", "danger")
        return redirect(url_for("superadmin_admins"))
    finally:
        conn.close()

    flash("Admin berhasil dihapus", "success")
    return redirect(url_for("superadmin_admins"))


# ================= EDIT PROFILE ADMIN =================

@app.route("/edit_profile_admin", methods=["GET", "POST"])
def edit_profile_admin():
    if not session.get("login") or session.get("role") != "admin_toko":
        return redirect(url_for("login"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            if request.method == "POST":
                username = request.form["username"]
                nama_toko = request.form["nama_toko"]
                alamat_toko = request.form["alamat_toko"]
                old_profile_photo = None

                cursor.execute("SELECT profile_photo FROM admin WHERE id=%s", (session["user_id"],))
                old_admin_row = cursor.fetchone() or {}
                old_profile_photo = old_admin_row.get("profile_photo")

                file = request.files.get("profile_photo")
                profile_photo = None

                if file and allowed_file(file.filename):
                    profile_photo = save_image_with_watermark(file)
                    if not profile_photo:
                        flash("Gagal menambahkan watermark pada foto profil. Silakan coba gambar lain.", "danger")
                        return redirect(url_for("edit_profile_admin"))

                if profile_photo:
                    cursor.execute("""
                        UPDATE admin SET
                        username=%s,
                        nama_toko=%s,
                        alamat_toko=%s,
                        profile_photo=%s
                        WHERE id=%s
                    """, (
                        username,
                        nama_toko,
                        alamat_toko,
                        profile_photo,
                        session["user_id"]
                    ))

                    if old_profile_photo and old_profile_photo != profile_photo:
                        cursor.execute(
                            "SELECT COUNT(*) AS total FROM admin WHERE profile_photo=%s AND id!=%s",
                            (old_profile_photo, session["user_id"])
                        )
                        usage = cursor.fetchone() or {}
                        if int(usage.get("total", 0)) == 0:
                            old_photo_path = os.path.join(app.config['UPLOAD_FOLDER'], os.path.basename(old_profile_photo))
                            if os.path.exists(old_photo_path):
                                try:
                                    os.remove(old_photo_path)
                                except OSError:
                                    pass
                else:
                    cursor.execute("""
                        UPDATE admin SET
                        username=%s,
                        nama_toko=%s,
                        alamat_toko=%s
                        WHERE id=%s
                    """, (
                        username,
                        nama_toko,
                        alamat_toko,
                        session["user_id"]
                    ))

                conn.commit()
                # Update session variables
                session["username"] = username
                session["nama_toko"] = nama_toko
                session["alamat_toko"] = alamat_toko
                if profile_photo:
                    session["profile_photo"] = profile_photo
                session.modified = True
                
                return redirect(url_for("admin_dashboard"))

            cursor.execute(
                "SELECT * FROM admin WHERE id=%s",
                (session["user_id"],)
            )
            admin = cursor.fetchone()

    finally:
        conn.close()

    return render_template("edit_profile_admin.html", admin=admin)


# ================= HAPUS BATIK =================

@app.route("/hapus_batik/<int:id>", methods=["POST"])
def hapus_batik(id):
    if not session.get("login") or session.get("role") != "admin_toko":
        return redirect(url_for("login"))

    image_filename = None
    image_still_used = False

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT image_url FROM batik WHERE id=%s AND admin_id=%s",
                (id, session["user_id"])
            )
            batik_row = cursor.fetchone()

            if not batik_row:
                flash("Data batik tidak ditemukan", "warning")
                return redirect(url_for("admin_dashboard"))

            image_filename = batik_row.get("image_url")

            cursor.execute(
                "DELETE FROM batik WHERE id=%s AND admin_id=%s",
                (id, session["user_id"])
            )

            if image_filename:
                cursor.execute(
                    "SELECT COUNT(*) AS total FROM batik WHERE image_url=%s",
                    (image_filename,)
                )
                image_usage = cursor.fetchone() or {}
                image_still_used = int(image_usage.get("total", 0)) > 0

            conn.commit()
    finally:
        conn.close()

    if image_filename and not image_still_used:
        safe_filename = os.path.basename(image_filename)
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_filename)
        if os.path.exists(image_path):
            try:
                os.remove(image_path)
            except OSError:
                pass

    flash("Data berhasil dihapus", "success")
    return redirect(url_for("admin_dashboard"))


if __name__ == '__main__':
    # Initialize evaluations table and populate with MAP scores from database
    try:
        ensure_admin_status_column()
        create_evaluations_table()
        # Check if evaluations exist, if not populate them
        all_evals = get_all_evaluations()
        if not all_evals or len(all_evals) == 0:
            print("Populating evaluations from batik data...")
            populate_all_evaluations()
        else:
            print(f"Found {len(all_evals)} evaluations in database")
    except Exception as e:
        print(f"Error initializing evaluations: {e}")

    app.run(debug=True)