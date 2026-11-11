# -*- coding: utf-8 -*-
"""定位新增图与图 5-2 在 PDF 中的页码。"""
import zlib, re, sys

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"

try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

r = PdfReader(PDF)
KEYS = ["阈值百分位与窗口分数聚合方式", "阈值分位从 80 到 99.9", "联合敏感性",
        "判定效果不止取决于阈值分位"]
for i, pg in enumerate(r.pages, 1):
    t = pg.extract_text() or ""
    for k in KEYS:
        if k in t:
            print("p%-4d 命中：%s" % (i, k))
print("总页数:", len(r.pages))
