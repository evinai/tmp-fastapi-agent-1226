from fastapi.testclient import TestClient


def test_create_thing_returns_201(client: TestClient):
    response = client.post("/things", json={"name": "example", "price": 1.0})
    assert response.status_code == 201


def test_get_thing_returns_created_thing(client: TestClient):
    created = client.post("/things", json={"name": "example", "price": 1.0}).json()
    response = client.get(f"/things/{created['id']}")
    assert response.json() == created


def test_get_thing_missing_returns_404(client: TestClient):
    response = client.get("/things/9999")
    assert response.status_code == 404


def test_create_thing_invalid_payload_returns_422(client: TestClient):
    response = client.post("/things", json={"name": "", "price": 0})
    assert response.status_code == 422
