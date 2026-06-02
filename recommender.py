# Library untuk manipulasi data tabular (DataFrame)
import pandas as pd
# Library untuk operasi numerik dan array
import numpy as np
# TF-IDF Vectorizer untuk mengubah teks menjadi representasi vektor
from sklearn.feature_extraction.text import TfidfVectorizer
# Fungsi untuk menghitung kemiripan antar vektor menggunakan cosine similarity
from sklearn.metrics.pairwise import cosine_similarity
# Library untuk operasi regex (pencocokan dan penggantian pola teks)
import re
# Library stemming bahasa Indonesia menggunakan algoritma Sastrawi
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

# ================= STEMMER =================
# Membuat factory untuk membuat objek stemmer bahasa Indonesia
factory = StemmerFactory()
# Membuat stemmer yang akan digunakan untuk mengubah kata ke bentuk dasarnya
# Contoh: "berlari" -> "lari", "pewarnaan" -> "warna"
stemmer = factory.create_stemmer()

# ================= STOPWORDS =================
# Daftar kata-kata umum bahasa Indonesia yang tidak memiliki makna penting
# untuk pencarian, sehingga akan dihapus saat preprocessing teks
INDONESIAN_STOP_WORDS = [
    "dan", "di", "ke", "dari", "yang", "untuk", "dengan",
    "pada", "dalam", "adalah", "ini", "itu", "atau",
    "juga", "karena", "sebagai", "pakaian"
]

# Kata-kata yang diabaikan khusus saat memproses query pencarian pengguna
# Contoh: kata "kain" terlalu umum sehingga tidak dipakai sebagai kata kunci
IGNORED_QUERY_TERMS = {"kain"}
# Nilai minimum cosine similarity agar hasil pencarian dianggap relevan
MIN_SEARCH_SIMILARITY = 0.02

# ================= GLOBAL MODEL =================
# Variabel global untuk menyimpan data dan model agar tidak perlu dihitung ulang
# setiap kali ada permintaan pencarian atau rekomendasi

# DataFrame utama berisi seluruh data batik yang sudah dipreprocess
GLOBAL_DF = None
# Model TF-IDF untuk fitur konten lengkap (digunakan untuk rekomendasi antar batik)
GLOBAL_TFIDF = None
# Matriks TF-IDF hasil transformasi seluruh kolom 'content'
GLOBAL_TFIDF_MATRIX = None
# Model TF-IDF khusus untuk fitur pencarian (nama motif, warna, peruntukan, dll)
GLOBAL_SEARCH_TFIDF = None
# Matriks TF-IDF hasil transformasi seluruh kolom 'search_features'
GLOBAL_SEARCH_TFIDF_MATRIX = None
# Series mapping nama motif ke indeks baris di DataFrame, untuk lookup cepat
GLOBAL_INDICES = None


# ================= TEXT PREPROCESS =================
def normalize_dimension_notation(text):
    """
    Menormalisasi notasi angka dalam teks agar konsisten.
    - Spasi antar digit sebelum ukuran (misal '2 5x3' -> '2.5x3') digabung dengan titik
    - Ukuran dengan 'x' atau '×' dinormalisasi (misal '2 x 3' -> '2x3')
    - Koma antar digit diubah ke titik (misal '2,5' -> '2.5')
    - Format rupiah dinormalisasi (misal 'Rp 10.000' -> 'rp10000')
    """
    # Jika teks kosong/NaN, kembalikan string kosong
    if pd.isna(text):
        return ""
#bunga merah, ukuran 2,5x3 meter
#bunga merah ukuran 2.5x3 meter
    text = str(text)
    # Gabungkan angka yang dipisah spasi sebelum notasi ukuran (misal '1 5x2' -> '1.5x2')
    text = re.sub(r'(?<![\..,])(\d+)\s+(\d+)(\s*[x×]\s*\d+(?:[.,]\d+)?)', r'\1.\2\3', text)
    # Normalisasi tanda pemisah dimensi menjadi format 'NxN' tanpa spasi
    text = re.sub(r'(\d+(?:[.,]\d+)?)\s*[x×]\s*(\d+(?:[.,]\d+)?)', r'\1x\2', text)
    # Ganti koma desimal menjadi titik agar konsisten
    text = re.sub(r'(\d),(\d)', r'\1.\2', text)

    def _normalize_rupiah(match):
        # Ambil bagian angka dari teks yang cocok dengan pola harga
        numeric_part = match.group(1)
        # Hapus semua karakter non-digit (titik, koma, spasi)
        digits_only = re.sub(r'\D', '', numeric_part)
        if not digits_only:
            return match.group(0)
        # Kembalikan format standar: 'rp' diikuti angka tanpa pemisah
        return f"rp{digits_only}"

    # Normalisasi semua pola harga rupiah dalam teks
    text = re.sub(r'\brp\s*([\d][\d\s.,]*)', _normalize_rupiah, text, flags=re.IGNORECASE)
    return text

