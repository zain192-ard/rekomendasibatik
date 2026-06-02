from db_adapter import DB_CONFIG, connect_database, using_sqlite


def _table_has_column(cursor, table_name, column_name):
    if using_sqlite():
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        return any(str(column.get('name', '')) == column_name for column in columns)

    cursor.execute(
        """
        SELECT COUNT(*) as count
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s AND COLUMN_NAME = %s
        """,
        (DB_CONFIG['database'], table_name, column_name)
    )
    result = cursor.fetchone() or {}
    return int(result.get('count', 0)) > 0

def create_evaluations_table():
    """Create table to store evaluation results (MAP scores)"""
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            if using_sqlite():
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS evaluations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        batik_id INTEGER,
                        query TEXT NOT NULL UNIQUE,
                        ap_score REAL DEFAULT 0,
                        num_relevant_items INTEGER DEFAULT 0,
                        num_non_relevant_items INTEGER DEFAULT 0,
                        evaluated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        FOREIGN KEY (batik_id) REFERENCES batik(id)
                    )
                """)
            else:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS evaluations (
                        id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                        batik_id INT UNSIGNED,
                        query VARCHAR(255) NOT NULL,
                        ap_score FLOAT DEFAULT 0,
                        num_relevant_items INT DEFAULT 0,
                        num_non_relevant_items INT DEFAULT 0,
                        evaluated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        UNIQUE KEY unique_query (query),
                        FOREIGN KEY (batik_id) REFERENCES batik(id)
                    )
                """)
            conn.commit()
            print("Table 'evaluations' created successfully!")
    finally:
        conn.close()

def migrate_evaluations_table():
    """Add num_non_relevant_items column if not exists"""
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            if not _table_has_column(cursor, 'evaluations', 'batik_id'):
                definition = 'INTEGER' if using_sqlite() else 'INT UNSIGNED'
                cursor.execute(f"ALTER TABLE evaluations ADD COLUMN batik_id {definition}")
                print("Added batik_id column to evaluations table")

            if not using_sqlite():
                try:
                    cursor.execute("ALTER TABLE evaluations ADD FOREIGN KEY (batik_id) REFERENCES batik(id)")
                    print("Added FOREIGN KEY constraint to evaluations.batik_id")
                except Exception as e:
                    print("Warning: FOREIGN KEY constraint could not be added:", e)

            if not _table_has_column(cursor, 'evaluations', 'num_non_relevant_items'):
                cursor.execute("ALTER TABLE evaluations ADD COLUMN num_non_relevant_items INT DEFAULT 0")
                conn.commit()
                print("Added num_non_relevant_items column to evaluations table")
    finally:
        conn.close()

def get_evaluation_from_db(query):
    """Get evaluation result from database"""
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM evaluations WHERE query = %s", (query,))
            result = cursor.fetchone()
            return result
    finally:
        conn.close()

