import pandas as pd
from recommender import initialize_model, get_search_results_with_ap, calculate_ap_per_query, get_search_results

# Load CSV
try:
    df = pd.read_csv('Data_batik.csv', sep=';')
except Exception as e:
    print('Failed to read CSV:', e)
    raise

# Normalize column names if needed
if 'Motif Batik' in df.columns:
    df = df.rename(columns={'Motif Batik': 'nama_motif'})
if 'Deskripsi' in df.columns:
    df = df.rename(columns={'Deskripsi': 'deskripsi'})
if 'Warna Dominan' in df.columns:
    df = df.rename(columns={'Warna Dominan': 'warna_dominan'})

# Ensure required columns exist
if 'nama_motif' not in df.columns:
    df['nama_motif'] = df.iloc[:,0].astype(str)

# Prepare DataFrame expected by initialize_model
batik_df = df.copy()
batik_df['asal_daerah'] = 'Madura'
batik_df = batik_df.rename(columns={'warna_dominan': 'warna'})

initialize_model(batik_df)
print('Initialized TF-IDF on', len(batik_df), 'documents')

query = 'Bunga kembang tanjung'
results, ap_score, stats = get_search_results_with_ap(query, top_n=20)
print('\nQuery:', query)
print('AP score:', ap_score)
print('Stats:', stats)
print('\nTop results:')
for r in results[:20]:
    contrib = r.get('ap_contribution', 0.0)
    print(r['position'], r['nama_motif'], 'score=', r['cosine_score'], 'relevant=', r['is_relevant'], 'ap_contrib=', contrib)

print('\nAP per query function:', calculate_ap_per_query(query, top_n=20))
print('\nSearch results (filtered relevant only):')
print(get_search_results(query, top_n=20))
