from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_alert_endpoint():

    response = client.get(
        "/alerts/"
    )

    assert response.status_code == 200
