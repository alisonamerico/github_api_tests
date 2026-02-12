def test_users_endpoint_performance(benchmark, client):
    """
    Measures response time of /users route.
    """
    benchmark(lambda: client.get('/users'))
