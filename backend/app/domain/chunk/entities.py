from dataclasses import dataclass
from uuid import UUID
from typing import Optional
from app.domain.document.value_objects import Embedding
@dataclass
class Chunk:
    _id : UUID   
    _document_id : UUID  
    _text : str  
    _index : int   
    _char_count:int  
    _embedding :Optional[Embedding]
    def __post_init__(self ):  
        if not self._text  or not  self._text.strip() :  
            raise ValueError("Chunk Cannot Be Empty ")      
        self._char_count = len(self._text)
    def attach_embedding(self ,  embedding : Embedding)->None:   
        self._embedding = embedding   
    def preview(self ,  max_length  :  int  )->str:   
        if len(self._text) <= max_length:   
            return self._text  
        return  self._text[:max_length].rstrip() +"..."
    def is_embedded(self)->bool:  
        return self._embedding is not None  
    def belongs_to(self  , document_id : UUID )->bool  : 
        return self._document_id == document_id  
    
