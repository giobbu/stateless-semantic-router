from unittest.mock import AsyncMock
import pytest
 
from app.dependencies.services import get_embedding_service
from app.main import app
from app.services.stateless import StatelessRoutingService
 
QUERY = "Find the best route for a scenic drive."
ROUTE = {"name": "scenic", "description": "A scenic drive."}
PAYLOAD = {"query": QUERY, "routes": [ROUTE]}
RANKED = {"route": ROUTE, "score": 0.9}


@pytest.fixture
def rank_routes(monkeypatch):
    """
    Fixture to mock the rank_routes method of StatelessRoutingService.
    """
    mock = AsyncMock(return_value=[RANKED]) # Mock the rank_routes method to return a predefined route with a score
    monkeypatch.setattr(StatelessRoutingService, "__init__", lambda self, **kw: None)  # Mock the __init__ method to do nothing
    monkeypatch.setattr(StatelessRoutingService, "rank_routes", mock, raising=False)  # Mock the rank_routes method to return the mock
    app.dependency_overrides[get_embedding_service] = lambda: None
    yield mock
    app.dependency_overrides.clear()

# successful payload

def test_success(client, rank_routes):
    response = client.post("/router", json=PAYLOAD)
    assert response.status_code == 200, response.json()
    assert response.json()["query"] == QUERY
    assert response.json()["routes"][0]["route"] == RANKED["route"]

# unprocessable payloads
def test_missing_query(client, rank_routes):
    response = client.post("/router", json={"routes": [ROUTE]})
    assert response.status_code == 422

def test_empty_routes(client, rank_routes):
    response = client.post("/router", json={"query": QUERY})
    assert response.status_code == 422

# service error
def test_service_error(client, rank_routes):
    rank_routes.side_effect = RuntimeError("boom")  # Simulate an error in the rank_routes method
    response = client.post("/router", json=PAYLOAD)
    assert response.status_code == 500

