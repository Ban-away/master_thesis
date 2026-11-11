# -*- coding: utf-8 -*-
"""导出高/中疑似块：概率、tex 行号、完整原文。按概率降序，分批供改写。"""
import io, re, html as H, bisect

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
HTMLP = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告\AIGC检测报告.html"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"

with io.open(HTMLP, encoding="utf-8", errors="ignore") as f:
    s = f.read()

# 每块：em 内容 + 紧随的 popover 里的百分比
pat = re.compile(
    r"<em\s+class='(?P<lv>high|medium)'\s+id='(?P<id>\d+)'>(?P<txt>.*?)</em>(?P<post>.{0,900}?)</div>",
    re.S,
)
blocks = []
seen = set()
for m in pat.finditer(s):
    t = re.sub(r"<[^>]+>", "", m.group("txt"))
    t = H.unescape(t).strip()
    t = re.sub(r"\s+", " ", t)
    if len(t) < 20:
        continue
    probs = re.findall(r"(\d+(?:\.\d+)?)%", m.group("post"))
    p = float(probs[0]) if probs else 0.0
    key = t[:40]
    if key in seen:
        continue
    seen.add(key)
    blocks.append({"lv": m.group("lv"), "prob": p, "txt": t})

blocks.sort(key=lambda b: -b["prob"])
print("去重后块数:", len(blocks), "  高:", sum(1 for b in blocks if b["lv"] == "high"),
      " 中:", sum(1 for b in blocks if b["lv"] == "medium"))

# tex 定位
with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()
tlines = tex.split("\n")


def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)


ntex = norm(tex)
offsets, pos = [], 0
for ln in tlines:
    offsets.append(pos)
    pos += len(norm(ln))

for b in blocks:
    k = norm(b["txt"])[:24]
    p = ntex.find(k) if len(k) >= 8 else -1
    if p >= 0:
        b["line"] = bisect.bisect_right(offsets, p)
    else:
        b["line"] = 0

with io.open(OUT, "w", encoding="utf-8") as f:
    for i, b in enumerate(blocks, 1):
        f.write("#%03d  [%s %s%%]  tex行=%s\n%s\n\n" % (
            i, b["lv"], b["prob"], b["line"], b["txt"]))
print("写出:", OUT)
