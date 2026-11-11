# -*- coding: utf-8 -*-
"""按正则定位每个图注/表格标题所在页，容忍编号前后空格差异。"""
import re

import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"

TARGETS = [
    ("图2-1", r"图\s*2-1\s*N-CMAPSS"),
    ("图2-2", r"图\s*2-2\s*N-CMAPSS\s*数据集十四"),
    ("图2-3", r"图\s*2-3\s*通道与工况"),
    ("图2-4", r"图\s*2-4\s*传感信号中工况"),
    ("图2-5", r"图\s*2-5\s*燃机典型退化"),
    ("图2-6", r"图\s*2-6\s*DS01"),
    ("图2-7", r"图\s*2-7\s*退化轨迹与故障"),
    ("图3-1", r"图\s*3-1\s*Chronos-FRD\s*检测框架总体"),
    ("图5-7", r"图\s*5-7\s*四台测试机组"),
    ("表2-4", r"表\s*2-4\s*C-MAPSS\s*四个子集"),
    ("表4-1", r"表\s*4-1\s*多工况重构基准"),
    ("表5-13", r"表\s*5-13\s*机组内自标定"),
]

with pdfplumber.open(PDF) as pdf:
    print("总页数:", len(pdf.pages))
    for label, pat in TARGETS:
        found = []
        for i, page in enumerate(pdf.pages, 1):
            txt = page.extract_text() or ""
            if re.search(pat, txt):
                found.append(i)
        print(f"  {label}: {found}")
