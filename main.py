from typing import Optional
from fastapi import Query
from fastapi import FastAPI, Path
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

app = FastAPI(
    title="我的第一个 API",
    description="卡7练手：四个最小接口",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/hello")
def hello():
    return "你好，FastAPI"


@app.get("/hello_text", response_class=PlainTextResponse)
def hello_text():
    return "你好，FastAPI"


@app.get("/info")
def info():
    return {"name": "张坚炜", "project": "rag-doc-qa", "stage": "卡7FastAPI起步"}


@app.get("/version")
def version():
    return {"version": app.version}


@app.get("/item/{item_id}")
def read_item(
    item_id: int = Path(ge=1, le=1000, description="商品ID：从1开始"),
    q: Optional[str] = Query(default=None, max_length=20),
):
    return {"item_id": item_id, "name": f"item-{item_id}", "q": q}


@app.get("/serach")
def serach(
    q: str,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=50),
    
):
    return {"q": q, "skip": skip, "limit": limit}


class Bookin(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    author: str = "佚名"
    year: int = Field(default=None, ge=1000, le=2026)
    # 多传就 422 extra_forbidden
    ##model_config = {"extra": "forbid"}


@app.post("/books")
def create_book(book: Bookin):
    return {"received": book.model_dump(), "msg": "创建成功"}
