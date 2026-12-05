from fastapi.testclient import TestClient
import pytest
import main
from main import app
@pytest.fixture(autouse=True)
def reset_state():
    main.todos.clear()
    main.next_id = 1

@pytest.fixture
def client():
    return TestClient(app)


