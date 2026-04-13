from typing import Iterator, List
from uuid import uuid4
from app.domain.chunk.entities import Chunk


class ChunkingService:

    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        self.chunk_size = chunk_size
        self.overlap = overlap

        if overlap >= chunk_size:
            raise ValueError("Overlap must be smaller than chunk size")
    def execute(self, stream: Iterator[str], document_id) -> List[Chunk]:
        buffer = ""
        chunks: List[Chunk] = []
        index = 0

        for text in stream:
            buffer += text
            while len(buffer) >= self.chunk_size:
                chunk_text = buffer[:self.chunk_size]
                chunk = Chunk(
                    _id=uuid4(),
                    _document_id=document_id,
                    _text=chunk_text,
                    _index=index,
                    _char_count=len(chunk_text),
                    _embedding=None
                )
                chunks.append(chunk)
                index += 1
                buffer = buffer[self.chunk_size - self.overlap:]

        if buffer:
            chunk = Chunk(
                _id=uuid4(),
                _document_id=document_id,
                _text=buffer,
                _index=index,
                _char_count=len(buffer),
                _embedding=None
            )
            chunks.append(chunk)

        return chunks