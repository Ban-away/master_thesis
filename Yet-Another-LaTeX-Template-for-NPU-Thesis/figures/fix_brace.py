# -*- coding: utf-8 -*-
"""修复上一步把 title 外层括号提前闭合的 6 条条目：加一层花括号保护首词缩写。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
s = io.open(P, encoding="utf-8").read()

FIX = [
    ("{DeepAnT}: A Deep Learning Approach", "{{DeepAnT}: A Deep Learning Approach"),
    ("{TSMixer}: Lightweight {MLP}-Mixer Model", "{{TSMixer}: Lightweight {MLP}-Mixer Model"),
    ("{SimMTM}: A Simple Pre-Training", "{{SimMTM}: A Simple Pre-Training"),
    ("{IMAD-DS}: A Dataset", "{{IMAD-DS}: A Dataset"),
    ("{CoCAI}: Copula-based", "{{CoCAI}: Copula-based"),
    ("{MFGAN}: Multimodal Fusion", "{{MFGAN}: Multimodal Fusion"),
]

bad = 0
for a, b in FIX:
    n = s.count(a)
    print(f"hits={n} :: {a[:38]}")
    if n != 1:
        bad += 1
        continue
    s = s.replace(a, b)

if bad == 0:
    io.open(P, "w", encoding="utf-8").write(s)
    print("fixed & written")
else:
    print("未写盘")
