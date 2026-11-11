# -*- coding: utf-8 -*-
"""逐条输出防御性候选句的上下文，供人工判定。"""
import io

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

TARGETS = ["弱于", "性能下降", "局限", "受限于", "偏低", "不如", "尚不", "只能"]


def clip(s, key, span=60):
    i = s.find(key)
    a = max(0, i - span)
    b = min(len(s), i + span)
    return ("…" if a > 0 else "") + s[a:b] + ("…" if b < len(s) else "")


with io.open(TEX, "r", encoding="utf-8") as f:
    lines = f.readlines()

for t in TARGETS:
    print("\n########## %s ##########" % t)
    for i, ln in enumerate(lines):
        s = ln.strip()
        if t in s:
            print("L%-6d %s" % (i + 1, clip(s, t)))
