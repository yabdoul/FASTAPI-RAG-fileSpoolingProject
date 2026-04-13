from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class ChunkResponse(BaseModel):
    id: UUID
    document_id: UUID
    text: str
    index: int
    char_count: int
    embedding: Optional[list[float]] = None


class SearchRequest(BaseModel):
    query: str
    document_id: UUID
    top_k: int = 5
    min_score: float = 0.3


class SearchResponse(BaseModel):
    items: list[ChunkResponse]
