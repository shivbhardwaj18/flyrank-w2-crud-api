# Task Management CRUD API

A clean, production-grade in-memory RESTful CRUD API built with **Python 3.10+**, **FastAPI**, and **Uvicorn** for task management.

> **FlyRank Internship Program — Backend Track**  
> **Assignment:** W2 A1 — Build Your First CRUD API  
> **Student:** Shiv Bhardwaj  
> **Environment:** Windows PowerShell / Google Antigravity IDE

---

## 1. Project Overview

The **Task Management CRUD API** provides a complete set of endpoints to create, read, update, and delete tasks in an in-memory data store. It adheres to strict REST conventions, provides custom JSON error formatting, enforces input validation with HTTP 400 responses, and generates interactive OpenAPI documentation via Swagger UI.

### Key Highlights
- **In-Memory Storage**: Data is kept exclusively in a native Python list in memory. No database (SQLite, MongoDB, PostgreSQL, etc.) or persistent file storage (JSON/CSV) is used. Data resets cleanly upon server restart.
- **Strict HTTP Status Codes**: Returns semantic HTTP status codes (`200 OK`, `201 Created`, `204 No Content`, `400 Bad Request`, `404 Not Found`).
- **Standardized Error Format**: Custom JSON error responses return `{"error": "<message>"}` instead of FastAPI's default 422 validation structure or `"detail"` format.
- **Zero ID Collision**: Auto-incrementing identifier counter ensures new tasks receive unique IDs even after previous tasks are deleted.
- **Interactive Documentation**: Auto-generated Swagger UI available at `/docs` with request models, response schemas, and interactive "Try it out" capabilities.

---

## 2. Technology Stack

