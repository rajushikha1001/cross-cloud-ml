from azure.storage.blob import BlobServiceClient
from src.config.settings import settings
from src.utils.env import get_env

def blob_service():
    connection_string = get_env("AZURE_STORAGE_CONNECTION_STRING", required=True)
    return BlobServiceClient.from_connection_string(connection_string)
