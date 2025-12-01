from fastapi import FastAPI
from app.models.todo import TodoItem

app = FastAPI()

todos = {"1": "Buy milk", "2": "Read book"}


@app.get("/todos")
def get_todos():
    return [{"id": k, "task": v} for k, v in todos.items()]

@app.get("/todos/{todo_id}")
def get_todo_by_id(todo_id: str):
    task= todos.get(todo_id)
    if not task:
        return {"error":"This id is not present"}
    return {"id": todo_id, "task": task}

@app.post("/todos/{todo_id}")
def create_todo(entry:TodoItem):
    new_id = str(len(todos)+1)
    todos[new_id] = entry.task
    return {"id": new_id, "task": entry.task}
    
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    if todo_id not in todos:
        return {"error":"This id is not present"}
    deleted_task = todos.pop(todo_id)
    return {"message":"task deleted","deleted_task":{"id":todo_id,"task":deleted_task}}