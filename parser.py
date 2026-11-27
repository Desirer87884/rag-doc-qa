from pypdf import PdfReader
from io import BytesIO
from pypdf.errors import PdfReadError, FileNotDecryptedError

PREVIEW_CHARS = 200


def parse_text(data: bytes) -> dict:
    text = data.decode(errors="replace").strip()
    return {
        "kind": "text",
        "pages": None,
        "chars": len(text),
        "has_text": bool(text),
        "preview": text[:PREVIEW_CHARS],
    }


def parse_pdf(data: bytes) -> dict:
    try:
        reader = PdfReader(BytesIO(data))
    except PdfReadError as e:
        raise ValueError(f"PDF无法解析：{e}") from e
    if reader.is_encrypted:
        if not reader.decrypt(""):
            raise ValueError("PDF 已加密，需要密码才能读取")
    try:
        pages = len(reader.pages)
    except FileNotDecryptedError as e:
        raise ValueError("PDF 已加密，需要密码才能读取") from e

    parts = []

    try:
        for page in reader.pages:
            parts.append(page.extract_text() or "")
    except Exception:
        parts.append("")
    text = "\n".join(parts).strip()

    return {
        "kind": "pdf",
        "pages": pages,
        "chars": len(text),
        "has_text": bool(text),
        "preview": text[:PREVIEW_CHARS],
    }


def praser_file(filename: str, data: bytes) -> dict:
    if filename.lower().endswith(".pdf"):
        return parse_pdf(data)
    if filename.lower().endswith(".text"):
        return parse_text(data)
