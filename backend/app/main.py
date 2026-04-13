from fastapi import FastAPI

from app.interfaces.api.documents import router as documents_router
from app.interfaces.api.search import router as search_router
from app.interfaces.api.upload import router as upload_router

app = FastAPI()

app.include_router(documents_router)
app.include_router(search_router)
app.include_router(upload_router)

