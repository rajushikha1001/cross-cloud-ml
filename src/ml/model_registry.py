import io
from src.config.cloud_aws import s3
from src.config.cloud_azure import blob_service
from src.config.settings import settings
from src.utils.logging import logger

def push_model_to_s3(path: str):
    logger.info(f"Uploading model to s3://{settings.s3_bucket}/{settings.model_key}")
    with open(path, "rb") as f:
        s3().put_object(Bucket=settings.s3_bucket, Key=settings.model_key, Body=f.read())

def push_model_to_blob(path: str):
    logger.info(f"Uploading model to azure://{settings.azure_storage_account}/{settings.azure_container}/{settings.model_key}")
    bs = blob_service()
    cc = bs.get_container_client(settings.azure_container)
    with open(path, "rb") as f:
        cc.upload_blob(name=settings.model_key, data=io.BytesIO(f.read()), overwrite=True)
