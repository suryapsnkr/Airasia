class MockGenerativeModel:
    """
    Mock implementation simulating Vertex AI GenerativeModel
    """

    def __init__(self):
        self.expansion_rules = {
            "peak load": "high traffic autoscaling load balancing scalability infrastructure traffic spikes",
            "system reliability": "fault tolerance redundancy failover resilience monitoring",
            "database scaling": "replication sharding distributed database read scalability"
        }

    def expand_query(self, query: str):
        lower_query = query.lower()

        for key, value in self.expansion_rules.items():
            if key in lower_query:
                return f"{query} {value}"

        return query