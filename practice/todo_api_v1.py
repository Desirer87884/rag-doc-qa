from fastapi import FastAPI, HTTPException
from pathlib import Path
import json
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

app = FastAPI(title="任务清单", version="0.0.1")

DATA = Path(__file__).resolve().parent / "todos.json"
DATA.parent.mkdir(parents=True, exist_ok=True)


def load_todos() -> []:
    if DATA.exists():
        TODOS: list[dict] = json.loads(DATA.read_text(encoding="utf-8"))
    else:
        TODOS = []
    return TODOS


TODOS = load_todos()


def save_todos():
    DATA.write_text(json.dumps(TODOS, ensure_ascii=False, indent=2), encoding="utf-8")


class todoIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    done: bool = False
    model_config = ConfigDict(extra="ignore")


@app.post("/todos", status_code=201)
def add_todo(todo: todoIn):
    for t in TODOS:
        if todo.title == t["title"]:
            raise HTTPException(
                status_code=409, detail=f"任务清单{t['title']}已存在，不能添加"
            )
    item = {"id": max(([t["id"] for t in TODOS]), default=0) + 1, **todo.model_dump()}
    TODOS.append(item)
    save_todos()
    return item


@app.get("/todos")
def get_todos(done: Optional[bool] = None):
    if done is None:
        return TODOS
    else:
        return [t for t in TODOS if t["done"] == done]


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for t in TODOS:
        if t["id"] == todo_id:
            return t
    raise HTTPException(
        status_code=404, detail=f"不存在id为{todo_id}的任务清单，无法获取"
    )


class only_patch_done(BaseModel):
    done: bool
    model_config = ConfigDict(extra="forbid")


@app.patch("/todos/{todo_id}")
def patch_done(todo_id: int, patch_todo: only_patch_done):
    for t in TODOS:
        if todo_id == t["id"]:
            t["done"] = patch_todo.done
            save_todos()
            return t
    raise HTTPException(
        status_code=404, detail=f"不存在id为{todo_id}的任务清单，无法修改"
    )


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    for t in TODOS:
        if todo_id == t["id"]:
            TODOS.remove(t)
            save_todos()
            return None
    raise HTTPException(
        status_code=404, detail=f"不存在id为{todo_id}的任务清单，无法删除"
    )
