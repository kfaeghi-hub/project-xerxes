from fastapi.testclient import TestClient

from xerxes.coordinator.app import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_api_version() -> None:
    response = client.get("/v1")
    assert response.status_code == 200
    assert response.json()["api"] == "v1"
