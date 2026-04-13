
class Embedding:
    def __init__(self, vector: list[float]):
        self.vector = vector
    def dot(self, other: "Embedding") -> float:  
        if len(self.vector) != len(other.vector):  
            raise ValueError("Vector Size is Different")
        return sum(a * b for a, b in zip(self.vector, other.vector))
    def norm(self) -> float:
        return sum(x * x for x in self.vector) ** 0.5
    def cosine_similarity(self, other: "Embedding") -> float:
        return self.dot(other) / (self.norm() * other.norm())  

