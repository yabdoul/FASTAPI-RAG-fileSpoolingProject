from typing import List
from app.domain.chunk.entities import Chunk  
from app.domain.document.value_objects import Embedding   


class SearchService:
    def search(
        self,
        query_embedding: Embedding,
        chunks: List[Chunk],
        top_k: int = 5,
        min_score: float = 0.0
    ) -> List[Chunk]:

        scored = []

        for chunk in chunks:
            if not chunk._embedding:
                continue

            score = query_embedding.cosine_similarity(chunk._embedding)
            if score < min_score:
                continue
            scored.append((chunk, score))
        scored.sort(key=lambda x: x[1], reverse=True)

        return [chunk for chunk, _ in scored[:top_k]]