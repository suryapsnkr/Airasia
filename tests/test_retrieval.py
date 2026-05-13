from app.embeddings import MockTextEmbeddingModel
from app.vector_store import FAISSVectorStore
from app.retrieval import RetrievalEngine



def test_retrieval_pipeline():
    docs = [
        "Autoscaling handles traffic spikes efficiently.",
        "Redis caching improves application performance."
    ]

    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(docs)

    vector_store = FAISSVectorStore(embeddings.shape[1])

    vector_store.add_embeddings(embeddings, docs)

    retrieval_engine = RetrievalEngine(vector_store)

    results = retrieval_engine.raw_vector_search(
        "How are traffic spikes handled?"
    )

    assert len(results) > 0