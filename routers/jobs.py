from fastapi import APIRouter, HTTPException

from schemas.jobs import JobResponse
from store.jobs import get_job

router = APIRouter(prefix="/jobs")


@router.get("/{job_id}", response_model=JobResponse)
def get_job_details(job_id: str):
    job = get_job(job_id=job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
