import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

app = FastAPI(title="待办清单", version="0.0.1")
##判据是文件在不在，不是"列表是不是空"——空列表也可能是「文件存在但里面就是 []」。
##错误写法：
"""
TODOS: list[dict] = []
if TODOS == []:部分案例会跑成功，但其语义不是对的，那么可能会存在漏洞
    with open("data/todos.json", "w", encoding="utf-8") as f:
        json.dump(TODOS, f, ensure_ascii=False)
else:
    with open("data/todos.json", "r", encoding="utf-8") as f:
        TODOS = json.load(f)
"""
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "todos.json"
DATA.parent.mkdir(parents=True, exist_ok=True)

"""
if DATA.exists():
    TODOS: list[dict] = json.loads(DATA.read_text(encoding="utf-8"))
else:
    TODOS = []
"""


##可包装成函数：
def load_todos() -> None:
    if not DATA.exists():
        return []
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        print(f"todos.json 读不出来，从空清单开始：{e}")
        return []


TODOS = load_todos()


class todoIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


# 将更新后的文件保存这样的操作包装成一个函数，不仅是为了减少代码量，增加可读性，还能再出现保持操作有bug或者还能优化该操作的代码减少复杂度时仅修改函数内就能减少维护成本。
# 所以对一些重复或者存在潜在且必然出现重复的操作，可以通过上面的角度思考包装成函数是否能降本增效
def save_todos() -> None:
    # 1. 先写到一个临时文件
    temp_file = DATA.with_suffix(".tmp")
    temp_file.write_text(
        json.dumps(TODOS, indent=4, ensure_ascii=False), encoding="utf-8"
    )

    # 2. 如果没报错，瞬间把临时文件重命名为目标文件（这个替换操作是操作系统层面的原子操作，极快）
    temp_file.replace(DATA)


@app.get("/todos")
def get_todos(done: Optional[bool] = None):
    if done == None:
        return TODOS
    return [x for x in TODOS if x["done"] == done]


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for t in TODOS:
        if t["id"] == todo_id:
            return t
    raise HTTPException(status_code=404, detail=f"没有找到待办清单{todo_id}")


@app.post("/todos", status_code=201)
def add_todo(todo: todoIn):
    if any(todo.title == t["title"] for t in TODOS):
        raise HTTPException(status_code=409, detail=f"该清单{todo.title}已存在清单")
    item = {"id": max((t["id"] for t in TODOS), default=0) + 1, **todo.model_dump()}
    TODOS.append(item)
    save_todos()
    return item


class OnePatch(BaseModel):
    done: bool
    model_config = ConfigDict(extra="forbid")


@app.patch("/todos/{todo_id}")
def patch_todo(todo_id: int, todo_patch: OnePatch):
    for t in TODOS:
        if t["id"] == todo_id:
            t["done"] = todo_patch.done
            save_todos()
            return t
    raise HTTPException(status_code=404, detail=f"没有找到待办清单{todo_id}")


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    for t in TODOS:
        if t["id"] == todo_id:
            TODOS.remove(t)
            save_todos()
            return None
    raise HTTPException(status_code=404, detail=f"没有找到待办清单{todo_id}，无法删除")
