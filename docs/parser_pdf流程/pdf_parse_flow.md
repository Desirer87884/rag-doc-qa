# `parse_pdf(data)` 完整执行流程

> 一句话概括：**打开 → 两层加密防御 → 逐页提取（三层兜底）→ 换行拼接 → 去首尾空白 → 返回结构化结果。**

---

## 一、原始树形图

```text
parse_pdf(data)
  │
  ├─ PdfReader(BytesIO) ── PdfReadError ─→ ValueError("无法解析")
  │
  ├─ if is_encrypted:
  │     decrypt("") == 0 ─→ ValueError("需要密码")        ← 第一层：已知解不开
  │
  ├─ try len(reader.pages)
  │     FileNotDecryptedError ─→ ValueError("需要密码")   ← 第二层：以为解开其实没解开
  │
  └─ for page in pages:
        extract_text()
          ├─ 返回 str      → append(str)
          ├─ 返回 None     → or "" → append("")          ← 无异常兜底
          └─ 抛 Exception  → except → append("")          ← 有异常兜底
        "\n".join(parts)  → 页间加换行
        .strip()          → 去首尾空白
        → preview / chars / has_text
```

---

## 二、Mermaid 渲染版

```mermaid
flowchart TD
    A["parse_pdf(data)"] --> B["PdfReader(BytesIO(data))"]
    B --> B1{"PdfReadError?"}
    B1 -- 是 --> B2["raise ValueError<br/>无法解析"]
    B1 -- 否 --> C{"is_encrypted?"}

    %% 第一层防御
    C -- 是 --> C1["第一层防御<br/>decrypt 空密码"]
    C1 --> C2{"返回值 == 0?"}
    C2 -- 是 --> C3["raise ValueError<br/>需要密码"]
    C2 -- 否 返回 1/2 --> D
    C -- 否 --> D

    %% 第二层防御
    D["第二层防御<br/>try: len(reader.pages)"] --> D1{"FileNotDecryptedError?"}
    D1 -- 是 --> D2["raise ValueError<br/>需要密码"]
    D1 -- 否 --> E["for page in pages"]

    %% 逐页提取
    E --> F["page.extract_text()"]
    F --> F1{"返回值"}
    F1 -- "str" --> F2["append(str)"]
    F1 -- "None" --> F3["or 空串<br/>append 空串<br/>（无异常兜底）"]
    F1 -- "抛 Exception" --> F4["except<br/>append 空串<br/>（有异常兜底）"]

    %% 汇合
    F2 --> G
    F3 --> G
    F4 --> G
    G["换行拼接 parts"] --> H["strip 去首尾空白"]
    H --> I["返回 preview / chars / has_text"]
```

---

## 三、四个关键点速查

| 位置 | 代码 | 作用 | 容易误解的点 |
|---|---|---|---|
| 打开 | `PdfReader(BytesIO)` | 解析 PDF 结构 | 只抛 `PdfReadError` 时才转为 `ValueError` |
| **第一层** | `decrypt("")` | **执行解密动作** + 主判断 | 不只是「检查密码」，对「所有者密码 PDF」是必须的 |
| **第二层** | `try: len(reader.pages)` | 兜住 `decrypt` 返回成功、但访问 `pages` 仍失败的边缘情况 | 和第一层**不重复**，是「主逻辑 + 保险」的关系 |
| 逐页 | `extract_text() or ""` | 兜住返回 `None`（无异常） | `except` 兜的是**抛异常**，`or ""` 兜的是**正常返回 `None`**，互补 |

---

## 四、`extract_text()` 三条路径对照

| 情况 | 返回值 | 走哪条路径 | 兜底机制 |
|---|---|---|---|
| 页面有文字 | `"文本"` | `append("文本")` | — |
| 页面无文字层（扫描/空白） | `None`（**不抛异常**） | `or ""` → `append("")` | `or ""` |
| 内容流损坏 / 解析出错 | 抛 `Exception` | `except` → `append("")` | `except` |

> 若删掉 `or ""`，`parts` 会混入 `None`，`"\n".join(parts)` 会抛 `TypeError`，一页扫描页就能让整份文件崩掉。

---

## 五、`"\n".join(parts).strip()` 拆解

```text
parts = ["第一页内容", "第二页内容", "第三页内容"]

"\n".join(parts)          → "第一页内容\n第二页内容\n第三页内容"
.strip()                  → 去掉整段首尾的空白字符（空格、\n、\t、\r）

用途：
  · join 用换行隔开各页，避免页尾和下一页开头粘成词
  · strip 让 preview 不以一堆换行开头，chars 不把首尾空白算进去
  · 注意：只去首尾，不动中间
```

---

## 六、最终返回结构

```text
{
  "kind":    "pdf",
  "pages":   总页数（int）,
  "chars":   去空白后的总字符数,
  "has_text": 是否成功提取到文字（bool）,
  "preview": 前 200 个字符（用于快速预览 / 判断是否扫描版）
}
```

> `has_text = False` 且 `preview` 为空 → 高度怀疑是扫描版 PDF，应转 OCR。