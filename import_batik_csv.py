import pymysql
import pandas as pd

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "batik_db",
    "port": 3306,
    "connect_timeout": 5,
    "cursorclass": pymysql.cursors.DictCursor
}

CSV_PATH = "Data_batik.csv"

# Sesuaikan nama kolom sesuai struktur tabel batik di database
COLUMNS = [
    "nama_motif", "ukuran", "bahan_kain", "jenis_pewarnaan", "kualitas", "harga", "peruntukan", "warna_dominan", "deskripsi"
]

def import_csv_to_batik():
    df = pd.read_csv(CSV_PATH, sep=";")
    df.columns = [col.strip() for col in df.columns]
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            for _, row in df.iterrows():
                values = [row.get(col, "") for col in COLUMNS]
                cursor.execute(
                    "INSERT INTO batik (nama_motif, ukuran, bahan_kain, jenis_pewarnaan, kualitas, harga, peruntukan, warna_dominan, deskripsi) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    values
                )
            conn.commit()
            print(f"Imported {len(df)} rows to batik table.")
    finally:
        conn.close()

if __name__ == "__main__":
    import_csv_to_batik()
