from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200


def test_get_user():
    response = client.get("/api/users/me")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Test User"