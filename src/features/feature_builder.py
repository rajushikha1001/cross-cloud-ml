import pandas as pd

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["amount_log"] = (df["amount"] + 1).apply(lambda x: __import__("math").log(x))
    df["is_large"] = (df["amount"] > df["amount"].median()).astype(int)
    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    return df[["amount_log", "is_large", "hour"]]
