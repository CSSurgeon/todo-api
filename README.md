# Todo API

A simple RESTful API for creating, retrieving, updating, and deleting todo tasks, built with FastAPI.

## Tech Stack

- **Python** — application language
- **FastAPI** — web framework for building the REST API
- **Pydantic** — request and response data validation
- **pytest** — automated API tests

## API Endpoints

All endpoints use the `/todos` resource.

| Method | Endpoint | Description | Success Response |
|---|---|---|---|
| GET | `/todos` | Retrieve all todo tasks | `200 OK` |
| GET | `/todos/{todo_id}` | Retrieve a task by ID | `200 OK` |
| POST | `/todos` | Create a new task | `201 Created` |
| PATCH | `/todos/{todo_id}` | Partially update a task | `200 OK` |
| DELETE | `/todos/{todo_id}` | Delete a task | `204 No Content` |

### Error Responses

| Status Code | Description |
|---|---|
| `404 Not Found` | The requested todo task does not exist |
| `422 Unprocessable Entity` | The request body or path parameter failed validation |

### Todo Data

A todo task contains the following fields:

| Field | Type | Description |
|---|---|---|
| `id` | integer | Unique task identifier |
| `title` | string | Task title |
| `done` | boolean | Completion status (defaults to `false`) |

To create a task, send a JSON body:

```json
{
  "title": "Learn FastAPI"
}
```

To update a task, send only the fields you want to change:

```json
{
  "done": true
}
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/CSSurgeon/todo-api.git
cd todo-api
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn pydantic pytest httpx
```

### 4. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

- API: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs

## Running Tests

Run the test suite from the project root:

```bash
pytest -v
```

