class InMemoryChunkRepository:
    def __init__(self):
        self._chunks = []
    def save_all(self, chunks):
        self._chunks.extend(chunks)

    def get_all(self):
        return self._chunks