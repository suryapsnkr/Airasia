from app.embeddings import MockTextEmbeddingModel
from app.query_expansion import MockGenerativeModel


class RetrievalEngine:
    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.embedding_model = MockTextEmbeddingModel()
        self.generative_model = MockGenerativeModel()

    def raw_vector_search(self, query, top_k=3):
        query_embedding = self.embedding_model.get_embeddings(query)

        return self.vector_store.search(query_embedding, top_k)

    def enhanced_search(self, query, top_k=3):
        expanded_query = self.generative_model.expand_query(query)

        query_embedding = self.embedding_model.get_embeddings(expanded_query)

        results = self.vector_store.search(query_embedding, top_k)

        return {
            "expanded_query": expanded_query,
            "results": results
        }