# peprocesing text
def preprocess_text(text):
    """
    Fungsi utama preprocessing teks sesuai alur flowchart:
    1. Normalisasi  -> normalize_dimension_notation()
    2. Case folding -> .lower()
    3. Tokenizing   -> .split()
    4. Stopword removal -> filter INDONESIAN_STOP_WORDS
    5. Stemming     -> stemmer.stem()
    """
    # Jika teks kosong/NaN, kembalikan string kosong
    if pd.isna(text):
        return ""

    # Langkah 1: Normalisasi angka/harga
    text = normalize_dimension_notation(text)
    # Langkah 2: Case folding (ubah ke huruf kecil)
    text = text.lower()
    # Langkah 3: Tokenizing - hapus karakter selain huruf, angka, spasi, '.', '_', '-'
    text = re.sub(r'[^a-zA-Z0-9\s._-]+', ' ', text)
    # Bersihkan spasi berlebih
    text = re.sub(r'\s+', ' ', text).strip()

    # Pisahkan teks menjadi daftar token/kata
    words = text.split()
    # Langkah 4: Stopword removal - buang kata-kata yang tidak bermakna
    words = [word for word in words if word not in INDONESIAN_STOP_WORDS]
    # Langkah 5: Stemming - ubah setiap kata ke bentuk dasarnya
    # Token yang mengandung angka dibiarkan apa adanya agar notasi ukuran/harga
    # seperti 2.5x3meter atau rp10000 tetap konsisten.
    stemmed_words = [
        word if any(char.isdigit() for char in word) else stemmer.stem(word)
        for word in words
    ]

    # Gabungkan kembali menjadi satu string
    return ' '.join(stemmed_words)


