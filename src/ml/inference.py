import joblib
import pandas as pd

def load_local_model(path: str):
    return joblib.load(path)

def predict(pipe, features: pd.DataFrame):
    return pipe.predict_proba(features)[:, 1]
