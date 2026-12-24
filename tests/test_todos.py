from fastapi.testclient import TestClient
import pytest
from main import app

@pytest.fixture 
def auth_headers(client):
    register = client.post("/register", json={"username":"Ali", "password": "okaaaaaa"}) 
    assert register.status_code== 201
    login = client.post("/login", json={"username":"Ali", "password": "okaaaaaa"})
    assert login.status_code == 200
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}



def test_post(client,auth_headers):
    payload = {"title": "Купить хлеб"}

    response = client.post("/todos",headers=auth_headers, json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Купить хлеб"
    assert data["done"] is False
    assert "id" in data
    assert data["id"] is not None
    

def test_get_todos_empty(client,auth_headers):
    response = client.get("/todos",headers=auth_headers)
    assert response.status_code == 200
    assert response.json() == []

def test_get_todo_not_found(client,auth_headers):
    response = client.get("/todos/999",headers=auth_headers)
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_update_todo(client,auth_headers):
    todo = client.post("/todos",headers=auth_headers, json={"title":"Купит Хлеб"}).json()
    response = client.patch(f"/todos/{todo['id']}",headers=auth_headers, json={"done": True})
    assert response.status_code == 200
    assert response.json() == {
        "id" : todo['id'],
        "title" : "Купит Хлеб",
        "done": True,
    }

def test_delete_todo(client,auth_headers):
    todo = client.post("/todos",headers=auth_headers, json={"title":"Купит Хлеб"}).json()

    response = client.delete(f"/todos/{todo['id']}",headers=auth_headers)
    assert response.status_code == 204 

    get_response = client.get(f"/todos/{todo['id']}",headers=auth_headers)
    assert get_response.status_code == 404

@pytest.mark.parametrize("title, expected_status", [
("", 422),         
    ("a", 201),         
    ("a" * 50, 201),  
    ("a" * 100, 201),  
    ("a" * 101, 422),   
    ("a" * 200, 422)
])
def test_create_todo_title_validation(client, title, expected_status,auth_headers):
    response = client.post("/todos", headers=auth_headers, json={"title": title})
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

    

def test_cannot_access_other_users_todo(client,auth_headers):
    create_response = client.post("/todos",headers=auth_headers,json={"title": "Buying car"})
    assert create_response.status_code== 201
    todo_id = create_response.json()["id"]
    
    user_b_credintals={"username": "John", "password": "12345678"}
    
    reg_b = client.post("/register", json= user_b_credintals)
    assert reg_b.status_code == 201
    
    log_b = client.post("/login", json = user_b_credintals)
    assert log_b.status_code == 200
    
    token_b = log_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}
    
    response = client.get(f"/todos/{todo_id}", headers=headers_b)
    assert response.status_code == 404
    
    response = client.patch(f"/todos/{todo_id}", headers=headers_b, json={"title": "buying toy"})
    assert response.status_code == 404
    
    response = client.delete(f"/todos/{todo_id}", headers=headers_b)
    assert response.status_code == 404
    
    response = client.get("/todos", headers=headers_b)
    assert response.status_code == 200
    assert response.json() == []
    
    response = client.get(f"/todos/{todo_id}",headers=auth_headers)
    assert response.status_code == 200
    
