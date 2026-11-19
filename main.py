from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI(
    title="我的第一个 API ",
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
def hellp_text():
    return "你好，FastAPI"


@app.get("/info")
def info():
    return {"name": "张坚炜", "project": "rag-doc-qa", "stage": "卡7FastAPI起步"}


@app.get("/version")
def version():
    return app.version
