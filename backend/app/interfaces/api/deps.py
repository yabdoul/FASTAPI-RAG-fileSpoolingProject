from __future__ import annotations

from app.domain.chunk.services import ChunkingService
from app.domain.document.services import extractionService
from app.domain.embedding.service import EmbeddingService
from app.domain.search.searchService import SearchService
from app.infrastructure.db.InMemoryDocumentRepo import InMemoryDocumentRepository
from app.infrastructure.embedding.openai_embedder import embeddingClient


_repo = InMemoryDocumentRepository()
_embedder = embeddingClient()
_chunking_service = ChunkingService()
_extraction_service = extractionService()
_embedding_service = EmbeddingService(_embedder)
_search_service = SearchService()


def get_repository() -> InMemoryDocumentRepository:
    return _repo


def get_chunking_service() -> ChunkingService:
    return _chunking_service


def get_extraction_service() -> extractionService:
    return _extraction_service


def get_embedding_service() -> EmbeddingService:
    return _embedding_service


def get_search_service() -> SearchService:
    return _search_service


def get_embedding_client() -> embeddingClient:
    return _embedder
