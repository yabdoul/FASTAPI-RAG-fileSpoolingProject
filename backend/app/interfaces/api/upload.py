from __future__ import annotations

from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from app.application.dto.document_dto import DocumentResponse
from app.domain.document.entities import Document
from app.domain.exceptions.fileNotFound import FileNotFoundException
from app.domain.exceptions.invalidePath import invalidPathException
from app.interfaces.api.deps import (
	get_chunking_service,
	get_embedding_service,
	get_extraction_service,
	get_repository,
)

router = APIRouter(prefix="/upload", tags=["upload"])

BASE_DIR = Path(__file__).resolve().parents[3]
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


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


@router.post("/", response_model=DocumentResponse)
async def upload_document(
	file: UploadFile = File(...),
	repo=Depends(get_repository),
	chunking_service=Depends(get_chunking_service),
	embedding_service=Depends(get_embedding_service),
	extraction_service=Depends(get_extraction_service),
):
	if not file.filename:
		raise HTTPException(status_code=400, detail="Missing filename")

	suffix = Path(file.filename).suffix.lower()
	if suffix not in {".txt", ".pdf"}:
		raise HTTPException(status_code=400, detail="Unsupported file type")

	document_id = uuid4()
	file_path = UPLOAD_DIR / f"{document_id}{suffix}"

	content = await file.read()
	file_path.write_bytes(content)

	document = Document(
		id=document_id,
		filename=file.filename,
		storage_path=str(file_path),
		created_at=datetime.now(),
		updated_at=datetime.now(),
	)

	await repo.create_document(document)

	try:
		document.start_extracting()
		document.start_chunking()
		stream = extraction_service.execute(document.storage_path)
		chunks = chunking_service.execute(stream, document.id)
		if chunks:
			document.start_embedding()
			chunks = embedding_service.embed(chunks)
			await repo.create_chunks(chunks)
			document.make_ready(len(chunks))
		else:
			document.make_ready(0)
	except (invalidPathException, FileNotFoundException, ValueError) as exc:
		document.make_failed(str(exc))
		raise HTTPException(status_code=400, detail=str(exc)) from exc

	return _to_document_response(document)
