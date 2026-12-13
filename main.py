from fastapi import FastAPI

from routers.documents import router as files_router

app = FastAPI()

app.include_router(router=files_router, prefix="/v1")
