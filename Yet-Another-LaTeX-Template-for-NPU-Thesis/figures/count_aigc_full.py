# -*- coding: utf-8 -*-
# 整段比对版：用完整块文本（归一化后）判断是否仍在 tex 中，修正前缀匹配的假阴性。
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

done, left, bad = [], [], []
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    it = {"no": m.group(1), "lv": m.group(2), "prob": float(m.group(3)), "txt": m.group(5).strip()}
    nt = norm(it["txt"])
    if len(nt) < 20:
        bad.append(it)
        continue
    (left if nt in ntex else done).append(it)

print("整段比对：已改 %d  未改 %d  （跳过 %d）" % (len(done), len(left), len(bad)))
print()
print("=== 真未改，按概率分档 ===")
for th in [95, 92, 90, 88, 84, 80, 70, 60, 0]:
    print("  >= %d%%: %d" % (th, sum(1 for x in left if x["prob"] >= th)))
print()
print("=== 真未改且 >=84%% 清单 ===")
hi = sorted([x for x in left if x["prob"] >= 84], key=lambda x: -x["prob"])
print("  ".join("#%s/%s/%.1f" % (x["no"], x["lv"][0], x["prob"]) for x in hi))
print()
print("=== 真未改 medium 清单 ===")
me = sorted([x for x in left if x["lv"] == "medium"], key=lambda x: -x["prob"])
print("  ".join("#%s/%.1f" % (x["no"], x["prob"]) for x in me))
