from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.application.dto.document_dto import DocumentListResponse, DocumentResponse
from app.application.dto.chunk_dto import ChunkResponse
from app.domain.document.entities import Document
from app.interfaces.api.deps import get_repository

router = APIRouter(prefix="/documents", tags=["documents"])


def _to_document_response(document: Document) -> DocumentResponse:
	return DocumentResponse(
		id=document.id,
		filename=document.filename,
		storage_path=document.storage_path,
		status=document.status,
		chunk_count=document.chunk_count,
		error_message=document.error_message,
		created_at=document.created_at,
		updated_at=document.updated_at,
	)


@router.get("/", response_model=DocumentListResponse)
async def list_documents(limit: int = 100, offset: int = 0, repo=Depends(get_repository)):
	documents = await repo.list_documents(limit=limit, offset=offset)
	items = [_to_document_response(doc) for doc in documents]
	return DocumentListResponse(items=items, total=len(items))


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(document_id: UUID, repo=Depends(get_repository)):
	document = await repo.get_document(document_id)
	if not document:
		raise HTTPException(status_code=404, detail="Document not found")
	return _to_document_response(document)


@router.get("/{document_id}/chunks", response_model=List[ChunkResponse])
async def list_document_chunks(document_id: UUID, repo=Depends(get_repository)):
	document = await repo.get_document(document_id)
	if not document:
		raise HTTPException(status_code=404, detail="Document not found")
	chunks = await repo.list_chunks_by_document(document_id)
	return [
		ChunkResponse(
			id=chunk._id,
			document_id=chunk._document_id,
			text=chunk._text,
			index=chunk._index,
			char_count=chunk._char_count,
			embedding=chunk._embedding.vector if chunk._embedding else None,
		)
		for chunk in chunks
	]
