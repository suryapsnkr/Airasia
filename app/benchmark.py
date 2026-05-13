import json


class RetrievalBenchmark:
    def __init__(self, retrieval_engine):
        self.retrieval_engine = retrieval_engine

    def run(self, queries):
        benchmark_results = []

        for query in queries:
            raw_results = self.retrieval_engine.raw_vector_search(query)

            enhanced_results = self.retrieval_engine.enhanced_search(query)

            benchmark_results.append({
                "query": query,
                "strategy_a_raw_vector_search": raw_results,
                "strategy_b_enhanced_retrieval": enhanced_results
            })

        return benchmark_results

    def save(self, results, output_file="retrieval_results.json"):
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)