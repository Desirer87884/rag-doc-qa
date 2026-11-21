from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional


app = FastAPI(title="代办清单", version="0.0.1")

TODOS: list[dict] = []


class todoIN(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


@app.post("/todos", status_code=201)
def add_todo(todo: todoIN):
    for t in TODOS:
        if todo.title in t["title"]:
            raise HTTPException(
                status_code=409, detail=f"{todo.title}已经在存在代办清单"
            )
    item = {"id": len(TODOS) + 1, **todo.model_dump()}
    TODOS.append(item)
    return item


@app.get("/todos")
def list_todos(done: Optional[bool] = None):
    if done is None:
        return TODOS
    return [t for t in TODOS if t["done"] is done]


@app.patch("/todos")
def patch_todo(id: int, done: bool):
    for t in TODOS:
        if id is t["id"]:
            t["done"] = done
            return t
    raise HTTPException(status_code=404, detail=f"没有待办清单{id}")
