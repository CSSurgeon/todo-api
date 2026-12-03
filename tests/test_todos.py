from fastapi.testclient import TestClient
from main import app

def test_post():
    client = TestClient(app)
    payload = {"title": "Купить хлеб"}

    response = client.post("/todos", json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Купить хлеб"
    assert data["done"] is False
    assert "id" in data
    assert data["id"] is not None






     
