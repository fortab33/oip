from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_api_health_flow():

    status = client.get(
        "/status/"
    )

    assert status.status_code == 200

    assert status.json()["status"] == "healthy"


def test_observations_api():

    response = client.get(
        "/observations/"
    )

    assert response.status_code == 200


def test_alerts_api():

    response = client.get(
        "/alerts/"
    )

    assert response.status_code == 200
