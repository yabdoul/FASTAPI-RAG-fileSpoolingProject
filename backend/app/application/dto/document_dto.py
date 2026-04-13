from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel
from app.domain.document.entities import DocumentStatus


class DocumentResponse(BaseModel):
    id: UUID
    filename: str
    storage_path: str
    status: DocumentStatus
    chunk_count: int
    error_message: Optional[str]
    created_at: datetime
    updated_at: datetime


class DocumentListResponse(BaseModel):
    items: list[DocumentResponse]
    total: int
