from typing import List   
from sentence_transformers import  SentenceTransformer
class embeddingClient:   
    def __init__(self, model_name : str = "all-MiniLM-L6-v2"):
        self._model =  SentenceTransformer(model_name)  
    def embed(self , texts : List[str])->List[List[float]]:
        vectors = self._model.encode(texts)  
        return [vec.tolist()  for vec in vectors]  
