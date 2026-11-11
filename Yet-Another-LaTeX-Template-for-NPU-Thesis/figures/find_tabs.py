# -*- coding: utf-8 -*-
"""定位各表格标题所在页，供逐页目检折行。"""
import pdfplumber
import re

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
PATS = [r"表\s*2-1", r"表\s*2-3", r"表\s*2-4", r"表\s*2-8", r"表\s*2-9",
        r"表\s*3-1", r"表\s*3-2", r"表\s*3-3", r"表\s*3-4"]

with pdfplumber.open(PDF) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        txt = page.extract_text() or ""
        hits = [p for p in PATS if re.search(p, txt)]
        if hits:
            print("p%d  %s" % (i, " ".join(hits)))
