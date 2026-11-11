# -*- coding: utf-8 -*-
"""列出全部未改块的编号与概率（紧凑）。"""
import io, re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"

with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()
ntex = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", tex)

with io.open(BLK, encoding="utf-8") as f:
    s = f.read()

rows = []
for c in re.split(r"\n#", "\n" + s):
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    k = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", m.group(5))[:24]
    if len(k) < 8:
        continue
    if ntex.find(k) < 0:
        continue
    rows.append((m.group(1), m.group(2), float(m.group(3))))

rows.sort(key=lambda x: -x[2])
print("未改块 %d 个：" % len(rows))
for no, lv, p in rows:
    print("%s/%s/%.1f" % (no, lv[0], p), end="  ")
print()