- **Language:** Python 3.10+ (tested on Python 3.13.5)
- **Web Framework:** [FastAPI](https://fastapi.tiangolo.com/) (v0.141.1)
- **ASGI Server:** [Uvicorn](https://www.uvicorn.org/) (v0.52.3)
- **Data Validation & Schemas:** [Pydantic](https://docs.pydantic.dev/) v2 (v2.10.6)
- **Interactive Docs:** Swagger UI / OpenAPI 3.1
- **Testing & Verification:** Windows `curl.exe` and PowerShell

---

## 3. Project Structure

```text
flyrank-w2-crud-api/
│
├── main.py              # Application entry point, endpoints, schemas, and error handlers
├── requirements.txt     # Python project dependencies
├── README.md            # Comprehensive project documentation
├── .gitignore           # Git ignore patterns (.venv, __pycache__, .env)
│
└── docs/
    └── swagger-ui.png   # Verified high-resolution Swagger UI screenshot
```

---

## 4. In-Memory Data Storage Architecture

All tasks are stored in a top-level Python list:

```python
tasks = [
    {"id": 1, "title": "Learn Python", "done": False},
    {"id": 2, "title": "Learn FastAPI", "done": False},
    {"id": 3, "title": "Build CRUD API", "done": True},
]
```

### Important Behavior:
- **Ephemeral**: The task list exists only in RAM while the server process runs.
- **Server Restart**: Whenever the Uvicorn server is restarted or terminated, all modified or newly created tasks disappear, and the initial state of 3 sample tasks is restored.
- **No Persistence**: No relational database, document database, or file system writes are performed.

---

## 5. Installation & Setup

### Prerequisites
- Python 3.10 or higher installed on your system.
- Git installed.

### 1. Clone the Repository
```powershell
git clone <repository-url>
cd flyrank-w2-crud-api
```

### 2. Create and Activate Virtual Environment
On Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

---

## 6. Running the Server

Start the API server using Uvicorn with auto-reload:

```powershell
python -m uvicorn main:app --reload --port 8000
```

Once started, the API is accessible at:
- **Root Endpoint:** `http://127.0.0.1:8000/`
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **Alternative ReDoc:** `http://127.0.0.1:8000/redoc`
- **OpenAPI Schema:** `http://127.0.0.1:8000/openapi.json`

---

## 7. API Endpoints Reference

| Method | Endpoint | Description | Request Body | Success Status | Error Status |
|---|---|---|---|---|---|
| `GET` | `/` | API metadata and endpoint directory | None | `200 OK` | — |
| `GET` | `/health` | Server health check | None | `200 OK` | — |
| `GET` | `/tasks` | List all tasks | None | `200 OK` | — |
| `GET` | `/tasks/{id}` | Retrieve a task by ID | None | `200 OK` | `404 Not Found` |
| `POST` | `/tasks` | Create a new task | `{"title": "..."}` | `201 Created` | `400 Bad Request` |
| `PUT` | `/tasks/{id}` | Update title and/or done status | `{"title": "...", "done": ...}` | `200 OK` | `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/tasks/{id}` | Delete task from memory | None | `204 No Content` | `404 Not Found` |

---

## 8. Request & Response Examples

### 1. Root Endpoint
**Request:**
```http
GET / HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`200 OK`):**
```json
{
  "name": "Task API",
  "version": "1.0",
  "endpoints": ["/tasks"]
}
```

---

### 2. Health Check
**Request:**
```http
GET /health HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`200 OK`):**
```json
{
  "status": "ok"
}
```

---

### 3. Get All Tasks
**Request:**
```http
GET /tasks HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`200 OK`):**
```json
[
  {
    "id": 1,
    "title": "Learn Python",
    "done": false
  },
  {
    "id": 2,
    "title": "Learn FastAPI",
    "done": false
  },
  {
    "id": 3,
    "title": "Build CRUD API",
    "done": true
  }
]
```

---

### 4. Get Task by ID
**Request (Valid ID):**
```http
GET /tasks/1 HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`200 OK`):**
```json
{
  "id": 1,
  "title": "Learn Python",
  "done": false
}
```

**Request (Unknown ID):**
```http
GET /tasks/99 HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`404 Not Found`):**
```json
{
  "error": "Task 99 not found"
}
```

---

### 5. Create Task
**Request (Valid Creation):**
```http
POST /tasks HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json

{
  "title": "Buy milk"
}
```
**Response (`201 Created`):**
```json
{
  "id": 4,
  "title": "Buy milk",
  "done": false
}
```

**Validation Error Cases (`400 Bad Request`):**
- Missing `title`: `{}` &rarr; `{"error": "Title is required"}`
- Empty string: `{"title": ""}` &rarr; `{"error": "Title is required"}`
- Whitespace only: `{"title": "   "}` &rarr; `{"error": "Title is required"}`
- Non-string: `{"title": 123}` &rarr; `{"error": "Title must be a string"}`

---

### 6. Update Task
**Request (Update Title and Done):**
```http
PUT /tasks/1 HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json

{
  "title": "Master Python",
  "done": true
}
```
**Response (`200 OK`):**
```json
{
  "id": 1,
  "title": "Master Python",
  "done": true
}
```

**Request (Done-Only Update):**
```http
PUT /tasks/2 HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json

{
  "done": true
}
```
**Response (`200 OK`):**
```json
{
  "id": 2,
  "title": "Learn FastAPI",
  "done": true
}
```

**Validation Error Cases (`400 Bad Request`):**
- Empty body `{}` &rarr; `{"error": "Request body cannot be empty"}`
- Empty title `{"title": "  "}` &rarr; `{"error": "Title cannot be empty"}`
- Non-boolean done `{"done": "true"}` &rarr; `{"error": "Done must be a boolean"}`

**Unknown ID (`404 Not Found`):**
- `PUT /tasks/99` &rarr; `{"error": "Task 99 not found"}`

---

### 7. Delete Task
**Request (Valid Deletion):**
```http
DELETE /tasks/1 HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`204 No Content`):**
```http
HTTP/1.1 204 No Content
date: Fri, 20 Nov 2026 10:24:19 GMT
server: uvicorn
```
*(Response body is completely empty, as required by RFC 9110).*

