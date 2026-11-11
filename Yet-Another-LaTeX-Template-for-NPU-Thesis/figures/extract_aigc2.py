# -*- coding: utf-8 -*-
"""解析第二份 AIGC 报告（-2 目录），提取高/中块并统计。"""
import io, re, collections

HTML = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告-2\AIGC检测报告.html"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_blocks.txt"

with io.open(HTML, encoding="utf-8", errors="ignore") as f:
    s = f.read()

print("HTML 字符数:", len(s))
for kw in ("json", "paragraph"):
    print("  关键字 %-10s 出现 %d 次" % (kw, s.lower().count(kw)))

# class 统计
for lv in ("high", "medium", "low"):
    print("  class='%s' 出现 %d 次" % (lv, s.count("<em class='%s'" % lv)))
print("  popover 出现 %d 次" % s.count("aigc-detection-chance-popover"))

# 提取块 + 百分比
pat = re.compile(r"<em class='(high|medium|low)' id='\d+'>(.*?)</em>(.{0,900}?)</div>", re.S)
blocks = pat.findall(s)
print("原始提取块数:", len(blocks))

rows = []
seen = set()
for lv, text, tail in blocks:
    # 本报告用双引号，且 <i 与 class 之间带换行
    m = re.search(r'<i\s+class="[a-z]+"\s*>\s*([0-9]+(?:\.[0-9]+)?)%', tail)
    if not m:
        m = re.search(r"可能性为[：:]\s*<i[^>]*>\s*([0-9]+(?:\.[0-9]+)?)%", tail)
    if not m:
        m = re.search(r"([0-9]+\.[0-9]+)%", tail)
    pct = float(m.group(1)) if m else 0.0
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"&nbsp;", " ", t)
    t = re.sub(r"&[a-z]+;", "", t)
    t = t.strip()
    key = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)[:60]
    if not key or key in seen:
        continue
    seen.add(key)
    rows.append((lv, pct, t))

cnt = collections.Counter(r[0] for r in rows)
print("去重后: high %d / medium %d / low %d，合计 %d" % (cnt["high"], cnt["medium"], cnt["low"], len(rows)))

hm = sorted([r for r in rows if r[0] in ("high", "medium")], key=lambda x: -x[1])
print("高+中去重 %d 块（high %d / medium %d），合计 %d 字" % (
    len(hm), sum(1 for r in hm if r[0] == "high"), sum(1 for r in hm if r[0] == "medium"),
    sum(len(r[2]) for r in hm)))

bed = collections.Counter()
for _, p, _ in hm:
    if p >= 95: bed[">=95"] += 1
    elif p >= 90: bed[">=90"] += 1
    elif p >= 85: bed[">=85"] += 1
    elif p >= 80: bed[">=80"] += 1
    elif p >= 70: bed[">=70"] += 1
    else: bed["<70"] += 1
print("概率分档:", dict(bed))

with io.open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("# 第二份 AIGC 报告（12.5%）高/中疑似块，按概率降序\n")
    f.write("# 共 %d 块 / %d 字\n\n" % (len(hm), sum(len(r[2]) for r in hm)))
    for i, (lv, p, t) in enumerate(hm, 1):
        f.write("### %03d [%s %.1f%%]\n%s\n\n" % (i, "H" if lv == "high" else "M", p, t))

print("已写出:", OUT)
