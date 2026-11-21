from typing import Optional
from fastapi import Query
from fastapi import FastAPI, Path, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field
from fastapi import File, UploadFile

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


@app.get("/items/{item_id}")
def read_item(
    item_id: int = Path(ge=1, le=1000, description="商品ID：从1开始"),
    q: Optional[str] = Query(default=None, max_length=20),
):
    return {"item_id": item_id, "name": f"item-{item_id}", "q": q}


@app.get("/search")
def serach(
    q: str,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=50),
):
    return {"q": q, "skip": skip, "limit": limit}


class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    author: str = "佚名"
    year: int = Field(default=2010, ge=1000, le=2026)
    # 多传就 422 extra_forbidden
    ##model_config = {"extra": "forbid"}


@app.post("/books", status_code=201)
def create_book(book: BookIn):
    if book.title in BOOKS:
        raise HTTPException(status_code=409, detail=f"已经存在{book.title}了，无需创建")
    BOOKS[book.title] = (
        book.model_dump()
    )  # model_dump() 方法对模型实例进行序列化，返回模型的字典表示形式
    return BOOKS[book.title]


class StrictBookIn(BookIn):
    model_config = {"extra": "forbid"}


@app.post("/books/strict", status_code=201)
def creat_book_strict(book: StrictBookIn):
    return book.model_dump()


BOOKS = {"三体": {"title": "三体", "author": "刘慈欣", "year": 2008}}


@app.get("/books/{title}")
def get_book(title: str):
    if not title in BOOKS:
        raise HTTPException(status_code=404, detail=f"没有这本书{title}")
    return BOOKS[title]


@app.delete("/books/{titke}", status_code=204)
def delete_book(title: str):
    if title not in BOOKS:
        raise HTTPException(status_code=404, detail=f"{title}不存在，无法删除")
    BOOKS.pop(title)
    return "None"


@app.get("/boom")
def boom():
    raise HTTPException(
        status_code=418, detail="我是茶壶", headers={"X-reason": "teapot"}
    )


Max_BYTES = 100 * 1024


@app.post("/upload")
async def upload_File(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=415, detail="上传的文件类型不支持，请上传类型为.txt文件"
        )
    data = await file.read()
    if len(data) > Max_BYTES:
        raise HTTPException(
            status_code=413, detail=f"上传的文件大小超出范围，最大范围为{Max_BYTES}"
        )
    text = data.decode("utf-8", errors="replace")
    return {
        "filename": file.filename,
        "bytes": len(data),
        "chars": len(text),
        "line": text.count("\n") + 1,
    }
