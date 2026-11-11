# -*- coding: utf-8 -*-
import pdfplumber
P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
with pdfplumber.open(P) as pdf:
    print("总页数:", len(pdf.pages))
    for i, pg in enumerate(pdf.pages, 1):
        t = pg.extract_text() or ""
        first = t.strip().split("\n")[0] if t.strip() else "(空白)"
        flag = ""
        for kw in ("缩写表", "符号表", "参考文献", "致 谢", "在学期间"):
            if kw in t:
                flag += " [" + kw + "]"
        if flag or i <= 24 or i >= len(pdf.pages) - 5:
            print(f"p{i:>3} {first[:46]}{flag}")
