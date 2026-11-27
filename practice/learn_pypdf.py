# -*- coding: utf-8 -*-
from pypdf import PdfReader
from pathlib import Path

PDF = Path(r"C:\Users\z1488\Desktop\2025年广东省公务员录用考试《行测》题.pdf")
# 读文件、解析 PDF 的交叉引用表（xref）、trailer、catalog，建立页面索引。此时通常不会把每页内容都读进内存（惰性加载）
reader = PdfReader(PDF)
print("第 1 页文本前 80 字：", repr(reader.pages[0].extract_text()[:80]))
print("总页数：", len(reader.pages))
print("是否加密：", reader.is_encrypted)
