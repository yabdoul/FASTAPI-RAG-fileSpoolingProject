from __future__ import annotations

from typing import Dict, List, Sequence
from uuid import UUID

from app.domain.chunk.entities import Chunk
from app.domain.document.entities import Document, DocumentStatus
from app.domain.document.repository import DocumentRepository


class InMemoryDocumentRepository(DocumentRepository):
    def __init__(self) -> None:
        self._documents: Dict[UUID, Document] = {}
        self._chunks: Dict[UUID, List[Chunk]] = {}

    async def create_document(self, document: Document) -> Document:
        self._documents[document.id] = document
        return document

    async def get_document(self, document_id: UUID) -> Document | None:
        return self._documents.get(document_id)

    async def list_documents(self, limit: int = 100, offset: int = 0) -> Sequence[Document]:
        items = list(self._documents.values())
        return items[offset:offset + limit]

    async def update_document_status(
        self,
        document_id: UUID,
        status: DocumentStatus,
        *,
        error_message: str | None = None,
        chunk_count: int | None = None,
    ) -> None:
        document = self._documents.get(document_id)
        if not document:
            return
        document.status = status
        if error_message is not None:
            document.error_message = error_message
        if chunk_count is not None:
            document.chunk_count = chunk_count

    async def create_chunks(self, chunks: Sequence[Chunk]) -> None:
        for chunk in chunks:
            self._chunks.setdefault(chunk._document_id, []).append(chunk)

    async def list_chunks_by_document(self, document_id: UUID) -> Sequence[Chunk]:
        return list(self._chunks.get(document_id, []))
