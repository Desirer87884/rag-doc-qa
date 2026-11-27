# -*- coding: utf-8 -*-
from pathlib import Path
from pypdf import PdfReader, PdfWriter

S = Path("samples")
S.mkdir(exist_ok=True)
real = Path(r"C:\Users\z1488\Desktop\2025年广东省公务员录用考试《行测》题.pdf")
r = PdfReader(str(real))

# 空白页 = 有页面、没文本层（模拟扫描件）
w2 = PdfWriter()
w2.add_blank_page(width=595, height=842)
w2.write(str(S / "scanned_blank.pdf"))

# 加密 PDF
w3 = PdfWriter()
w3.add_page(r.pages[0])
w3.encrypt("123456")
w3.write(str(S / "encrypted.pdf"))

# 坏文件
(S / "broken.pdf").write_bytes(b"hello, I am not a pdf at all")
