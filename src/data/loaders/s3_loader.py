import io
import pandas as pd
from src.config.cloud_aws import s3
from src.config.settings import settings
from src.utils.logging import logger

def load_s3_csv(key: str) -> pd.DataFrame:
    logger.info(f"Loading from S3: {settings.s3_bucket}/{key}")
    obj = s3().get_object(Bucket=settings.s3_bucket, Key=key)
    data = obj["Body"].read()
    return pd.read_csv(io.BytesIO(data))
