from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID  


class DocumentStatus(str, Enum):
    UPLOADED = "UPLOADED"
    EXTRACTING = "EXTRACTING"
    CHUNKING = "CHUNKING"
    EMBEDDING = "EMBEDDING"
    READY = "READY"
    FAILED = "FAILED"


@dataclass
class Document:
    id : UUID  
    filename :  str   
    storage_path :  str   
    status :  DocumentStatus = DocumentStatus.UPLOADED
    chunk_count : int = 0
    error_message : Optional[str] = None
    created_at : datetime = field(default_factory=datetime.now)
    updated_at : datetime = field(default_factory=datetime.now)
    def start_embedding(self):    
        if self.status  != DocumentStatus.CHUNKING:  
            raise ValueError("File isn't In Chunked Yet")  
        self.status = DocumentStatus.EMBEDDING  
        self.updated_at = datetime.now()  
    def start_extracting(self):    
        if self.status != DocumentStatus.UPLOADED:  
            raise ValueError("File isn't in Uploaded Yet")
        self.status = DocumentStatus.EXTRACTING  
        self.updated_at = datetime.now()
    def start_chunking(self):    
        if self.status != DocumentStatus.EXTRACTING:  
            raise ValueError("File isn't in Extracted Yet ")   
        self.status  = DocumentStatus.CHUNKING     
        self.updated_at = datetime.now()
    def make_ready(self  , chunkCount :  int ):      
        if self.status != DocumentStatus.EMBEDDING:  
            raise ValueError("File isn't Embeded Yet")
        self.status = DocumentStatus.READY     
        self.chunk_count = chunkCount
        self.updated_at = datetime.now()
    def make_failed(self ,   error : str  ):  
        if self.status == DocumentStatus.FAILED:  
            raise ValueError("Document Already In Failed Status ")        
        self.status = DocumentStatus.FAILED   
        self.error_message = error
        self.updated_at = datetime.now()     
    
    
