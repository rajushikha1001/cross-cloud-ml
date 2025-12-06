import pandas as pd
from src.features.feature_builder import build_features

def test_feature_builder():
    df = pd.DataFrame([{"amount": 10.0, "timestamp": "2024-01-01T10:00:00Z", "category": "ok"}])
    feats = build_features(df)
    assert {"amount_log", "is_large", "hour"}.issubset(set(feats.columns))