def save_evaluation_to_db(query, ap_score, num_relevant_items, num_non_relevant_items=0):
    """Save evaluation result to database"""
    print(f"save_evaluation_to_db called with query={query}, ap_score={ap_score}, num_relevant_items={num_relevant_items}, num_non_relevant_items={num_non_relevant_items}")

    def normalize(text):
        return str(text).strip().lower() if text is not None else ""

    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            nama_motif = ""
            jenis_pewarnaan = ""
            warna_dominan = ""

            if isinstance(query, dict):
                nama_motif = query.get('nama_motif', '')
                jenis_pewarnaan = query.get('jenis_pewarnaan', '')
                warna_dominan = query.get('warna_dominan', '')
            else:
                query_str = normalize(query)

                cursor.execute("SELECT DISTINCT LOWER(TRIM(jenis_pewarnaan)) as jenis_pewarnaan FROM batik")
                jenis_list = sorted(
                    [row['jenis_pewarnaan'] for row in cursor.fetchall() if row['jenis_pewarnaan']],
                    key=len,
                    reverse=True
                )

                cursor.execute("SELECT DISTINCT LOWER(TRIM(warna_dominan)) as warna_dominan FROM batik")
                warna_list = sorted(
                    [row['warna_dominan'] for row in cursor.fetchall() if row['warna_dominan']],
                    key=len,
                    reverse=True
                )

                jenis_match = ""
                for jenis in jenis_list:
                    if jenis and jenis in query_str:
                        jenis_match = jenis
                        break

                warna_match = ""
                for warna in warna_list:
                    if warna and warna in query_str:
                        warna_match = warna
                        break

                nama_motif = query_str
                if jenis_match:
                    nama_motif = nama_motif.replace(jenis_match, ' ').strip()
                if warna_match:
                    nama_motif = nama_motif.replace(warna_match, ' ').strip()

                jenis_pewarnaan = jenis_match
                warna_dominan = warna_match

                if not nama_motif:
                    nama_motif = query_str

            nama_motif_norm = normalize(nama_motif)
            jenis_pewarnaan_norm = normalize(jenis_pewarnaan)
            warna_dominan_norm = normalize(warna_dominan)

            print(
                f"Parsed nama_motif={nama_motif_norm}, "
                f"jenis_pewarnaan={jenis_pewarnaan_norm}, warna_dominan={warna_dominan_norm}"
            )

            batik_id = None

            if nama_motif_norm and jenis_pewarnaan_norm and warna_dominan_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) = %s
                      AND LOWER(TRIM(jenis_pewarnaan)) = %s
                      AND LOWER(TRIM(warna_dominan)) = %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (nama_motif_norm, jenis_pewarnaan_norm, warna_dominan_norm)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if nama_motif_norm and jenis_pewarnaan_norm and warna_dominan_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) LIKE %s
                      AND LOWER(TRIM(jenis_pewarnaan)) = %s
                      AND LOWER(TRIM(warna_dominan)) = %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (f'%{nama_motif_norm}%', jenis_pewarnaan_norm, warna_dominan_norm)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if batik_id is None and nama_motif_norm and jenis_pewarnaan_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) = %s
                      AND LOWER(TRIM(jenis_pewarnaan)) = %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (nama_motif_norm, jenis_pewarnaan_norm)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if batik_id is None and nama_motif_norm and jenis_pewarnaan_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) LIKE %s
                      AND LOWER(TRIM(jenis_pewarnaan)) = %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (f'%{nama_motif_norm}%', jenis_pewarnaan_norm)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if batik_id is None and nama_motif_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) = %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (nama_motif_norm,)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if batik_id is None and nama_motif_norm:
                cursor.execute(
                    """
                    SELECT id FROM batik
                    WHERE LOWER(TRIM(nama_motif)) LIKE %s
                    ORDER BY id ASC
                    LIMIT 1
                    """,
                    (f'%{nama_motif_norm}%',)
                )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            if batik_id is None and not isinstance(query, dict):
                query_str = normalize(query)
                if using_sqlite():
                    cursor.execute(
                        """
                        SELECT id FROM batik
                        WHERE LOWER(TRIM(
                            COALESCE(nama_motif, '') || ' ' || COALESCE(jenis_pewarnaan, '') || ' ' || COALESCE(warna_dominan, '')
                        )) LIKE %s
                        ORDER BY id ASC
                        LIMIT 1
                        """,
                        (f'%{query_str}%',)
                    )
                else:
                    cursor.execute(
                        """
                        SELECT id FROM batik
                        WHERE LOWER(TRIM(CONCAT_WS(' ', nama_motif, jenis_pewarnaan, warna_dominan))) LIKE %s
                        ORDER BY id ASC
                        LIMIT 1
                        """,
                        (f'%{query_str}%',)
                    )
                row = cursor.fetchone()
                if row:
                    batik_id = row['id']

            print(f"Resolved batik_id: {batik_id}")

            query_value = query if isinstance(query, str) else " | ".join(
                part for part in [nama_motif, jenis_pewarnaan, warna_dominan] if normalize(part)
            )

            if using_sqlite():
                cursor.execute(
                    """
                    INSERT INTO evaluations (batik_id, query, ap_score, num_relevant_items, num_non_relevant_items)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT(query) DO UPDATE SET
                        batik_id = excluded.batik_id,
                        ap_score = excluded.ap_score,
                        num_relevant_items = excluded.num_relevant_items,
                        num_non_relevant_items = excluded.num_non_relevant_items,
                        evaluated_at = CURRENT_TIMESTAMP
                    """,
                    (batik_id, query_value, ap_score, num_relevant_items, num_non_relevant_items)
                )
            else:
                cursor.execute(
                    """
                    INSERT INTO evaluations (batik_id, query, ap_score, num_relevant_items, num_non_relevant_items)
                    VALUES (%s, %s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                        batik_id = VALUES(batik_id),
                        ap_score = VALUES(ap_score),
                        num_relevant_items = VALUES(num_relevant_items),
                        num_non_relevant_items = VALUES(num_non_relevant_items),
                        evaluated_at = CURRENT_TIMESTAMP
                    """,
                    (batik_id, query_value, ap_score, num_relevant_items, num_non_relevant_items)
                )

            conn.commit()
            print("Evaluation saved and committed.")
    finally:
        conn.close()

