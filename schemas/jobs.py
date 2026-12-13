from pydantic import BaseModel


class JobCreated(BaseModel):
    job_id: str