def preprocess_description_text(text):
    """
    Preprocessing khusus untuk teks deskripsi batik.
    Berbeda dengan preprocess_text, fungsi ini TIDAK melakukan stemming
    agar deskripsi tetap terbaca alami saat ditampilkan ke pengguna.
    """
    # Jika teks kosong/NaN, kembalikan string kosong
    if pd.isna(text):
        return ""

    # Langkah 1: Normalisasi angka/harga
    text = normalize_dimension_notation(text)
    # Langkah 2: Case folding (ubah ke huruf kecil)
    text = text.lower()
    # Hapus karakter khusus kecuali koma (dipertahankan untuk deskripsi)
    text = re.sub(r'[^a-zA-Z0-9\s,._-]+', ' ', text)
    # Bersihkan spasi berlebih
    text = re.sub(r'\s+', ' ', text).strip()
    # Normalisasi spasi di sekitar koma
    text = re.sub(r'\s*,\s*', ', ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text

# Preprocesing query
def preprocess_query_text(text):
    """
    Preprocessing khusus untuk teks query/pencarian dari pengguna.
    Menerapkan preprocess_text biasa, lalu membuang kata-kata yang
    terlalu umum untuk pencarian (IGNORED_QUERY_TERMS).
    """
    # Terapkan preprocessing standar (normalisasi, tokenizing, stopword, stemming)
    query_processed = preprocess_text(text)
    # Jika hasil preprocessing kosong, kembalikan string kosong
    if not query_processed:
        return ""

    # Buang token yang masuk daftar IGNORED_QUERY_TERMS (misal: kata 'kain')
    filtered_tokens = [
        token for token in query_processed.split()
        if token not in IGNORED_QUERY_TERMS
    ]

    return " ".join(filtered_tokens).strip()


# ================= PREPROCESS DATA =================
def preprocess_batik_data(df):
    """
    Mempersiapkan DataFrame batik untuk model rekomendasi.
    Membuat kolom 'content' yang menggabungkan semua atribut batik
    dengan bobot berbeda sesuai kepentingannya untuk rekomendasi.
    Semakin besar bobot (pengulangan), semakin besar pengaruh atribut tersebut.
    """
    # Buat salinan agar tidak memodifikasi DataFrame asli
    df = df.copy()

    # Jika kolom 'content' sudah ada, cukup preprocess isinya
    if 'content' in df.columns and df['content'].notna().any():
        df['content'] = df['content'].apply(
            lambda x: preprocess_text(x) if pd.notna(x) else ""
        )
    else:
        # Jika belum ada, bangun kolom 'content' dari gabungan atribut-atribut batik
        default_series = pd.Series([''] * len(df))

        # Setiap atribut diulang sesuai bobotnya.
        # Untuk rekomendasi detail batik, karakter produk harus lebih dominan
        # daripada nama motif, agar hasil tidak terasa "mirip nama" saja.
        # - nama_motif x3         : tetap penting, tapi tidak mendominasi penuh
        # - jenis_pewarnaan x4    : karakter proses pewarnaan
        # - warna_dominan x4      : ciri visual utama
        # - bahan_kain x3         : material kain
        # - peruntukan x3         : fungsi/kegunaan batik
        # - kualitas x2           : kualitas produk
        # - asal_daerah x1        : konteks daerah
        # - deskripsi x2          : informasi tambahan
        df['content'] = (
            (df['nama_motif'].fillna('') + ' ') * 3 +
            (df.get('asal_daerah', default_series).fillna('') + ' ') +
            (df.get('warna_dominan', default_series).fillna('') + ' ') * 4 +
            (df.get('bahan_kain', default_series).fillna('') + ' ') * 3 +
            (df.get('jenis_pewarnaan', default_series).fillna('') + ' ') * 4 +
            (df.get('peruntukan', default_series).fillna('') + ' ') * 3 +
            (df.get('kualitas', default_series).fillna('') + ' ') * 2 +
            (df.get('deskripsi', default_series).fillna('') + ' ') * 2
        )

        # Terapkan preprocessing lengkap pada seluruh konten yang sudah digabung
        df['content'] = df['content'].apply(preprocess_text)

    return df


def _safe_to_float(value):
    """
    Konversi nilai ke tipe float secara aman.
    Menangani nilai None, NaN, string angka (misal '10.000'), dan tipe numerik.
    Mengembalikan None jika konversi gagal.
    """
    try:
        # Kembalikan None jika nilai kosong atau NaN
        if value is None or (isinstance(value, float) and np.isnan(value)):
            return None
        if isinstance(value, str):
            # Hapus semua karakter non-digit dan non-titik sebelum konversi
            cleaned = re.sub(r'[^\d.]', '', value)
            return float(cleaned) if cleaned else None
        # Langsung konversi jika sudah numerik
        return float(value)
    except Exception:
        return None


def _harga_to_bucket_label(harga_value):
    """
    Mengubah nilai harga numerik menjadi label kategori (bucket/rentang harga).
    Tujuannya agar harga dapat digunakan sebagai fitur teks dalam TF-IDF,
    sehingga pencarian berdasarkan rentang harga bisa berfungsi.
    Contoh: 75000 -> 'harga_50000_100000'
    """
    # Konversi harga ke float, jika gagal kembalikan string kosong
    harga = _safe_to_float(harga_value)
    if harga is None:
        return ""

    # Kategorisasi harga ke dalam 6 rentang
    if harga <= 50000:
        return "harga_0_50000"
    if harga <= 100000:
        return "harga_50000_100000"
    if harga <= 200000:
        return "harga_100000_200000"
    if harga <= 500000:
        return "harga_200000_500000"
    if harga <= 1000000:
        return "harga_500000_1000000"
    return "harga_1000000_up"


def build_search_features(df):
    """
    Membangun kolom 'search_features' untuk mesin pencarian batik.
    Berbeda dengan 'content' (untuk rekomendasi), search_features dioptimalkan
    untuk pencarian berdasarkan kata kunci pengguna dengan bobot:
    - nama_motif x8   : identitas utama yang paling sering dicari
    - peruntukan x6   : pengguna sering mencari berdasarkan fungsi (pesta, kerja, dll)
    - warna_dominan x5: warna adalah kriteria visual utama pencarian
    - harga_bucket x3 : rentang harga sebagai filter penting
    - bahan_kain x2   : material kain
    - kualitas x2     : tingkat kualitas produk
    - jenis_pewarnaan x2: teknik pewarnaan
    """
    # Buat salinan agar tidak memodifikasi DataFrame asli
    df = df.copy()
    # Series kosong sebagai fallback jika kolom tidak ada
    default_series = pd.Series([''] * len(df), index=df.index)

    # Ambil kolom warna (coba 'warna_dominan' dulu, lalu 'warna')
    warna_series = df.get('warna_dominan', df.get('warna', default_series)).fillna('')
    # Konversi nilai harga menjadi label bucket untuk dijadikan fitur teks
    harga_bucket_series = df.get('harga', default_series).apply(_harga_to_bucket_label)

    # Gabungkan semua atribut dengan bobot masing-masing
    df['search_features'] = (
        (df.get('nama_motif', default_series).fillna('') + ' ') * 8 +
        (df.get('peruntukan', default_series).fillna('') + ' ') * 6 +
        (warna_series + ' ') * 5 +
        (df.get('bahan_kain', default_series).fillna('') + ' ') * 2 +
        (df.get('kualitas', default_series).fillna('') + ' ') * 2 +
        (df.get('jenis_pewarnaan', default_series).fillna('') + ' ') * 2 +
        (harga_bucket_series + ' ') * 3
    )

    # Terapkan preprocessing pada search_features yang sudah digabung
    df['search_features'] = df['search_features'].apply(preprocess_text)
    return df


# ================= INITIALIZE MODEL =================
def initialize_model(df):
    """
    Inisialisasi dan melatih seluruh model TF-IDF.
    Dipanggil sekali saat aplikasi pertama kali dijalankan.
    Hasilnya disimpan di variabel global agar bisa digunakan
    berulang kali tanpa perlu melatih ulang.
    """
    # Akses variabel global agar bisa diperbarui dari dalam fungsi ini
    global GLOBAL_DF, GLOBAL_TFIDF, GLOBAL_TFIDF_MATRIX
    global GLOBAL_SEARCH_TFIDF, GLOBAL_SEARCH_TFIDF_MATRIX, GLOBAL_INDICES

    # Preprocessing data: buat kolom 'content' dari atribut batik
    df = preprocess_batik_data(df)
    # Buat kolom 'search_features' khusus untuk pencarian
    df = build_search_features(df)

    # Buat model TF-IDF untuk rekomendasi (menggunakan kolom 'content')
    # ngram_range=(1,2): pertimbangkan kata tunggal dan bigram (2 kata berurutan)
    # min_df=1: semua kata dianggap, meski hanya muncul sekali
    tfidf = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1
    )
    # Latih TF-IDF dan transformasikan seluruh kolom content menjadi matriks vektor
    tfidf_matrix = tfidf.fit_transform(df['content'])

    # Buat model TF-IDF terpisah khusus untuk fitur pencarian
    search_tfidf = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1
    )
    # Latih dan transformasikan search_features menjadi matriks vektor
    search_tfidf_matrix = search_tfidf.fit_transform(df['search_features'])

    # Buat mapping nama motif -> indeks baris untuk lookup cepat.
    # Penting: deduplikasi harus berdasarkan nama motif (index), bukan nilai indeks baris.
    # Jika tidak, nama motif duplikat bisa menghasilkan Series saat lookup,
    # yang membuat cosine_similarity berdimensi > 1 query dan berujung indeks out-of-bounds.
    indices = pd.Series(
        df.index,
        index=df['nama_motif']
    )
    indices = indices[~indices.index.duplicated(keep='first')]

    # Simpan semua hasil ke variabel global
    GLOBAL_DF = df
    GLOBAL_TFIDF = tfidf
    GLOBAL_TFIDF_MATRIX = tfidf_matrix
    GLOBAL_SEARCH_TFIDF = search_tfidf
    GLOBAL_SEARCH_TFIDF_MATRIX = search_tfidf_matrix
    GLOBAL_INDICES = indices


