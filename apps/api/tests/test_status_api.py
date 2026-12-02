from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_status_endpoint():

    response = client.get(
        "/status/"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
