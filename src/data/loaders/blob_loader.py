import io
import pandas as pd
from src.config.cloud_azure import blob_service
from src.config.settings import settings
from src.utils.logging import logger

def load_blob_csv(name: str) -> pd.DataFrame:
    logger.info(f"Loading from Azure Blob: {settings.azure_storage_account}/{settings.azure_container}/{name}")
    bs = blob_service()
    container_client = bs.get_container_client(settings.azure_container)
    downloader = container_client.download_blob(name)
    data = downloader.readall()
    return pd.read_csv(io.BytesIO(data))
