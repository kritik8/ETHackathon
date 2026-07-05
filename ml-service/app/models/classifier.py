# Placeholder — NLP Classifier training script
# TODO (Kritik): Train scam/legitimate classifier
#   Options:
#     A) Fine-tune BERT (bert-base-uncased) on SMS Spam + Scam Call dataset
#     B) TF-IDF + XGBoost baseline (faster, good starting point)
#   Steps:
#     1. Load preprocessed data from data/processed/
#     2. Train-test split (80/20, stratified)
#     3. Train model, evaluate (F1, AUC-ROC, confusion matrix)
#     4. Save model artefacts to app/models/artefacts/
