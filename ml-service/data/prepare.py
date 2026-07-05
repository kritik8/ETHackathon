# Placeholder — Dataset preparation and preprocessing scripts
# TODO (Kritik): After download.py runs:
#   1. Load raw CSVs from data/raw/
#   2. Unify label columns (spam/ham → scam/legitimate)
#   3. Clean text (lowercase, remove special chars, deduplicate)
#   4. Train/test split (80/20, stratified by label)
#   5. Generate sentence-transformer embeddings for ChromaDB indexing
#   6. Save processed splits to data/processed/
#   Run: python data/prepare.py
