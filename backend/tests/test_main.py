from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_application_starts(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
