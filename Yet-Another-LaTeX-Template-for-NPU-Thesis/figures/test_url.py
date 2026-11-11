# -*- coding: utf-8 -*-
"""测试 bst 是否输出 @misc 的 url 字段：给 3 条加 url 后单独跑 bibtex 观察。"""
import io, re, subprocess, os

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
s = io.open(P, encoding="utf-8").read()

TARGET = {
    "kottapalli2025foundation": "2504.04011",
    "angelopoulos2023conformal": "2307.16895",
    "lee2023soft": "2312.16424",
}

for key, aid in TARGET.items():
    pat = r"(@misc\{" + key + r",.*?)(\n\})"
    m = re.search(pat, s, re.S)
    if not m:
        print("MISS", key)
        continue
    if "url" in s[m.start():m.end()]:
        print("HAS URL", key)
        continue
    block = m.group(1)
    if not block.rstrip().endswith(","):
        block = block.rstrip() + ","
    s = s[:m.start(1)] + block + "\n  url        = {https://arxiv.org/abs/" + aid + "}" + s[m.end(1):]
    print("add url", key)

io.open(P, "w", encoding="utf-8").write(s)
