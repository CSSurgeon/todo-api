import pytest
import main

@pytest.fixture(autouse=True)
def reset_state():
    main.todos.clear()
    main.next_id = 1



