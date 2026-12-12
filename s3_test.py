import boto3
from mypy_boto3_s3 import S3Client
from pathlib import Path
from config import SOURCE_FILES_DIR, DOWNLOADS_DIR

session = boto3.Session(profile_name="doc-summarizer")
s3: S3Client = session.client(service_name="s3")

BUCKET_NAME = "u1-doc-summarizer-2026"
BUCKET_KEY = "uploads"
DEFAULT_FILENAME = "koncept.pdf"


def upload_file_to_s3(file_path: Path):
    s3.upload_file(
        Filename=str(file_path),
        Bucket=BUCKET_NAME,
        Key=f"{BUCKET_KEY}/{file_path.name}"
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


def list_and_download_s3_objects(bucket_name: str):
    response = s3.list_objects_v2(Bucket=bucket_name)
    for obj in response.get("Contents", []):
        filename = str(obj["Key"]).rsplit("/")[-1]
        download_file_from_s3(
            bucket_name=bucket_name,
            s3_bucket_key=obj["Key"],
            download_directory=DOWNLOADS_DIR/filename,
        )
        print(obj["Key"], obj["Size"])


if __name__ == "__main__":
    for f in SOURCE_FILES_DIR.iterdir():
        if f.is_file():
            upload_file_to_s3(file_path=f)

    download_file_from_s3(
        bucket_name=BUCKET_NAME,
        s3_bucket_key=f"{BUCKET_KEY}/{DEFAULT_FILENAME}",
        destination=DOWNLOADS_DIR / DEFAULT_FILENAME
    )
