# -*- coding: utf-8 -*-
# 定位未改块在 tex 中的起始行，并整段回显上下文，供写 patch 锚点。
import io, re, bisect

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"

with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()
lines = tex.split("\n")


def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)


# 全局归一化串 + 行偏移映射
offsets, pos = [], 0
for ln in lines:
    offsets.append(pos)
    pos += len(norm(ln))
ntex = norm(tex)

with io.open(BLK, encoding="utf-8") as f:
    s = f.read()
chunks = re.split(r"\n#", "\n" + s)

left = []
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    it = {"no": m.group(1), "lv": m.group(2), "prob": float(m.group(3)), "txt": m.group(5).strip()}
    nt = norm(it["txt"])
    if len(nt) < 20 or nt not in ntex:
        continue
    p = ntex.find(nt[:30])
    it["line"] = bisect.bisect_right(offsets, p)
    left.append(it)

left.sort(key=lambda x: -x["prob"])
print("未改 %d 块\n" % len(left))
for it in left:
    ln = it["line"]
    # 回显该行完整内容（块通常落在一个自然段内）
    body = lines[ln - 1] if ln - 1 < len(lines) else ""
    print("### #%s  %s %.1f%%  tex行=%d" % (it["no"], it["lv"], it["prob"], ln))
    print("块文本:", it["txt"][:60], "...")
    print("tex行原文:", body[:400])
    print()