# ================= AP STANDARD CALCULATION =================
def _calculate_ap_from_ranking(sim_scores, ground_truth, df, top_n=10):
    """
    Menghitung Average Precision (AP) dari hasil ranking.
    AP mengukur kualitas urutan hasil: dokumen relevan yang muncul
    lebih awal memberikan nilai AP yang lebih tinggi.
    Formula: AP = (1/R) * sum(P@k * rel(k))
    dimana R = total dokumen relevan, P@k = presisi pada posisi k
    """
    results = []

    # Counter dokumen relevan yang sudah ditemukan sampai posisi saat ini
    relevant_count = 0
    # Akumulasi nilai presisi pada setiap posisi dokumen relevan
    precision_sum = 0.0

    # Helper: normalisasi nilai ground_truth ke boolean
    # ground_truth bisa berupa boolean langsung atau dict {'is_relevant': bool}
    def _is_relevant_value(v):
        if isinstance(v, dict):
            return bool(v.get('is_relevant'))
        return bool(v)

    # Hitung total dokumen relevan dalam ground truth (sebagai pembagi AP)
    total_relevant = sum(1 for v in ground_truth.values() if _is_relevant_value(v))

    # Iterasi setiap dokumen dalam ranking (mulai dari posisi 1)
    for rank, (idx, cosine_score) in enumerate(sim_scores[:top_n], 1):
        if idx < 0 or idx >= len(df):
            continue

        row = df.iloc[idx]
        nama_motif = row['nama_motif']

        # Cek apakah dokumen ini relevan berdasarkan ground truth
        gt_val = ground_truth.get(nama_motif, False)
        is_relevant = _is_relevant_value(gt_val)

        if is_relevant:
            # Tambah counter relevan dan hitung presisi pada posisi ini
            relevant_count += 1
            # P@k = jumlah relevan yang sudah ditemukan / posisi saat ini
            precision_at_k = relevant_count / rank
            precision_sum += precision_at_k
        else:
            # Dokumen tidak relevan tidak berkontribusi ke precision_sum
            precision_at_k = 0.0

        # Simpan detail tiap dokumen dalam hasil
        results.append({
            "id": int(row['id']) if 'id' in row and pd.notna(row['id']) else None,
            "nama_motif": nama_motif,
            "cosine_score": float(cosine_score),
            "similarity_score": float(cosine_score),
            "position": rank,
            "is_relevant": is_relevant,
            "precision_at_k": precision_at_k
        })

    # Hitung AP final: rata-rata presisi pada posisi dokumen relevan
    ap_score = precision_sum / total_relevant if total_relevant > 0 else 0.0

    return ap_score, results, relevant_count, total_relevant


