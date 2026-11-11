# -*- coding: utf-8 -*-
# 输出 seg85.txt 中「待改」段的完整原文到 pending85.txt
import io, os

FIG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures"
SEG = os.path.join(FIG, "seg85.txt")
STA = os.path.join(FIG, "seg85_status.txt")
OUT = os.path.join(FIG, "pending85.txt")

pending_headers = set()
for ln in io.open(STA, encoding="utf-8").read().split("\n"):
    if "[待改]" in ln:
        pending_headers.add(ln.split("  [")[0].strip())

lines = io.open(SEG, encoding="utf-8").read().split("\n")
blocks = []
cur = None
for ln in lines:
    if ln.startswith("=== L"):
        cur = {"h": ln.strip(), "t": []}
        blocks.append(cur)
    elif cur is not None:
        cur["t"].append(ln)

out = []
n = 0
for b in blocks:
    if b["h"] not in pending_headers:
        continue
    n += 1
    out.append(b["h"])
    out.append("\n".join(b["t"]).strip())
    out.append("")

io.open(OUT, "w", encoding="utf-8", newline="").write("\n".join(out))
print("待改 %d 段，已写出 %s" % (n, OUT))
