from fastapi.testclient import TestClient
from main import app


def test_post(client):
    payload = {"title": "Купить хлеб"}

    response = client.post("/todos", json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Купить хлеб"
    assert data["done"] is False
    assert "id" in data
    assert data["id"] is not None

def test_get_todos_empty(client):
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.json() == []

def test_get_todo_not_found(client):
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_update_todo(client):
    todo = client.post("/todos", json={"title":"Купит Хлеб"}).json()
    response = client.patch(f"/todos/{todo['id']}", json={"done": True})
    assert response.status_code == 200
    assert response.json() == {
        "id" : todo['id'],
        "title" : "Купит Хлеб",
        "done": True,
    }

def test_delete_todo(client):
    todo = client.post("/todos", json={"title":"Купит Хлеб"}).json()

    response = client.delete(f"/todos/{todo['id']}")
    assert response.status_code == 204 

    get_response = client.get(f"/todos/{todo['id']}")
    assert get_response.status_code == 404

     
