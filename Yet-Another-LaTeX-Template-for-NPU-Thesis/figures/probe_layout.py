# -*- coding: utf-8 -*-
"""扫描 PDF：定位自指称措辞与各图表所在页，统计图注格式。"""
import re

import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"

SELFREF = ["作者", "笔者", "本文作者"]
PLACES = [
    "图 2-1", "图 2-2", "图 2-3", "图 2-4", "图 2-5", "图 2-6", "图 2-7",
    "图 3-1", "图 3-2", "图 4-1", "图 5-1", "图 5-7",
    "表 2-4", "表 4-1", "表 5-13",
]

hits_self = []
hits_place = {}
pages = []

with pdfplumber.open(PDF) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        txt = page.extract_text() or ""
        pages.append(txt)
        for w in SELFREF:
            if w in txt:
                hits_self.append((i, w))
        for p in PLACES:
            if p in txt:
                hits_place.setdefault(p, []).append(i)

print("自指称命中:", hits_self if hits_self else "无")
print()
for p in PLACES:
    print(f"  {p}: {hits_place.get(p, '未出现')}")

# 图注格式检查：以“图 x-y”开头、两空格分隔标题与说明
print("\n图注抽样：")
for t in pages:
    for line in t.split("\n"):
        if re.match(r"^[图]\s?\d+-\d+", line) or re.match(r"^表\s?\d+-\d+", line):
            print("   ", line[:120])
