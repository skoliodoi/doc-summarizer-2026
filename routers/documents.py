import asyncio

from fastapi import APIRouter, UploadFile, Form
from pathlib import PurePath
from schemas import DocumentCategory, JobCreated
from typing import Annotated
from uuid import uuid4

from aws.storage import upload_file_to_s3
from store.jobs import create_job
from config import BUCKET_KEY, BUCKET_NAME, DESTINATIONS

router = APIRouter(prefix="/documents")


@router.post("", status_code=202, response_model=JobCreated)
async def upload_documents(
        upload_file: UploadFile,
        destination: Annotated[
            DocumentCategory,
            Form()
        ]
):
    job_id = str(uuid4())
    file_extension = PurePath(upload_file.filename).suffix.lower()
    s3_destination = DESTINATIONS[destination]
    s3_key = f"{s3_destination}/{BUCKET_KEY}/{job_id}{file_extension}"
    await asyncio.to_thread(
        upload_file_to_s3,
        upload_file=upload_file,
        key=s3_key,
        bucket=BUCKET_NAME
    )
    create_job(
        job_id=job_id,
        filename=upload_file.filename,
        category=destination,
        s3_key=s3_key
    )
    return JobCreated(job_id=job_id)
