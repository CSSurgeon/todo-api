# ToDo API

A REST API for managing personal tasks with JWT authentication. Each user can create, view, update and delete only their own tasks.

## Features
- User registration and login with JWT tokens
- CRUD for tasks: create, list, get, update, delete
- Each user sees and edits only their own tasks
- Input validation (title length limits)
- Interactive API docs (Swagger UI)

## Tech stack
- Python 3.13
- FastAPI
- SQLAlchemy 2.0
- SQLite
- PyJWT
- pwdlib (Argon2)
- pytest

## Architecture
The project is split into three layers:
- **Router** (`main.py`): accepts HTTP requests and returns responses
- **Service** (`service.py`): business rules and errors (401, 404, 409)
- **Repository** (`repository.py`): only database queries

## Getting started
Clone the repository and create a virtual environment:
```bash
git clone https://github.com/CSSurgeon/todo-api
cd todo-api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create the `.env` file from the example:
```bash
copy .env.example .env
```

Generate a secret key and put it into `.env` as `SECRET_KEY=...`:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Run the server:
```bash
uvicorn main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Running tests
With your virtual environment active, run:
```bash
pytest -v
```
All **20 tests** cover the core functionality:
- **CRUD:** creating, listing, updating, and deleting tasks
- **Validation:** empty strings, length limits, and invalid data
- **Auth:** signup (including duplicate users) and login checks (wrong password, unknown user)
- **User profile (`/me`):** handling valid, missing, and broken tokens
- **Permissions:** making sure you can't see or edit other people's tasks

## Security
- Passwords hashed with Argon2
- Same 401 response for an incorrect username and an incorrect password, preventing user enumeration
- `DUMMY_HASH` used to mitigate timing attacks
- IDOR protection: queries filtered by `user_id`
- 404 returned instead of 403, so the API does not reveal that a task exists
- `SECRET_KEY` loaded from the environment, not hardcoded
- IDOR protection verified with mutation testing
