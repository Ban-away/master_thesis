# -*- coding: utf-8 -*-
"""扫实验数据里出现过的预训练模型名，确认表 5-9 是否漏报基线。"""
import os, io, json, re

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\03_实验数据"
PAT = re.compile(r"(TimesFM|Chronos|Moirai|MOMENT|Bolt|Lag-Llama|TFT|PatchTST|iTransformer|GPT4TS)", re.I)

for fn in sorted(os.listdir(D)):
    if not fn.lower().endswith((".json", ".txt", ".md")):
        continue
    p = os.path.join(D, fn)
    try:
        with io.open(p, encoding="utf-8", errors="ignore") as f:
            s = f.read()
    except Exception:
        continue
    hits = sorted(set(m.group(0) for m in PAT.finditer(s)))
    if hits:
        print(fn, "->", hits)
