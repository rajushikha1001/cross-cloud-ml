import pandas as pd
from src.features.feature_builder import build_features
from src.ml.train import train_model

def test_training_auc():
    df = pd.DataFrame([
        {"amount": 10, "timestamp": "2024-01-01T10:00:00Z", "category": "fraud"},
        {"amount": 1, "timestamp": "2024-01-01T11:00:00Z", "category": "ok"},
        {"amount": 7, "timestamp": "2024-01-01T12:00:00Z", "category": "fraud"},
        {"amount": 3, "timestamp": "2024-01-01T13:00:00Z", "category": "ok"},
    ])
    labels = (df["category"].str.contains("fraud")).astype(int)
    feats = build_features(df)
    model, auc = train_model(feats, labels)
    assert 0.0 <= auc <= 1.0
