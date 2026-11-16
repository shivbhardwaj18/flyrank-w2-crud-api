from fastapi import FastAPI

app = FastAPI(title="Task Management CRUD API")


@app.get("/")
def read_root():
    return {"message": "Hello World"}
