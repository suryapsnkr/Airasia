from app.embeddings import MockTextEmbeddingModel


def test_embeddings_generation():
    model = MockTextEmbeddingModel()

    embeddings = model.get_embeddings(["test sentence"])

    assert embeddings.shape[0] == 1