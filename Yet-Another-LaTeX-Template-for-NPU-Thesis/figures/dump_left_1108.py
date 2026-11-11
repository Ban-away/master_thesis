# -*- coding: utf-8 -*-
# 导出「整段比对后仍未改」的块：块号/等级/概率/tex行号/完整原文，供逐块改写。
import io, re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"

with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()


def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)


ntex = norm(tex)

with io.open(BLK, encoding="utf-8") as f:
    s = f.read()
chunks = re.split(r"\n#", "\n" + s)

left = []
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    it = {"no": m.group(1), "lv": m.group(2), "prob": float(m.group(3)),
          "line0": int(m.group(4)), "txt": m.group(5).strip()}
    if len(norm(it["txt"])) < 20:
        continue
    if norm(it["txt"]) in ntex:
        left.append(it)

left.sort(key=lambda x: -x["prob"])
print("未改块数:", len(left))
for it in left:
    print("=" * 78)
    print("#%s  [%s %.1f%%]  报告行号=%s  字数=%d" % (
        it["no"], it["lv"], it["prob"], it["line0"], len(it["txt"])))
    print(it["txt"])
