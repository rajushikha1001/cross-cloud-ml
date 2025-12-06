from fastapi.testclient import TestClient
from src.api.app import create_app
from src.ml.train import save_model
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import pandas as pd

def test_predict_endpoint(tmp_path):
    # Create a dummy trained model
    X = pd.DataFrame({"amount_log":[0.1, 0.5], "is_large":[0,1], "hour":[10, 11]})
    y = [0, 1]
    pipe = Pipeline([("scaler", StandardScaler()), ("clf", LogisticRegression(max_iter=1000))])
    pipe.fit(X, y)
    model_path = tmp_path/"model.pkl"
    save_model(pipe, str(model_path))

    app = create_app(str(model_path))
    client = TestClient(app)

    resp = client.post("/predict", json={"amount": 5.0, "timestamp": "2024-01-01T10:00:00Z", "category": "ok"})
    assert resp.status_code == 200
    assert "score" in resp.json()
