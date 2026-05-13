from appfr.query_expansion import MockGenerativeModel



def test_query_expansion():
    model = MockGenerativeModel()

    expanded_query = model.expand_query(
        "How does the system handle peak load?"
    )

    assert "autoscaling" in expanded_query