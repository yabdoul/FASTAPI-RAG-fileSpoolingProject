from typing import List
from app.domain.search.searchService import SearchService
from app.domain.chunk.entities import Chunk
from app.domain.document.value_objects import Embedding


class SimilaritySearch:
    def __init__(self, search_service: SearchService):
        self._search_service = search_service

    def execute(
        self,
        query_embedding: Embedding,
        chunks: List[Chunk],
        top_k: int = 5,
    ) -> List[Chunk]:
        return self._search_service.search(query_embedding, chunks, top_k)