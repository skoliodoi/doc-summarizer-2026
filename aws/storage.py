from fastapi import UploadFile
from pathlib import Path

from mypy_boto3_s3 import S3Client
from .config import session

s3: S3Client = session.client(service_name="s3")


def upload_file_to_s3(upload_file: UploadFile, key: str, bucket: str):
    s3.upload_fileobj(
        Fileobj=upload_file.file,
        Bucket=bucket,
        Key=key
    )


def download_file_from_s3(
    bucket_name: str,
    s3_bucket_key: str,
    destination: Path,
):
    destination.parent.mkdir(parents=True, exist_ok=True)
    s3.download_file(
        Bucket=bucket_name,
        Key=s3_bucket_key,
        Filename=str(destination)
    )
