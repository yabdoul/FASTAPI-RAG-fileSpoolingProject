from app.domain.document.entities import Document  
from app.domain.exceptions.fileNotFound import FileNotFoundException    
from app.domain.exceptions.invalidePath import invalidPathException   
from app.domain.chunk.services import ChunkingService
from app.domain.document.services import extractionService  
from app.domain.embedding.service import EmbeddingService   
from app.domain.chunk.entities import Chunk
from typing import List
from pathlib import Path    

class CreateChunk:

    def __init__(
        self,
        repo,
        chunking_service,
        embedding_service,
        extraction_service
    ):
        self._repo = repo
        self._chunking_service = chunking_service
        self._embedding_service = embedding_service
        self._extraction_service = extraction_service

    def execute(self, document: Document) -> List[Chunk]:

        if not document.storage_path:
            raise invalidPathException(document.storage_path)

        path = Path(document.storage_path)
        if not path.exists():
            raise FileNotFoundException(document.filename)

        if not path.is_file():
            raise invalidPathException(str(path))

        stream = self._extraction_service.execute(str(path))
        chunks = self._chunking_service.execute(stream, document.id)
        if not chunks:
            return []
        chunks = self._embedding_service.embed(chunks)



        return chunks
