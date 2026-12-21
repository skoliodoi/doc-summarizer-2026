from fastapi import FastAPI

from routers.documents import router as documents_router
from routers.jobs import router as jobs_router

app = FastAPI()

app.include_router(router=documents_router, prefix="/v1")
app.include_router(router=jobs_router, prefix="/v1")