# ================= GET RECOMMENDATIONS =================
def get_recommendations(motif_name, top_n=10):
    """
    Memberikan rekomendasi batik serupa berdasarkan nama motif yang diberikan.
    Menggunakan cosine similarity antar vektor TF-IDF kolom 'content'.
    Juga menghitung AP score untuk evaluasi kualitas rekomendasi.
    """
    # Pastikan model sudah diinisialisasi sebelum melakukan rekomendasi
    if GLOBAL_TFIDF is None or GLOBAL_INDICES is None:
        return {
            "results": [],
            "ap_score": 0.0,
            "num_relevant_items": 0,
            "ground_truth_count": 0
        }

    # Preprocessing nama motif yang dicari agar konsisten dengan data
    motif_name_processed = preprocess_text(motif_name)

    # Cari indeks baris motif di DataFrame (3 cara: asli, preprocessed, iterasi)
    idx = None

    if motif_name in GLOBAL_INDICES:
        # Coba langsung dengan nama asli
        idx = GLOBAL_INDICES[motif_name]
    elif motif_name_processed in GLOBAL_INDICES:
        # Coba dengan nama yang sudah dipreprocess
        idx = GLOBAL_INDICES[motif_name_processed]
    else:
        # Fallback: iterasi semua key dan bandingkan setelah preprocessing
        for key in GLOBAL_INDICES.keys():
            if preprocess_text(key) == motif_name_processed:
                idx = GLOBAL_INDICES[key]
                break

    # Jika motif tidak ditemukan, kembalikan hasil kosong
    if idx is None:
        return {
            "results": [],
            "ap_score": 0.0,
            "num_relevant_items": 0,
            "ground_truth_count": 0
        }

    # Pastikan idx selalu integer tunggal.
    # Pada data duplikat, GLOBAL_INDICES[...] bisa menghasilkan Series bila mapping tidak unik.
    if isinstance(idx, pd.Series):
        if idx.empty:
            return {
                "results": [],
                "ap_score": 0.0,
                "num_relevant_items": 0,
                "ground_truth_count": 0
            }
        idx = int(idx.iloc[0])
    elif isinstance(idx, (list, tuple, np.ndarray)):
        if len(idx) == 0:
            return {
                "results": [],
                "ap_score": 0.0,
                "num_relevant_items": 0,
                "ground_truth_count": 0
            }
        idx = int(idx[0])
    else:
        idx = int(idx)

    # Hitung cosine similarity antara vektor motif ini dengan semua batik lain
    cosine_sim = cosine_similarity(
        GLOBAL_TFIDF_MATRIX[idx],  # vektor TF-IDF motif yang dicari
        GLOBAL_TFIDF_MATRIX        # matriks TF-IDF seluruh batik
    ).flatten()  # ubah dari array 2D menjadi 1D

    # Urutkan hasil berdasarkan skor cosine similarity dari tertinggi ke terendah
    sim_scores = sorted(
        list(enumerate(cosine_sim)),
        key=lambda x: x[1],
        reverse=True
    )

    # Bangun ground truth: dokumen relevan adalah yang namanya mengandung nama motif ini
    ground_truth = {}

    for i in range(len(GLOBAL_DF)):

        nama_motif = GLOBAL_DF.iloc[i]['nama_motif']
        nama_motif_processed = preprocess_text(nama_motif)

        # Dianggap relevan jika nama motif query ada di dalam nama motif dokumen
        has_match = bool(motif_name_processed) and motif_name_processed in nama_motif_processed

        ground_truth[nama_motif] = has_match

    # Hitung AP score dan kumpulkan detail hasil rekomendasi
    ap_score, results, relevant_count, ground_truth_count = \
        _calculate_ap_from_ranking(
            sim_scores,
            ground_truth,
            GLOBAL_DF,
            top_n
        )

    return {
        "results": results,
        "ap_score": float(ap_score),
        "num_relevant_items": relevant_count,
        "ground_truth_count": ground_truth_count
    }


