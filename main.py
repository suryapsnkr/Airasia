from app.dataset import load_documents
from app.embeddings import MockTextEmbeddingModel
from app.vector_store import FAISSVectorStore
from app.retrieval import RetrievalEngine
from app.benchmark import RetrievalBenchmark


def main():
    documents = load_documents("data/technical_docs.txt")

    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(documents)

    dimension = embeddings.shape[1]

    vector_store = FAISSVectorStore(dimension)

    vector_store.add_embeddings(embeddings, documents)

    retrieval_engine = RetrievalEngine(vector_store)

    benchmark = RetrievalBenchmark(retrieval_engine)

    queries = [
        "How does the system handle peak load?",
        "How is database scaling achieved?",
        "How does the platform improve reliability?"
    ]

    results = benchmark.run(queries)

    benchmark.save(results)

    for result in results:
        print("=" * 80)
        print(f"QUERY: {result['query']}\n")

        print("STRATEGY A — RAW VECTOR SEARCH")
        for item in result["strategy_a_raw_vector_search"]:
            print(f"Score: {item['score']:.4f}")
            print(item["document"])
            print()

        print("STRATEGY B — ENHANCED RETRIEVAL")
        print(
            f"Expanded Query: {result['strategy_b_enhanced_retrieval']['expanded_query']}\n"
        )

        for item in result["strategy_b_enhanced_retrieval"]["results"]:
            print(f"Score: {item['score']:.4f}")
            print(item["document"])
            print()


if __name__ == "__main__":
    main()