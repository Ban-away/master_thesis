# -*- coding: utf-8 -*-
"""按块号导出 tex 原文行：块文本在 tex 里定位到的整行。"""
import io, re, bisect, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"

with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()
lines = tex.split("\n")

def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)

ntex = norm(tex)
offsets, pos = [], 0
for ln in lines:
    offsets.append(pos)
    pos += len(norm(ln))

with io.open(BLK, encoding="utf-8") as f:
    s = f.read()
chunks = re.split(r"\n#", "\n" + s)
by_no = {}
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if m:
        by_no[m.group(1)] = {"prob": float(m.group(3)), "txt": m.group(5).strip()}

want = sys.argv[1:]
seen = set()
for no in want:
    it = by_no.get(no.zfill(3))
    if not it:
        print("=== #%s 未找到 ===" % no)
        continue
    k = norm(it["txt"])[:24]
    p = ntex.find(k)
    if p < 0:
        print("=== #%s 已在 tex 中找不到（可能已改）===" % no)
        continue
    li = bisect.bisect_right(offsets, p)
    if li in seen:
        continue
    seen.add(li)
    print("=== #%s [%.1f%%] L%d ===" % (no, it["prob"], li))
    print(lines[li - 1])
    print()
