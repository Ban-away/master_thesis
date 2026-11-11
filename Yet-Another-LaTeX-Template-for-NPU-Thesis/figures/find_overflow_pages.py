# -*- coding: utf-8 -*-
"""用 pdfplumber 检测真正超出右边界的文字（A4 595pt，正文右边距约 70pt）。"""
import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
LIMIT = 545.0  # 595.28 - 50pt 容忍

with pdfplumber.open(PDF) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        words = page.extract_words()
        over = [w for w in words if w["x1"] > LIMIT]
        if over:
            tops = sorted(over, key=lambda w: -w["x1"])[:3]
            print(f"p{i} maxX1={max(w['x1'] for w in over):.1f} n={len(over)} :: " +
                  " / ".join(f"{w['text'][:18]}@{w['x1']:.0f}" for w in tops))
