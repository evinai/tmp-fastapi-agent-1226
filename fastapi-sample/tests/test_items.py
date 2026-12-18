from fastapi.testclient import TestClient


def test_create_item_returns_201(client: TestClient):
    response = client.post("/items", json={"name": "pen", "price": 1.5})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "name": "pen", "price": 1.5}


def test_get_item_returns_created_item(client: TestClient):
    created = client.post("/items", json={"name": "pen", "price": 1.5}).json()
    response = client.get(f"/items/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_list_items_returns_all_created_items(client: TestClient):
    client.post("/items", json={"name": "pen", "price": 1.5})
    client.post("/items", json={"name": "ink", "price": 4.0})
    response = client.get("/items")
    assert [item["name"] for item in response.json()] == ["pen", "ink"]


def test_list_items_empty_database_returns_empty_list(client: TestClient):
    assert client.get("/items").json() == []


def test_get_item_missing_returns_404(client: TestClient):
    response = client.get("/items/9999")
    assert response.status_code == 404


def test_create_item_invalid_price_returns_422(client: TestClient):
    response = client.post("/items", json={"name": "pen", "price": 0})
    assert response.status_code == 422
