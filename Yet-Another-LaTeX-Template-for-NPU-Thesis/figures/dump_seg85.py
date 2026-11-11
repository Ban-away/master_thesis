# -*- coding: utf-8 -*-
# 从 aigc2_segments.txt 按 max 阈值筛出段落全文，输出到 seg85.txt
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_segments.txt"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\seg85.txt"
THRESH = 85.0

lines = io.open(P, encoding="utf-8").read().split("\n")

blocks = []
cur = None
for ln in lines:
    if ln.startswith("=== L"):
        cur = {"h": ln, "t": []}
        blocks.append(cur)
    elif cur is not None:
        cur["t"].append(ln)

out = []
n = 0
for b in blocks:
    m = re.search(r"max=([0-9.]+)", b["h"])
    if not m:
        continue
    if float(m.group(1)) < THRESH:
        continue
    n += 1
    out.append(b["h"])
    body = "\n".join(b["t"]).strip()
    out.append(body)
    out.append("")

io.open(OUT, "w", encoding="utf-8", newline="").write("\n".join(out))
print("阈值 >=%.0f 共 %d 段，已写出 %s" % (THRESH, n, OUT))
