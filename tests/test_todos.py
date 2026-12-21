from fastapi.testclient import TestClient
import pytest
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

@pytest.mark.parametrize("title, expected_status", [
("", 422),         
    ("a", 201),         
    ("a" * 50, 201),  
    ("a" * 100, 201),  
    ("a" * 101, 422),   
    ("a" * 200, 422)
])
def test_create_todo_title_validation(client, title, expected_status):
    response = client.post("/todos", json={"title": title})
    assert response.status_code == expected_status
     
def test_register_success(client):
    response = client.post("/register", json={"username":"Ali", "password": "okaaaaaa"})
    
    assert response.status_code== 201
    data = response.json()
    assert data["username"] == "Ali" 
    assert "id" in data
    assert "password" not in data

def test_register_duplicate(client):
    payload = {"username": "Ali", "password": "okaaaaaa"}
    first_response = client.post("/register", json=payload)
    assert first_response.status_code == 201
    secound_response = client.post("/register", json=payload)
    assert secound_response.status_code == 409
def test_login_success(client):
    payload = {"username": "John", "password": "okaaaaaa"}
    register_response = client.post("/register", json=payload)
    assert register_response.status_code == 201
    login_response = client.post("/login", json=payload)
    assert login_response.status_code == 200
    data = login_response.json()

    assert data["access_token"]
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password(client):
    register_response = client.post("/register", json={"username": "John", "password": "okaaaaaa"})
    assert register_response.status_code == 201
    login_response = client.post("/login", json={"username": "John", "password": "akaaaaaa"})
    assert login_response.status_code == 401

def test_login_unknown_user(client):
    register_response = client.post("/register", json={"username": "John", "password": "okaaaaaa"})
    assert register_response.status_code == 201
    login_response = client.post("/login", json={"username": "Alex", "password": "akaaaaaa"})
    assert login_response.status_code == 401 
    assert login_response.json()["detail"] == "Incorrect username or password" 

def test_me_success(client):
    register_response = client.post("/register", json={"username": "John", "password": "12345678"})
    assert register_response.status_code == 201
    login_response = client.post("/login", json={"username": "John", "password": "12345678"})
    assert login_response.status_code == 200 
    token = login_response.json()["access_token"]
    me_response= client.get(
        "/me",  headers={"Authorization": f"Bearer {token}"},)
    assert me_response.status_code == 200
    data = me_response.json()
    assert data["username"] == "John"
    assert "id" in data
    assert "password" not in data
    assert "hashed_password" not in data 


def test_me_without_token(client): 
    me_response= client.get(
            "/me")
    assert me_response.status_code == 401 
def test_me_invalid_token(client):
    me_response= client.get(
            "/me",  headers={"Authorization": f"Bearer abc "})
    assert me_response.status_code == 401
    data = me_response.json()
    assert data["detail"] == "Invalid or expired token"

    