def get_all_evaluations():
    """Get all evaluation results from database"""
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM evaluations ORDER BY ap_score DESC")
            results = cursor.fetchall()
            return results
    finally:
        conn.close()

def get_map_overall():
    """Calculate MAP (Mean Average Precision) from database"""
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT AVG(ap_score) as map_score FROM evaluations")
            result = cursor.fetchone()
            return result['map_score'] if result and result['map_score'] else 0.0
    finally:
        conn.close()

# ================= GROUND TRUTH FROM DATABASE =================

def get_ground_truth_from_db(query):
    """
    Get all documents that are relevant to the query from the database.
    A document is RELEVANT if it contains ALL query keywords in nama_motif or content.
    Returns a dict with motif names as keys and relevance info as values.
    Also returns counts of relevant and non-relevant documents.
    """
    import re
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
    
    # Stemmer
    factory = StemmerFactory()
    stemmer = factory.create_stemmer()
    
    # Preprocess query
    query_lower = query.lower()
    query_words_raw = query_lower.split()
    # Stem the query words
    query_words = [stemmer.stem(word) for word in query_words_raw]
    
    if not query_words:
        return {}, 0, 0
    
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            # Get all batik data with content
            cursor.execute("""
                SELECT nama_motif, deskripsi_preprocessed 
                FROM batik
            """)
            all_batiks = cursor.fetchall()
            
            ground_truth = {}
            relevant_count = 0
            non_relevant_count = 0
            
            for batik in all_batiks:
                nama_motif = batik['nama_motif']
                content = batik.get('deskripsi_preprocessed', '') or ''
                
                nama_motif_lower = nama_motif.lower()
                content_lower = content.lower() if content else ""
                
                # Check if all query words match
                matching_words = 0
                for word in query_words:
                    if word in nama_motif_lower or word in content_lower:
                        matching_words += 1
                
                # RELEVANT if all keywords match
                if matching_words == len(query_words):
                    ground_truth[nama_motif] = {'is_relevant': True, 'matches': matching_words}
                    relevant_count += 1
                else:
                    ground_truth[nama_motif] = {'is_relevant': False, 'matches': matching_words}
                    non_relevant_count += 1
            
            return ground_truth, relevant_count, non_relevant_count
            
    finally:
        conn.close()


def get_relevant_count_from_db(query):
    """
    Get the count of relevant documents for a query from database.
    """
    ground_truth, relevant_count, non_relevant_count = get_ground_truth_from_db(query)
    return relevant_count, non_relevant_count


