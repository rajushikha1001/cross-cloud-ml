from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from src.ml.inference import predict
from src.features.feature_builder import build_features

router = APIRouter()

class PredictItem(BaseModel):
    amount: float
    timestamp: str
    category: str

@router.post("/predict")
def predict_one(item: PredictItem, model=router.model):
    df = pd.DataFrame([item.dict()])
    feats = build_features(df)
    score = float(predict(model, feats)[0])
    return {"score": score}
