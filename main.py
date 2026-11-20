from typing import Optional
from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, StrictBool, field_validator, model_validator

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


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(
        default=None,
        description="Updated task title",
        example="Learn FastAPI advanced"
    )
    done: Optional[StrictBool] = Field(
        default=None,
        description="Updated task status",
        example=True
    )

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            if not isinstance(v, str):
                raise ValueError("Title must be a string")
            if not v.strip():
                raise ValueError("Title cannot be empty")
            return v.strip()
        return v

    @model_validator(mode="before")
    @classmethod
    def check_non_empty(cls, data):
        if not isinstance(data, dict):
            raise ValueError("Invalid request body")
        if not data:
            raise ValueError("Request body cannot be empty")
        if "title" not in data and "done" not in data:
            raise ValueError("At least one field ('title' or 'done') must be provided")
        if "title" in data and data["title"] is None:
            raise ValueError("Title must be a string")
        if "done" in data and data["done"] is None:
            raise ValueError("Done must be a boolean")
        return data


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()
    if errors:
        first = errors[0]
        err_type = first.get("type", "")
        msg = first.get("msg", "")
        if "Value error, " in msg:
            error_message = msg.replace("Value error, ", "")
        elif "bool" in err_type:
            error_message = "Done must be a boolean"
        elif "string" in err_type:
            error_message = "Title must be a string"
        elif err_type == "missing":
            loc = first.get("loc", [])
            field_name = loc[-1] if loc else "title"
            error_message = f"{str(field_name).capitalize()} is required"
        elif "json_invalid" in err_type:
            error_message = "Invalid JSON body"
        else:
            error_message = "Invalid request body"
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


@app.put("/tasks/{id}")
def update_task(id: int, payload: TaskUpdate):
    task = next((t for t in tasks if t["id"] == id), None)
    if task is None:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {id} not found"}
        )
    if payload.title is not None:
        task["title"] = payload.title
    if payload.done is not None:
        task["done"] = payload.done
    return task


@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    task = next((t for t in tasks if t["id"] == id), None)
    if task is None:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {id} not found"}
        )
    tasks.remove(task)
    return Response(status_code=204)
