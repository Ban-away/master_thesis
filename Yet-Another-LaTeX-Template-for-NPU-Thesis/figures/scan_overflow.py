# -*- coding: utf-8 -*-
"""扫描 PDF 全部页面文字右边界，找出越出版心（533pt）的页。"""
import pdfplumber, io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\overflow_scan.txt", "w", encoding="utf-8")

with pdfplumber.open(P) as pdf:
    out.write(f"总页数={len(pdf.pages)}\n")
    for i, pg in enumerate(pdf.pages, 1):
        words = pg.extract_words()
        if not words:
            continue
        mx = max(w["x1"] for w in words)
        if mx > 533.5:
            worst = max(words, key=lambda w: w["x1"])
            out.write(f"p{i:3d} max_x1={mx:7.2f} 越界{mx-533:6.2f}pt  «{worst['text'][:30]}»\n")
out.close()
print("done")
