from pydantic import BaseModel
from enum import StrEnum

from schemas.documents import DocumentCategory


class JobCreated(BaseModel):
    job_id: str


class JobStatus(StrEnum):
    QUEUED = "queued"
    DONE = "done"
    FAILED = "failed"
    PROCESSING = "processing"


class JobResponse(BaseModel):
    job_id: str
    status: JobStatus
    filename: str
    category: DocumentCategory
