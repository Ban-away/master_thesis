# -*- coding: utf-8 -*-
import io

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
PAIRS = [
    ("真实平台十二路振动通道按 1 Hz 记录", "AGT-7B 机组十二路振动通道按 1 Hz 记录"),
    ("但平台对其按 1Hz 记录", "但机组对其按 1Hz 记录"),
]
with io.open(TEX, "r", encoding="utf-8") as f:
    t = f.read()
for old, new in PAIRS:
    print(t.count(old), old[:20])
    t = t.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print("残留 实践单位:", t.count("实践单位"))
