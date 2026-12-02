from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_observation_endpoint():

    response = client.get(
        "/observations/"
    )

    assert response.status_code == 200
