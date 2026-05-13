import faiss
import numpy as np


class FAISSVectorStore:
    def __init__(self, dimension):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.documents = []

    def add_embeddings(self, embeddings, documents):
        embeddings = self._normalize(embeddings)

        self.index.add(embeddings)
        self.documents.extend(documents)

    def search(self, query_embedding, top_k=3):
        query_embedding = self._normalize(query_embedding)

        scores, indices = self.index.search(query_embedding, top_k)

        results = []

        for score, idx in zip(scores[0], indices[0]):
            results.append({
                "document": self.documents[idx],
                "score": float(score)
            })

        return results

    def _normalize(self, vectors):
        vectors = np.array(vectors).astype("float32")
        faiss.normalize_L2(vectors)
        return vectors