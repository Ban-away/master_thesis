# -*- coding: utf-8 -*-
import pdfplumber
P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
with pdfplumber.open(P) as pdf:
    for i, pg in enumerate(pdf.pages, 1):
        t = pg.extract_text() or ""
        if "各测试机组在不同连续告警条件" in t:
            print(f"延迟表在 p{i}")
            print(t.strip()[:1500])
    print("\n--- 图 2-1 / 2-2 引用顺序 ---")
    t = pdf.pages[41].extract_text() or ""
    for line in t.split("\n"):
        if "图 2-" in line or "图2-" in line:
            print("   ", line.strip())
