from sentence_transformers import SentenceTransformer


class MockTextEmbeddingModel:
    """
    Mock implementation simulating Vertex AI TextEmbeddingModel
    """

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def get_embeddings(self, texts):
        if isinstance(texts, str):
            texts = [texts]

        return self.model.encode(texts, convert_to_numpy=True)