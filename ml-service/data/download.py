# Placeholder — Dataset download scripts
# TODO (Ishan / Kritik): Automate dataset acquisition
#
# Datasets to download:
#   1. Scam and Non-Scam Call Conversation Dataset
#      Source: Kaggle — search "scam call conversation dataset"
#      Command: kaggle datasets download -d <dataset-slug> -p data/raw/
#
#   2. SMS Spam Collection
#      Source: UCI ML Repository
#      URL: https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip
#
#   3. IEEE-CIS Fraud Detection
#      Source: Kaggle — ieee-fraud-detection competition
#      Command: kaggle competitions download -c ieee-fraud-detection -p data/raw/
#
# IMPORTANT: Requires KAGGLE_USERNAME and KAGGLE_KEY in .env
# Run: python data/download.py
