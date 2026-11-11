# -*- coding: utf-8 -*-
"""统计 tex 中所有 caption 的编号写法，检查图号与标题间的空格是否统一。"""
import io
import re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

with io.open(TEX, "r", encoding="utf-8") as f:
    lines = f.readlines()

pat = re.compile(r"\\caption\{(.*)$")
stat = {"fig_space": 0, "fig_nospace": 0, "tab_space": 0, "tab_nospace": 0, "other": 0}
for i, line in enumerate(lines, 1):
    m = pat.search(line)
    if not m:
        continue
    body = m.group(1)
    if body.startswith("图"):
        kind = "fig"
    elif body.startswith("表"):
        kind = "tab"
    else:
        stat["other"] += 1
        print(f"  L{i} [其他] {body[:40]}")
        continue
    # 图号 2-1 之后是否有空格
    mm = re.match(r"[图表]\s*\\?ref|^[图表]\s*\d", body)
    if re.match(r"^[图表]\s+\d", body) or re.match(r"^[图表]\s+~?\\?ref", body):
        key = f"{kind}_space"
    else:
        key = f"{kind}_nospace"
    stat[key] += 1
    print(f"  L{i} [{key}] {body[:55]}")

print("\n统计:", stat)
