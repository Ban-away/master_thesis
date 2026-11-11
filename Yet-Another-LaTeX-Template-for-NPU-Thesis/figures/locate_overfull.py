# -*- coding: utf-8 -*-
"""定位 Overfull hbox 的上下文（行号/页号提示）。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.log"
s = io.open(P, encoding="utf-8", errors="replace").read()
lines = s.splitlines()

for i, l in enumerate(lines):
    if "Overfull \\hbox" in l:
        nxt = " | ".join(x.strip() for x in lines[i + 1:i + 4])
        print(f"[{i+1}] {l.strip()[:110]}")
        print(f"      ctx: {nxt[:180]}")