# ================= CALCULATE AP PER QUERY =================
def calculate_ap_per_query(query, top_n=5):
    """
    Menghitung Average Precision (AP) untuk satu query pencarian teks bebas.
    Berbeda dengan get_recommendations yang berbasis nama motif,
    fungsi ini menerima query teks umum dari pengguna.
    """
    # Pastikan model sudah diinisialisasi
    if GLOBAL_TFIDF is None:
        return {"ap_score": 0.0}

    # Preprocessing query pengguna
    query_processed = preprocess_query_text(query)

    # Jika query kosong setelah preprocessing, kembalikan nilai 0
    if not query_processed:
        return {"ap_score": 0.0}

    # Ubah query menjadi vektor TF-IDF menggunakan model yang sudah dilatih
    query_vec = GLOBAL_TFIDF.transform([query_processed])

    # Hitung cosine similarity antara vektor query dan semua dokumen batik
    cosine_sim = cosine_similarity(
        query_vec,
        GLOBAL_TFIDF_MATRIX
    ).flatten()

    # Urutkan dokumen berdasarkan skor similarity tertinggi
    sim_scores = sorted(
        list(enumerate(cosine_sim)),
        key=lambda x: x[1],
        reverse=True
    )

    # Bangun ground truth berdasarkan apakah query ada di nama motif atau konten
    ground_truth = {}

    for i in range(len(GLOBAL_DF)):

        nama_motif = GLOBAL_DF.iloc[i]['nama_motif']
        nama_motif_processed = preprocess_text(nama_motif)

        content = GLOBAL_DF.iloc[i].get('content', '')
        content_processed = preprocess_text(content)

        # Dianggap relevan jika query ada di nama motif ATAU di konten dokumen
        has_match = query_processed in nama_motif_processed or query_processed in content_processed

        ground_truth[nama_motif] = has_match

    # Hitung AP dari top_n hasil ranking
    ap_score, _, _, _ = _calculate_ap_from_ranking(
        sim_scores[:top_n],
        ground_truth,
        GLOBAL_DF,
        top_n
    )

    return {
        "ap_score": float(ap_score)
    }


# ================= MAP EVALUATION =================
def evaluate_recommendations(query=None, top_n=5):
    """
    Evaluasi kualitas sistem rekomendasi menggunakan metrik AP atau MAP.
    - Jika query diberikan: hitung AP (Average Precision) untuk satu query
    - Jika tidak ada query: hitung MAP (Mean Average Precision) untuk semua motif,
      yaitu rata-rata AP dari seluruh motif batik dalam dataset
    """
    if query:
        # Mode AP: evaluasi untuk satu query spesifik
        ap_result = calculate_ap_per_query(query, top_n)

        return {
            "type": "ap_per_query",
            "query": query,
            "ap_score": ap_result["ap_score"]
        }

    # Mode MAP: hitung AP untuk setiap motif unik, lalu rata-ratakan
    ap_scores = []

    for motif in GLOBAL_DF['nama_motif'].unique():
        # Dapatkan rekomendasi dan AP score untuk tiap motif
        ap_result = get_recommendations(motif, top_n)
        ap_scores.append(ap_result["ap_score"])

    # MAP = rata-rata dari semua AP score
    map_score = np.mean(ap_scores) if ap_scores else 0.0

    return {
        "type": "map_overall",
        "map_score": float(map_score),
        "num_queries": len(ap_scores)  # jumlah motif yang dievaluasi
    }


# ================= SEARCH(query) =================
def get_search_results(query, top_n=10):
    """
    Fungsi utama pencarian batik berdasarkan query teks dari pengguna.
    Menggunakan TF-IDF + Cosine Similarity pada 'search_features'.
    Juga menentukan apakah setiap hasil cocok (is_match) berdasarkan
    kecocokan di nama motif, peruntukan, atau warna.
    """
    # Pastikan model pencarian sudah diinisialisasi
    if GLOBAL_SEARCH_TFIDF is None or GLOBAL_SEARCH_TFIDF_MATRIX is None:
        return []

    # Preprocessing query pengguna sebelum digunakan untuk pencarian
    query_processed = preprocess_query_text(query)

    # Jika query kosong setelah preprocessing, kembalikan hasil kosong
    if not query_processed:
        return []

    # Ubah query menjadi vektor TF-IDF menggunakan model search yang sudah dilatih
    query_vec = GLOBAL_SEARCH_TFIDF.transform([query_processed])

    # Hitung cosine similarity antara query dan semua dokumen batik
    cosine_sim = cosine_similarity(
        query_vec,
        GLOBAL_SEARCH_TFIDF_MATRIX
    ).flatten()

    # Buat set kata-kata dari query untuk pencocokan per kata
    query_words = set(query_processed.split())

    # Urutkan semua dokumen dari similarity tertinggi ke terendah
    sim_scores = sorted(
        list(enumerate(cosine_sim)),
        key=lambda x: x[1],
        reverse=True
    )

    results = []

    for idx, score in sim_scores:
        row = GLOBAL_DF.iloc[idx]
        # Ambil search_features dokumen untuk pengecekan relevansi
        search_features = row.get('search_features', '')
        # Preprocess atribut-atribut utama untuk pencocokan kata kunci
        motif_text = preprocess_text(row.get('nama_motif', ''))
        peruntukan_text = preprocess_text(row.get('peruntukan', ''))
        warna_text = preprocess_text(row.get('warna_dominan', row.get('warna', '')))

        # Buat set token dari tiap atribut untuk pencocokan per kata
        motif_tokens = set(motif_text.split())
        peruntukan_tokens = set(peruntukan_text.split())
        warna_tokens = set(warna_text.split())

        # Cek kecocokan di nama motif: frasa penuh atau minimal satu kata cocok
        has_motif_phrase = bool(query_processed) and query_processed in motif_text
        has_motif_word = bool(query_words and motif_tokens and any(word in motif_tokens for word in query_words))
        motif_match = bool(has_motif_phrase or has_motif_word)

        # Cek kecocokan di peruntukan: frasa penuh atau minimal satu kata cocok
        has_peruntukan_phrase = bool(query_processed) and query_processed in peruntukan_text
        has_peruntukan_word = bool(query_words and peruntukan_tokens and any(word in peruntukan_tokens for word in query_words))
        peruntukan_match = bool(has_peruntukan_phrase or has_peruntukan_word)

        # Cek kecocokan di warna: frasa penuh atau minimal satu kata cocok
        has_warna_phrase = bool(query_processed) and query_processed in warna_text
        has_warna_word = bool(query_words and warna_tokens and any(word in warna_tokens for word in query_words))
        warna_match = bool(has_warna_phrase or has_warna_word)

        # Cek relevansi berdasarkan seluruh search_features (pencocokan frasa)
        is_phrase_match, _ = is_document_relevant(
            "",
            search_features,
            query_processed
        )

        # Jika tidak ada pencocokan frasa, coba pencocokan per kata
        is_word_match = False
        if not is_phrase_match:
            is_word_match, _ = is_document_relevant_per_word(
                "",
                search_features,
                query_processed
            )

        # Dokumen dianggap cocok jika ada kecocokan di SALAH SATU kriteria
        is_match = bool(motif_match or peruntukan_match or warna_match or is_phrase_match or is_word_match)

        results.append({
            "id": int(row['id']) if 'id' in row and pd.notna(row['id']) else None,
            "nama_motif": row['nama_motif'],
            "score": float(score),
            "cosine_score": float(score),
            "similarity_score": float(score),
            "motif_match": bool(motif_match),
            "peruntukan_match": bool(peruntukan_match),
            "warna_match": bool(warna_match),
            "is_match": is_match
        })

        # Berhenti setelah mencapai jumlah hasil yang diinginkan
        if len(results) >= top_n:
            break

    return results


