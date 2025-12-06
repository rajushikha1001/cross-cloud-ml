import pandas as pd
from src.config.settings import settings
from src.data.loaders.s3_loader import load_s3_csv
from src.data.loaders.blob_loader import load_blob_csv
from src.features.feature_builder import build_features
from src.ml.train import train_model, save_model
from src.ml.model_registry import push_model_to_s3, push_model_to_blob
from src.utils.logging import logger

def run_pipeline():
    logger.info("Loading data from AWS S3 and Azure Blob")
    df_s3 = load_s3_csv(settings.raw_prefix + "transactions_s3.csv")
    df_blob = load_blob_csv(settings.blob_raw_prefix + "transactions_blob.csv")
    df = pd.concat([df_s3, df_blob], ignore_index=True)

    logger.info("Preparing labels and features")
    labels = (df["category"].fillna("").str.contains("fraud", case=False)).astype(int)
    feats = build_features(df)

    logger.info("Training model")
    model, auc = train_model(feats, labels)
    logger.info(f"Model AUC: {auc:.4f}")

    logger.info("Saving model locally")
    save_model(model, "artifacts/model.pkl")

    logger.info("Publishing model to both clouds")
    push_model_to_s3("artifacts/model.pkl")
    push_model_to_blob("artifacts/model.pkl")

if __name__ == "__main__":
    run_pipeline()
