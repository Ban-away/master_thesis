# -*- coding: utf-8 -*-
import pdfplumber, re
P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
with pdfplumber.open(P) as pdf:
    print("总页数", len(pdf.pages))
    print("\n--- 前言部分（前 18 页）---")
    for i in range(min(18, len(pdf.pages))):
        t = pdf.pages[i].extract_text() or ""
        chars = len(t.strip())
        lines = [l.strip() for l in t.split("\n") if l.strip()]
        head = " / ".join(lines[:2])[:60]
        tail = lines[-1] if lines else ""
        tag = "空白页" if chars < 12 else ""
        print(f"p{i+1:<3} chars={chars:<5} {tag:<4} 首:{head} 末:{tail}")
    print("\n--- 前言后首个正文页 ---")
    for i in range(18, min(26, len(pdf.pages))):
        t = (pdf.pages[i].extract_text() or "").strip()
        lines = [l.strip() for l in t.split("\n") if l.strip()]
        print(f"p{i+1:<3} chars={len(t):<5} 首:{' / '.join(lines[:2])[:70]}")