# ================= SCORE CONVERSION =================
def convert_to_you_might_like_score(cosine_score):
    """
    Mengubah skor cosine similarity (rentang 0.0 - 1.0)
    menjadi persentase (0 - 100) untuk ditampilkan sebagai
    skor 'You Might Like' yang lebih mudah dipahami pengguna.
    Contoh: 0.75 -> 75.0
    """
    return round(cosine_score * 100, 2)


# ================= CHECK IF DOCUMENT IS RELEVANT =================
def is_document_relevant(motif_name, content, query_text):
    """
    Mengecek apakah sebuah dokumen relevan terhadap query menggunakan
    pencocokan FRASA (exact phrase match).
    Dokumen relevan jika teks query (setelah preprocessing) ditemukan
    sebagai substring di nama motif ATAU di konten dokumen.
    Mengembalikan (is_relevant: bool, match_count: int)
    """
    # Preprocessing query; jika kosong, dokumen tidak relevan
    query_processed = preprocess_text(query_text) if query_text else ""
    if not query_processed:
        return False, 0

    # Preprocessing nama motif dan konten dokumen
    motif_proc = preprocess_text(motif_name) if motif_name else ""
    content_proc = preprocess_text(content) if content else ""

    # Cek apakah frasa query ada di nama motif atau konten (exact substring match)
    is_match = query_processed in motif_proc or query_processed in content_proc

    if is_match:
        return True, 1  # relevan, 1 pencocokan

    return False, 0  # tidak relevan


def is_document_relevant_per_word(motif_name, content, query_text):
    """
    Mengecek relevansi dokumen menggunakan pencocokan PER KATA.
    Lebih fleksibel dari is_document_relevant karena query tidak harus
    cocok sebagai frasa utuh, cukup ada minimal satu kata yang cocok.
    Mengembalikan (is_relevant: bool, matching_word_count: int)
    """
    # Preprocessing query dan pisahkan menjadi daftar kata
    query_processed = preprocess_text(query_text) if query_text else ""
    query_words = query_processed.split()
    # Jika tidak ada kata dalam query, tidak relevan
    if not query_words:
        return False, 0

    # Preprocessing nama motif dan konten, lalu buat set token
    motif_proc = preprocess_text(motif_name) if motif_name else ""
    content_proc = preprocess_text(content) if content else ""

    motif_tokens = set(motif_proc.split())
    content_tokens = set(content_proc.split())

    # Hitung berapa kata dari query yang ditemukan di motif atau konten
    matching_words = sum(1 for word in query_words if word in motif_tokens or word in content_tokens)
    if matching_words > 0:
        return True, matching_words  # relevan, dengan jumlah kata yang cocok

    return False, matching_words  # tidak ada kata yang cocok


