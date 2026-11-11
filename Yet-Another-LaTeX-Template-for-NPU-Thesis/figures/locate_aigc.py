# -*- coding: utf-8 -*-
"""把 AIGC 高度疑似句定位回 tex 源文件，统计各节分布。"""
import io, re, collections

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
LST = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_high_list.txt"

with io.open(TEX, encoding="utf-8") as f:
    tex = f.read()
lines = tex.split("\n")

# 归一化：去空白、去标点差异
def norm(t):
    t = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)
    return t

ntex = norm(tex)
# 建行首偏移索引
offsets = []
pos = 0
for ln in lines:
    offsets.append(pos)
    pos += len(norm(ln))

with io.open(LST, encoding="utf-8") as f:
    raw = f.read()

items = []
for m in re.finditer(r"^\s*(\d+)\. \[([\d.]+)%\] (.+)$", raw, re.M):
    items.append({"no": int(m.group(1)), "prob": float(m.group(2)), "txt": m.group(3)})

print("清单条数:", len(items))

# 章节标题位置
secs = []
for i, ln in enumerate(lines):
    if re.match(r"\\(chapter|section|subsection)\{", ln.strip()):
        secs.append((i, ln.strip()))

def sec_of_line(li):
    cur = "（文前）"
    for idx, name in secs:
        if idx <= li:
            cur = name
        else:
            break
    return cur

def clean_sec(s):
    m = re.search(r"\\(\w+)\{(.*?)\}", s)
    if not m:
        return s
    lv = {"chapter": "章", "section": "  节", "subsection": "    小节"}[m.group(1)]
    return lv + " " + m.group(2)

found = 0
dist = collections.Counter()
miss = []
loc = []
for it in items:
    key = norm(it["txt"])[:26]
    if len(key) < 8:
        continue
    # 在 tex 中找
    p = ntex.find(key)
    if p < 0:
        miss.append(it["no"])
        continue
    found += 1
    # 反查行号
    import bisect
    li = bisect.bisect_right(offsets, p) - 1
    li = max(0, min(li, len(lines) - 1))
    sec = clean_sec(sec_of_line(li))
    dist[sec] += 1
    loc.append((it["no"], it["prob"], li + 1, sec, it["txt"][:40]))

print("定位成功:", found, "  失败:", len(miss))
print()
print("=== 高度疑似句的章节分布（按条数降序）===")
for k, v in dist.most_common():
    print(f"{v:4d}  {k}")

with io.open(LST.replace(".txt", "_loc.txt"), "w", encoding="utf-8") as f:
    f.write("高度疑似句定位（行号 / 章节 / 概率）\n\n")
    for no, pr, li, sec, pre in loc:
        f.write(f"{no:3d}. [%5.1f%%] L{li:5d}  {sec}  | {pre}\n")
print()
print("写出定位清单")
