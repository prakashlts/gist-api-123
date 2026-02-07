import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app=app)


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_octocat_gists():
    """Test getting gists for octocat user."""
    response = client.get("/octocat")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "octocat"
    assert "gists" in data
    assert isinstance(data["gists"], list) 

