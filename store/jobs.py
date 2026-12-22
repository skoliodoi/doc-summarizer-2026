from schemas.jobs import JobStatus
from schemas.documents import DocumentCategory

jobs = {}


def create_job(
        job_id: str,
        filename: str,
        category: DocumentCategory,
        s3_key: str
) -> None:
    jobs[job_id] = {
        "job_id": job_id,
        "status": JobStatus.QUEUED,
        "filename": filename,
        "category": category,
        "s3_key": s3_key,
    }


def get_job(job_id: str) -> dict | None:
    return jobs.get(job_id)
