from app.domain.exceptions.invalidePath  import invalidPathException  
from typing import List
from typing import Iterator

class extractionService:  
    def __init__(self ,  chunk_size : int = 1024  ):    
        self._chunk_size = chunk_size   
    def execute(self ,  file_path : str )->Iterator[str]:  
        if not file_path: 
            raise invalidPathException(file_path)  
        if file_path.endswith(".txt"):  
            return  self._process_txt(file_path)
        elif file_path.endswith(".pdf"):  
            return self._extract_pdf(file_path) 
        else: 
            return []   
        
    def _process_txt(self, file_path: str) -> Iterator[str]:
        buffer = ""
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            while True:
                chunk = f.read(self._chunk_size)
                if not chunk:
                    break
                buffer += chunk
                while len(buffer) >= self._chunk_size:
                    yield buffer[:self._chunk_size]
                    buffer = buffer[self._chunk_size:]
        if buffer:
            yield buffer  

    def _extract_pdf(self, file_path: str) -> Iterator[str]:
        buffer = ""
        try:
            import pdfplumber  # type: ignore[import-not-found]
        except ImportError as exc:
            raise RuntimeError("pdfplumber is required to extract PDF files") from exc
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if not text:
                    continue
                buffer += text
                while len(buffer) >= self._chunk_size:
                    yield buffer[:self._chunk_size]
                    buffer = buffer[self._chunk_size:]
        if buffer:
            yield buffer