# -*- coding: utf-8 -*-
"""补齐 5 条 title 行缺失的闭合花括号，并校验全文条目括号平衡。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
lines = io.open(P, encoding="utf-8").read().split("\n")

TARGETS = ["SimMTM", "TSMixer", "MFGAN", "IMAD-DS", "CoCAI"]
fixed = 0
for i, ln in enumerate(lines):
    if "title" in ln and any(("{{" + t) in ln or ("{{{" + t) in ln for t in TARGETS):
        depth = ln.count("{") - ln.count("}")
        if depth > 0 and ln.rstrip().endswith("},"):
            lines[i] = ln.rstrip()[:-2] + ("}" * depth) + "},"
            print(f"line {i+1} depth={depth} -> fixed")
            fixed += 1

io.open(P, "w", encoding="utf-8").write("\n".join(lines))
print("fixed entries =", fixed)

# 校验：按条目统计括号平衡
txt = "\n".join(lines)
entries = re.split(r"(?m)^@", txt)[1:]
bad = 0
for e in entries:
    head = e.split("\n")[0]
    d = e.count("{") - e.count("}")
    if d != 0:
        bad += 1
        print("UNBALANCED", head[:60], "depth=", d)
print("不平衡条目数 =", bad, "/ 条目总数 =", len(entries))
