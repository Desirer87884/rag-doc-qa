from fastapi import FastAPI, HTTPException, File, UploadFile
from pathlib import Path
import uuid
from parser import praser_file

app = FastAPI(title="文件上传")

##初始化文件上传的配置（路径，大小，类型）
BASE = Path(__file__).resolve().parent
UPLOAD_DIR = BASE / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
ALLOWED = {
    ".txt",
    ".pdf",
    ".md",
}  # 集合的底层是哈希表，用集合而不用列表是因为后面查找时时间复杂度是O(1),列表需要遍历，时间复杂度为O(n)
MAX_BYTES = 5 * 1024 * 1024


# 使用先拼接、再校验最终落点是否在允许目录内，作为纵深防御
def safe_join(base: Path, username: str) -> Path:
    base = base.resolve()
    target = Path(base / username).resolve()
    if not target.is_relative_to(base):
        raise ValueError(f"非法文件路径：{username!r}")
    return target


##上传文件这一业务的接口需要上传接口，检查接口是否上传成功，以及确保服务器没有断开的接口


@app.post("/upload", status_code=201)
async def upload_file(file: UploadFile = File(...)):
    name = file.filename
    ext = Path(name).suffix.lower()
    if ext not in ALLOWED:
        raise HTTPException(
            status_code=415,
            detail=f"上传的文件类型不支持，只收 pdf / txt / md",
        )
    data = await file.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"上传的文件超过最大可上传空间{MAX_BYTES}B，你上传的文件大小为{len(data)}B",
        )
    if not data:
        raise HTTPException(status_code=422, detail="文件是空的")

    doc_id = uuid.uuid4().hex[:8]
    safename = Path(name).name
    try:
        info = praser_file(safename, data)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    saved = safe_join(UPLOAD_DIR, f"{doc_id}_{safename}")
    saved.write_bytes(data)

    return {
        "doc_id": doc_id,
        "filename": safename,
        "ext": ext,
        "bytes": len(data),
        "save": saved.name,
        "pages": info["pages"],
        "chars": info["chars"],
        "has_text": info["has_text"],
        "preview": info["preview"],
    }


@app.get("/docs_list")
def check_docs():
    items = []
    for f in sorted(UPLOAD_DIR.iterdir()):
        if f.is_file():
            items.append({"name": f.name, "bytes": f.stat().st_size})
    return items


@app.get("/health")
def health():
    return {"ok": True}
