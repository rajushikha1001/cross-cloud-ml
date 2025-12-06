import boto3
from src.config.settings import settings

def s3():
    return boto3.client("s3", region_name=settings.aws_region)
