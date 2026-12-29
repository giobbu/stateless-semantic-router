

def test_health_check(client):
    """
    Test the health check endpoint of the semantic router.
    """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "semantic router is running"}