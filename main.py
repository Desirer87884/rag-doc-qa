from pathlib import Path
from pydantic import BaseModel,Field,ConfigDict
from fastapi import FastAPI,HTTPException
import json

app = FastAPI(title="任务清单",version="0.0.1")
DATA= Path(__file__).resolve().parent / "todos.json"
def load_todos():
    if DATA.exists():
        TODOS:list[dict] = json.loads(DATA.read_text(encoding="utf-8"))
    else:
        TODOS = []
def save_todos():
    json.dumps(DATA.write_text(TODOS,encoding="utf-8"),ensure_ascii=False,indent=2)
TODOS =[]
load_todos()
class todoIn(BaseModel):
    model_config = ConfigDict(extra="ignore")
    title: str=Field(min_length=1,max_length=100)
    done :bool=False

@app.post("/todos",status_code=201)
def add_todo(todo:todoIn):
    for t in TODOS:
        if(todo.title == t["title"]):
            raise HTTPException(status_code=409,detail=f"任务清单{t["title"]}已存在，无法重复添加")
    item = {"id":max((,default=0))+1,**todo.}
    TODOS.append(item)
    save_todos()
    return item
@app.get("/todos")
def get_todos(done:bool):
    if done is None:
        return TODOS
    else:
        return [t for t in TODOS if t["done"]==done]

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for t in TODOS:
        if t["id"] == todo_id:
            return t
    raise HTTPException(status_code=404,detail=f"不存在任务清单{todo_id}")


class patch_done_todo(BaseModel):
    model_config = ConfigDict(extra="forbid")
    done:bool

@app.patch("/todos/{todo_id}")
def todo_patch(todo:patch_done_todo,todo_id:int):
    for t in TODOS:
        if(t["title"]==todo_id):
            t["done"] = todo.done
            save_todos()
            return t
    raise HTTPException(status_code=404,detail=f"不存在任务清单{todo_id}无法更改")
@app.delete("/todos/{todo_id}",status_code=204)
def delete_todo(todo_id:int):
    for t in TODOS:
            if(t["title"]==todo_id):
                TODOS.remove(t)
                save_todos()
                return None
    raise HTTPException(status_code=404,detail=f"不存在任务清单{todo_id}，无法删除")