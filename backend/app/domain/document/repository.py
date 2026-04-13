from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Sequence
from uuid import UUID
from app.domain.document.entities import Document, DocumentStatus
from app.domain.chunk.entities import Chunk


class DocumentRepository(ABC):
    @abstractmethod
    async def create_document(self, document: Document) -> Document:
        pass
    @abstractmethod
    async def get_document(self, document_id: UUID) -> Document | None:
        pass

    @abstractmethod
    async def list_documents(self, limit: int = 100, offset: int = 0) -> Sequence[Document]:
        pass

    @abstractmethod
    async def update_document_status(
        self,
        document_id: UUID,
        status: DocumentStatus,
        *,
        error_message: str | None = None,
        chunk_count: int | None = None,
    ) -> None:
        pass

    @abstractmethod
    async def create_chunks(self, chunks: Sequence[Chunk]) -> None:
        pass

    @abstractmethod
    async def list_chunks_by_document(self, document_id: UUID) -> Sequence[Chunk]:
        pass