def calculate_ap_from_db(query, results, top_n=10):
    """
    Calculate AP using ground truth from database.
    
    AP = (1/m) * Σ P(k)
    where m = total relevant documents in ground truth
    P(k) = precision at position k
    """
    import numpy as np
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
    
    factory = StemmerFactory()
    stemmer = factory.create_stemmer()
    
    query_lower = query.lower()
    query_words_raw = query_lower.split()
    query_words = [stemmer.stem(word) for word in query_words_raw]
    
    if not query_words or not results:
        return 0.0, 0, 0, 0
    
    # Get ground truth from database
    ground_truth, total_relevant_in_ground_truth, total_non_relevant = get_ground_truth_from_db(query)
    
    if total_relevant_in_ground_truth == 0:
        return 0.0, 0, 0, total_non_relevant
    
    # Adjust top_n to be >= relevant count
    adjusted_top_n = max(top_n, total_relevant_in_ground_truth)
    
    relevant_count_so_far = 0
    precision_sum = 0.0
    
    for k, result in enumerate(results[:adjusted_top_n], 1):
        nama_motif = result.get('nama_motif', '')
        
        rel_info = ground_truth.get(nama_motif, {'is_relevant': False, 'matches': 0})
        
        if rel_info['is_relevant']:
            relevant_count_so_far += 1
            precision_at_k = relevant_count_so_far / k
            precision_sum += precision_at_k
    
    # Calculate AP
    ap_score = precision_sum / total_relevant_in_ground_truth
    
    return float(ap_score), relevant_count_so_far, total_relevant_in_ground_truth, total_non_relevant


def populate_all_evaluations():
    """
    Populate all evaluation scores from batik data to database.
    This should be called when initializing the application.
    """
    import pandas as pd
    from recommender import initialize_model, calculate_ap_per_query
    
    conn = connect_database()
    try:
        with conn.cursor() as cursor:
            # Get all batik data
            cursor.execute("""
                SELECT batik.*, admin.nama_toko
                FROM batik
                JOIN admin ON batik.admin_id = admin.id
            """)
            all_batiks = cursor.fetchall()
            
            if not all_batiks:
                print("No batik data found in database")
                return
            
            # Convert to DataFrame
            batik_df = pd.DataFrame(all_batiks)
            batik_df['asal_daerah'] = 'Madura'
            batik_df = batik_df.rename(columns={'warna_dominan': 'warna'})
            
            # Initialize the recommender model
            initialize_model(batik_df)
            
            # Calculate AP for each unique motif and save to database
            processed_queries = set()
            
            for motif in batik_df['nama_motif'].unique():
                if motif in processed_queries:
                    continue
                
                # Calculate AP for this motif
                result = calculate_ap_per_query(motif, top_n=5)
                ap_score = result.get('ap_score', 0)
                
                # Get num_relevant_items and num_non_relevant_items from database
                relevant_count, non_relevant_count = get_relevant_count_from_db(motif)
                
                # Save to database
                if using_sqlite():
                    cursor.execute("""
                        INSERT INTO evaluations (query, ap_score, num_relevant_items, num_non_relevant_items)
                        VALUES (%s, %s, %s, %s)
                        ON CONFLICT(query) DO UPDATE SET
                            ap_score = excluded.ap_score,
                            num_relevant_items = excluded.num_relevant_items,
                            num_non_relevant_items = excluded.num_non_relevant_items,
                            evaluated_at = CURRENT_TIMESTAMP
                    """, (motif, float(ap_score), int(relevant_count), int(non_relevant_count)))
                else:
                    cursor.execute("""
                        INSERT INTO evaluations (query, ap_score, num_relevant_items, num_non_relevant_items)
                        VALUES (%s, %s, %s, %s)
                        ON DUPLICATE KEY UPDATE 
                            ap_score = VALUES(ap_score),
                            num_relevant_items = VALUES(num_relevant_items),
                            num_non_relevant_items = VALUES(num_non_relevant_items),
                            evaluated_at = CURRENT_TIMESTAMP
                    """, (motif, float(ap_score), int(relevant_count), int(non_relevant_count)))
                
                processed_queries.add(motif)
            
            conn.commit()
            print(f"Successfully populated {len(processed_queries)} evaluations to database")
            
    finally:
        conn.close()


if __name__ == "__main__":
    # Create table and migrate if needed
    create_evaluations_table()
    migrate_evaluations_table()
    
    # Populate all evaluations
    populate_all_evaluations()
    
    # Test getting MAP
    map_score = get_map_overall()
    print(f"Current MAP Score: {map_score}")
    
    # Test ground truth from database
    test_query = "kembang"
    gt, relevant_count, non_relevant_count = get_ground_truth_from_db(test_query)
    print(f"Ground truth for '{test_query}':")
    print(f"  - Relevant: {relevant_count}")
    print(f"  - Non-relevant: {non_relevant_count}")
    print(f"  - Total: {relevant_count + non_relevant_count}")
