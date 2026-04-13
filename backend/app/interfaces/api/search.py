from fastapi import APIRouter, Depends, HTTPException

from app.application.dto.chunk_dto import ChunkResponse, SearchRequest, SearchResponse
from app.domain.document.value_objects import Embedding
from app.interfaces.api.deps import get_embedding_client, get_repository, get_search_service

router = APIRouter(prefix="/search", tags=["search"])


@router.post("/", response_model=SearchResponse)
async def search(request: SearchRequest, repo=Depends(get_repository), search_service=Depends(get_search_service), embedder=Depends(get_embedding_client)):
	document = await repo.get_document(request.document_id)
	if not document:
		raise HTTPException(status_code=404, detail="Document not found")
	chunks = await repo.list_chunks_by_document(request.document_id)
	if not chunks:
		return SearchResponse(items=[])
	vector = embedder.embed([request.query])[0]
	query_embedding = Embedding(vector)
	results = search_service.search(
		query_embedding,
		list(chunks),
		request.top_k,
		request.min_score,
	)
	return SearchResponse(
		items=[
			ChunkResponse(
				id=chunk._id,
				document_id=chunk._document_id,
				text=chunk._text,
				index=chunk._index,
				char_count=chunk._char_count,
				embedding=chunk._embedding.vector if chunk._embedding else None,
			)
			for chunk in results
		]
	)
