# -*- coding: utf-8 -*-
"""按行号导出 tex 原文，供逐条改写。"""
import io, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
with io.open(TEX, encoding="utf-8") as f:
    lines = f.read().split("\n")

targets = [int(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else []
for t in targets:
    if 1 <= t <= len(lines):
        print("=== L%d ===" % t)
        print(lines[t - 1])
        print()
