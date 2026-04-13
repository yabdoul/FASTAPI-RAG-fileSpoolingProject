from typing import List
from app.domain.document.value_objects import Embedding     
from app.domain.chunk.entities import Chunk
from app.infrastructure.embedding.openai_embedder import embeddingClient

class EmbeddingService:
    def __init__(self, client: embeddingClient, batch_size: int = 16):
        self._client = client
        self._batch_size = batch_size
    def embed(self, chunks: List[Chunk]) -> List[Chunk]:
        for i in range(0, len(chunks), self._batch_size):
            batch = chunks[i:i + self._batch_size]
            texts = [chunk._text for chunk in batch]
            vectors = self._client.embed(texts)
            for chunk, vector in zip(batch, vectors):
                chunk.attach_embedding(Embedding(vector))
        return chunks