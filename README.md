# 求职文档问答助手（doc-qa）

上传 PDF / TXT / Markdown，提问后返回答案并标注原文出处（文件名 + 页码 + 片段）；
文档里没有的内容直接回答「文档中未提及」，不让模型编。

## 功能（已完成打 ✅）

- ✅ 文件上传：pdf / txt / md，5 MB 上限，格式不对返 415，超大返 413
- ✅ 文档解析：pdf 取页数与文本字数，txt/md 直接读；加密与损坏文件返回明确原因
- ❌ 已知限制：扫描件（图片型 PDF）没有文本层，暂不支持，需要 OCR
- ⬜ 切片与向量化入库
- ⬜ 检索问答（答案带出处）
- ⬜ 拒答（相似度过低时不调用模型）
- ⬜ 多文档隔离问答
- ⬜ 公网部署

## 技术栈与选型理由

| 层 | 选型 | 为什么不选另一个 |
| --- | --- | --- |
| 后端 | FastAPI | 自带 OpenAPI 文档与 Pydantic 校验，代码量最少 |
| 文档解析 | pypdf | 纯 Python、无外部依赖；pdfplumber 更准但慢 |
| 切片 | 自写 chunker（500 / overlap 50） | 重叠是为了避免句子被从中间切断 |
| 向量模型 | bge-small-zh-v1.5 | 512 维、CPU 可跑、离线免费；OpenAI embedding 要钱要联网 |
| 向量库 | ChromaDB | 自带持久化与元数据过滤，不用起服务；FAISS 要自己管索引 |
| 生成 | DeepSeek deepseek-chat | 约 1 元 / 百万 token，中文强，OpenAI 兼容 |
| 前端 | Streamlit | 30 行出界面，把时间留给后端 |
| 部署 | Render / Railway | 免费额度 + 一条命令 |

## 本地运行

```bash
pip install fastapi uvicorn python-multipart
pip install pypdf
python -m uvicorn main:app --port 8000
# 打开 http://127.0.0.1:8000/docs