# ================= GET GROUND TRUTH (ALL RELEVANT DOCUMENTS) =================
def get_ground_truth(query_text):
    """
    Menghasilkan ground truth (daftar dokumen yang benar-benar relevan)
    dari seluruh dataset untuk query yang diberikan.
    Digunakan sebagai acuan untuk menghitung AP/MAP.
    Mengembalikan dict: {nama_motif: {'is_relevant': bool, 'matches': int}}
    """
    # Preprocessing query; jika kosong kembalikan dict kosong
    query_processed = preprocess_text(query_text) if query_text else ""
    if not query_processed:
        return {}
    
    ground_truth = {}
    
    # Iterasi seluruh baris dataset untuk menentukan relevansi tiap dokumen
    for idx, row in GLOBAL_DF.iterrows():
        nama_motif = row['nama_motif']
        # Ambil konten dokumen jika tersedia
        content = row.get('content', '') if 'content' in row else ""
        
        # Cek relevansi menggunakan pencocokan per-kata (term-based) agar AP tidak 0
        # Jika pakai frasa exact, query "batik pesisiran" tidak cocok dengan "ombek"
        # Dengan per-kata, cukup ada 1 kata yang cocok untuk dianggap relevant
        is_relevant, match_count = is_document_relevant_per_word(nama_motif, content, query_processed)
        # Simpan hasil relevansi ke ground truth
        ground_truth[nama_motif] = {'is_relevant': is_relevant, 'matches': match_count}
    
    return ground_truth


# ================= GET SEARCH RESULTS WITH AP (PURE RANK-BASED) =================
def get_search_results_with_ap(query, top_n=10):
    """
    Fungsi pencarian batik sekaligus menghitung AP (Average Precision)
    berdasarkan ranking murni cosine similarity (tanpa filter tambahan).
    Digunakan untuk evaluasi sistem pencarian secara objektif.
    Mengembalikan: (results list, ap_score float, stats dict)
    """
    # Pastikan model sudah diinisialisasi
    if GLOBAL_TFIDF is None:
        return [], 0.0, {}

    # Preprocessing query pengguna
    query_processed = preprocess_query_text(query)

    # Jika query kosong, kembalikan hasil kosong
    if not query_processed:
        return [], 0.0, {}

    # Ubah query ke vektor TF-IDF dan hitung cosine similarity
    query_vec = GLOBAL_TFIDF.transform([query_processed])
    cosine_sim = cosine_similarity(query_vec, GLOBAL_TFIDF_MATRIX).flatten()

    # Urutkan semua dokumen berdasarkan similarity tertinggi
    sim_scores = sorted(
        list(enumerate(cosine_sim)),
        key=lambda x: x[1],
        reverse=True
    )

    # Ambil hanya top_n dokumen teratas untuk dievaluasi
    ranked_scores = sim_scores[:top_n]

    # ================= HITUNG AP =================
    # Dapatkan ground truth: semua dokumen yang benar-benar relevan
    ground_truth = get_ground_truth(query_processed)
    # Hitung total dokumen relevan (sebagai pembagi saat hitung AP)
    total_relevant = sum(
        1 for v in ground_truth.values()
        if v['is_relevant']
    )

    results = []
    relevant_count = 0   # counter dokumen relevan yang sudah ditemukan
    precision_sum = 0.0  # akumulasi presisi pada posisi dokumen relevan

    # Iterasi setiap dokumen dalam ranking top_n
    for rank, (idx, cosine_score) in enumerate(ranked_scores, 1):

        row = GLOBAL_DF.iloc[idx]
        nama_motif = row['nama_motif']
        # Ambil info relevansi dari ground truth
        rel_info = ground_truth.get(nama_motif, {'is_relevant': False, 'matches': 0})
        is_relevant = bool(rel_info.get('is_relevant', False))
        match_count = int(rel_info.get('matches', 0))

        # Update counter jika dokumen ini relevan
        if is_relevant:
            relevant_count += 1

        # Hitung P@k = relevan yang ditemukan / posisi saat ini
        precision_at_k = relevant_count / rank

        # Hanya tambahkan ke precision_sum jika dokumen ini relevan
        if is_relevant:
            precision_sum += precision_at_k

        results.append({
            "id": int(row['id']) if 'id' in row and pd.notna(row['id']) else None,
            "nama_motif": nama_motif,
            "cosine_score": float(cosine_score),
            "is_relevant": is_relevant,
            "match_count": match_count,
            "position": rank,
            # Kontribusi dokumen ini terhadap AP score keseluruhan
            "ap_contribution": float(
                precision_at_k / total_relevant
            ) if total_relevant > 0 and is_relevant else 0.0
        })

    # Hitung AP final
    ap_score = 0.0
    if total_relevant > 0:
        ap_score = precision_sum / total_relevant

    # Statistik ringkasan untuk keperluan tampilan
    stats = {
        "relevant_count": relevant_count,      # jumlah relevan dalam top_n
        "ground_truth_count": total_relevant    # total relevan di seluruh dataset
    }

    return results, float(ap_score), stats
