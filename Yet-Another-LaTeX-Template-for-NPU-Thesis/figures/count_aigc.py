# -*- coding: utf-8 -*-
"""统计：183 块中已改（tex 中已找不到原文）与未改的比例，并列出未改的高概率块。"""
import io, re, bisect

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

done, left = [], []
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    it = {"no": m.group(1), "lv": m.group(2), "prob": float(m.group(3)), "txt": m.group(5).strip()}
    k = norm(it["txt"])[:24]
    if len(k) < 8:
        continue
    if ntex.find(k) >= 0:
        left.append(it)
    else:
        done.append(it)

print("已改（tex 中已无原文）:", len(done), "  未改:", len(left))
print()
print("=== 未改块按概率分布 ===")
for th in [95, 92, 88, 84, 80, 70, 0]:
    print(f"  >= {th}%: {sum(1 for x in left if x['prob'] >= th)}")

print()
print("=== 未改且 >=92% 的块（前 40 条预览）===")
hi = sorted([x for x in left if x["prob"] >= 92], key=lambda x: -x["prob"])
for x in hi[:40]:
    print(f"#{x['no']} [{x['lv']} {x['prob']}%] {x['txt'][:70]}")