**Request (Unknown ID):**
```http
DELETE /tasks/99 HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (`404 Not Found`):**
```json
{
  "error": "Task 99 not found"
}
```

---

## 9. Verified Test Results Matrix

The implementation was rigorously verified using live `curl.exe` calls against all test criteria:

| # | HTTP Method | Endpoint | Payload / Scenario | Expected Status | Verified Status | Result |
|---|---|---|---|---|---|:---:|
| 1 | `GET` | `/` | — | `200 OK` | `200 OK` | PASS |
| 2 | `GET` | `/health` | — | `200 OK` | `200 OK` | PASS |
| 3 | `GET` | `/tasks` | — | `200 OK` | `200 OK` | PASS |
| 4 | `GET` | `/tasks/1` | Existing task | `200 OK` | `200 OK` | PASS |
| 5 | `GET` | `/tasks/99` | Non-existent ID | `404 Not Found` | `404 Not Found` | PASS |
| 6 | `POST` | `/tasks` | `{"title": "Buy milk"}` | `201 Created` | `201 Created` | PASS |
| 7 | `POST` | `/tasks` | `{}` (missing title) | `400 Bad Request` | `400 Bad Request` | PASS |
| 8 | `PUT` | `/tasks/1` | `{"title": "Master Python", "done": true}` | `200 OK` | `200 OK` | PASS |
| 9 | `PUT` | `/tasks/99` | `{"title": "Test"}` (unknown ID) | `404 Not Found` | `404 Not Found` | PASS |
| 10 | `PUT` | `/tasks/1` | `{}` (empty body) | `400 Bad Request` | `400 Bad Request` | PASS |
| 11 | `DELETE` | `/tasks/1` | Existing task | `204 No Content` | `204 No Content` | PASS |
| 12 | `DELETE` | `/tasks/99` | Non-existent ID | `404 Not Found` | `404 Not Found` | PASS |

---

## 10. Actual Verified `curl -i` Terminal Output

Here is the authentic, unedited output from our automated test suite execution:

```powershell
PS C:\Users\Shiv Bhardwaj\FLYRANK ASSIGNMENTS\flyrank-w2-crud-api> curl.exe -i -s -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d "{\"title\": \"Buy milk\"}"
HTTP/1.1 201 Created
date: Fri, 20 Nov 2026 10:11:23 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":4,"title":"Buy milk","done":false}

PS C:\Users\Shiv Bhardwaj\FLYRANK ASSIGNMENTS\flyrank-w2-crud-api> curl.exe -i -s -X DELETE http://127.0.0.1:8000/tasks/1
HTTP/1.1 204 No Content
date: Fri, 20 Nov 2026 10:24:19 GMT
server: uvicorn


PS C:\Users\Shiv Bhardwaj\FLYRANK ASSIGNMENTS\flyrank-w2-crud-api> curl.exe -i -s -X GET http://127.0.0.1:8000/tasks/99
HTTP/1.1 404 Not Found
date: Fri, 20 Nov 2026 10:07:48 GMT
server: uvicorn
content-length: 29
content-type: application/json

{"error":"Task 99 not found"}
```

---

## 11. Swagger UI Interactive Documentation

FastAPI generates automatic, interactive API documentation adhering to OpenAPI 3.1 standards.

Visit `http://localhost:8000/docs` while the server is running to test all endpoints directly in the browser:

![Swagger UI Documentation](docs/swagger-ui.png)

---

## 12. Git Commit Progression

This project followed a disciplined, stage-by-stage engineering lifecycle with genuine, verified commits:

| Commit Hash | Commit Message | Scope / Milestone |
|---|---|---|
| `2937a4c` | `Stage 0: hello server` | Basic FastAPI app setup and root hello world endpoint |
| `5be1f98` | `Stage 1: root and health endpoints` | Root API directory and `/health` monitoring endpoint |
| `ea9c497` | `Stage 2: read endpoints with 404` | In-memory task list, `GET /tasks`, and `GET /tasks/{id}` with 404 |
| `4cd8dbd` | `Stage 3: create with validation` | `POST /tasks`, auto ID generation, and HTTP 400 validation |
| `45202ed` | `Stage 4: full CRUD` | `PUT /tasks/{id}` update and `DELETE /tasks/{id}` with 204 |
| `982062c` | `Stage 5: Swagger UI` | OpenAPI schemas, response models, and UI screenshot |
| `c9619a7` | `Stage 6: publish and docs` | Dependencies specification, `.gitignore`, and README documentation |

---

## 13. License & Attribution

Developed by **Shiv Bhardwaj** as part of the **FlyRank Backend Internship Program (Week 2, Assignment A1)**.
All code is written for educational and evaluation purposes.
