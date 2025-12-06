from pydantic import BaseModel
from src.utils.env import get_env

class Settings(BaseModel):
    env: str = get_env("ENV", "dev")
    aws_region: str = get_env("AWS_REGION", "ap-south-1")
    s3_bucket: str = get_env("S3_BUCKET", "ml-cross-cloud-bucket")
    azure_storage_account: str = get_env("AZURE_STORAGE_ACCOUNT", "")
    azure_container: str = get_env("AZURE_CONTAINER", "")
    model_key: str = "models/latest/model.pkl"
    raw_prefix: str = "raw/transactions/"
    blob_raw_prefix: str = "raw/transactions/"

settings = Settings()
