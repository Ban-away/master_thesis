# -*- coding: utf-8 -*-
"""把第二份报告的 128 块回查 tex，判定已改/未改，并统计字数与概率关系。"""
import io, re, bisect, collections

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_blocks.txt"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_locate.txt"

def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)

with io.open(TEX, encoding="utf-8") as f:
    raw = f.read()
tex_n = norm(raw)

# 行号索引
line_starts = [0]
for i, ch in enumerate(raw):
    if ch == "\n":
        line_starts.append(i + 1)
# 归一化文本 -> 原始偏移 的近似映射（逐字符累积）
pos_map = []
for i, ch in enumerate(raw):
    if re.match(r"[\u4e00-\u9fa5A-Za-z0-9]", ch):
        pos_map.append(i)
def line_of(nidx):
    if nidx >= len(pos_map):
        return 0
    off = pos_map[nidx]
    return bisect.bisect_right(line_starts, off)

with io.open(BLK, encoding="utf-8") as f:
    txt = f.read()

pat = re.compile(r"### (\d+) \[([HM]) ([0-9.]+)%\]\n(.*?)(?=\n### |\Z)", re.S)
items = pat.findall(txt)

rows = []
for no, lv, pct, body in items:
    t = body.strip()
    if not t:
        continue
    n = norm(t)
    if len(n) < 20:
        continue
    # 整段检索；找不到则退化为前 30 字
    hit = n in tex_n
    found = hit or (n[:30] in tex_n)
    rows.append((int(no), lv, float(pct), len(t), found,
                 line_of(tex_n.find(n)) if hit else 0))

cnt = collections.Counter("已改" if not r[4] else "未改" for r in rows)
print("块数 %d：已改 %d / 未改 %d" % (len(rows), cnt["已改"], cnt["未改"]))

print("\n按概率分档（已改 / 未改）：")
for lo, hi in [(95, 101), (90, 95), (85, 90), (80, 85), (70, 80), (0, 70)]:
    sub = [r for r in rows if lo <= r[2] < hi]
    if sub:
        a = sum(1 for r in sub if not r[4])
        print("  >=%d%%: 共 %d 块，已改 %d / 未改 %d，合计 %d 字" % (
            lo, len(sub), a, len(sub) - a, sum(r[3] for r in sub)))

print("\n块长度统计：平均 %.0f 字，中位 %d 字，最长 %d 字" % (
    sum(r[3] for r in rows) / len(rows),
    sorted(r[3] for r in rows)[len(rows)//2],
    max(r[3] for r in rows)))

with io.open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("# 第二份报告 128 块定位（已改=tex中找不到原文）\n\n")
    for no, lv, pct, ln, found, ln_no in rows:
        f.write("%03d %s %.1f%% 字=%d %s 行=%d\n" % (
            no, lv, pct, ln, "未改" if found else "已改", ln_no))

print("\n已写出:", OUT)
