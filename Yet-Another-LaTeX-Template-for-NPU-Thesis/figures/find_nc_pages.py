# -*- coding: utf-8 -*-
"""定位新增插图与表格所在页码，便于目检。"""
import os
import re

import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"

KEYS = [
    "飞行剖面与机组规模",
    "退化轨迹与故障注入",
    "通道与工况变量的相关性",
    "传感信号中工况与退化的量级对比",
    "四台测试机组的分数轨迹与两种阈值口径",
    "机组内自标定后的阈值与告警时点",
    "在全局 $P_{99}$",
]

with pdfplumber.open(PDF) as pdf:
    print("总页数:", len(pdf.pages))
    for i, page in enumerate(pdf.pages, 1):
        txt = page.extract_text() or ""
        for k in KEYS:
            if k in txt:
                print(f"  p{i}: {k}")
