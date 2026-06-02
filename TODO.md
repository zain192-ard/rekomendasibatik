# TODO - Perbaikan Content-Based Filtering

## Plan:

1. [x] Tingkatkan preprocessing text (lebih baik cleaning)
2. [x] Perbaiki feature weighting - berikan bobot lebih pada fitur penting
3. [x] Tambahkan handling untuk edge cases
4. [x] Optimasi TF-IDF parameters
5. [x] Perbaiki similarity calculation
6. [x] Test dan verifikasi perbaikan

## Summary:

- Created recommender_improved.py with improved Content-Based Filtering
- Updated app.py to use the new recommender
- Key improvements:
  - Better text preprocessing with stemming
  - Feature weighting system (nama_motif: 15, jenis_pewarnaan: 8, etc.)
  - Optimized TF-IDF parameters (sublinear_tf, smooth_idf, etc.)
  - Extended stopwords list
  - Better edge case handling
