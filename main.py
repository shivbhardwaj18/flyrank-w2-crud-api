from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Task Management CRUD API")

# In-memory storage with initial sample tasks
tasks = [
    {"id": 1, "title": "Learn Python", "done": False},
    {"id": 2, "title": "Learn FastAPI", "done": False},
    {"id": 3, "title": "Build CRUD API", "done": True},
]

# ID counter to ensure IDs never collide even after deletions
id_counter = 3


class TaskCreate(BaseModel):
    title: str = Field(..., description="Task title", example="Buy milk")

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        if not isinstance(v, str):
            raise ValueError("Title must be a string")
        if not v.strip():
            raise ValueError("Title is required")
        return v.strip()


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()
    if errors:
        first = errors[0]
        err_type = first.get("type", "")
        msg = first.get("msg", "")
        if "Value error, " in msg:
            error_message = msg.replace("Value error, ", "")
        elif err_type == "missing":
            loc = first.get("loc", [])
            field_name = loc[-1] if loc else "title"
            error_message = f"{str(field_name).capitalize()} is required"
        elif "string" in err_type:
            error_message = "Title must be a string"
        else:
            error_message = "Title is required"
    else:
        error_message = "Invalid request body"
    return JSONResponse(status_code=400, content={"error": error_message})


@app.get("/")
def read_root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


@app.get("/health")
def read_health():
    return {
        "status": "ok"
    }


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{id}")
def get_task(id: int):
    task = next((t for t in tasks if t["id"] == id), None)
    if task is None:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {id} not found"}
        )
    return task


@app.post("/tasks", status_code=201)
def create_task(payload: TaskCreate):
    global id_counter
    id_counter += 1
    new_task = {
        "id": id_counter,
        "title": payload.title,
        "done": False
    }
    tasks.append(new_task)
    return JSONResponse(status_code=201, content=new_task)
