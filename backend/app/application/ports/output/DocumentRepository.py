from abc  import ABC,abstractmethod
from app.domain.document.entities import Document  
from uuid import UUID   
from typing import Optional  

class DocumentRepository(ABC):
    @abstractmethod  
    def save(self , document : Document)->Document:
        pass
    @abstractmethod  
    def get_by_id(self ,  doc_id : UUID )->Optional[Document]:  
        pass  
    @abstractmethod
    def delete(self ,  doc_id  :UUID)->None:  
        pass   
    @abstractmethod  
    def  update(self , docuemnt : Document)->Document: 
        pass  
