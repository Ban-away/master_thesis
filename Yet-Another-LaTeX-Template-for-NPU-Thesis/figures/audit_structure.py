# -*- coding: utf-8 -*-
"""结构完整性核验：章节树、本节小结覆盖、图表 label 与引用次数、重复 label。"""
import io, re, collections

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
lines = io.open(P, encoding="utf-8").read().splitlines()

chap = re.compile(r"^\s*\\chapter\{(.+)\}")
sect = re.compile(r"^\s*\\section\{(.+)\}")
subs = re.compile(r"^\s*\\subsection\{(.+)\}")
lab = re.compile(r"\\label\{([^}]+)\}")

print("===== 章节树 =====")
cur_ch = ""
sections = []
for i, l in enumerate(lines, 1):
    m = chap.match(l)
    if m:
        cur_ch = m.group(1)
        print(f"\n[C{i}] {cur_ch}  (line {i})")
        continue
    m = sect.match(l)
    if m:
        sections.append((i, cur_ch, m.group(1)))
        print(f"  S{i}: {m.group(1)}  (line {i})")
        continue
    m = subs.match(l)
    if m:
        print(f"      - {m.group(1)}")

# 本节小结覆盖
print("\n===== 本节小结统计 =====")
sub_count = 0
summary_count = 0
for i, l in enumerate(lines, 1):
    if subs.match(l):
        sub_count += 1
    if "本节小结" in l and (subs.match(l) or sect.match(l)):
        summary_count += 1
print("subsection 总数 =", sub_count, "| 含本节小结的标题 =", summary_count)

# 图表 label 与引用
print("\n===== 图表 label 与引用 =====")
labels = {}
dups = []
occ = collections.Counter(lab.findall("\n".join(lines)))
for k, v in occ.items():
    if v > 1:
        dups.append(k)
print("重复 label:", dups)

refs = collections.Counter(re.findall(r"\\ref\{([^}]+)\}", "\n".join(lines)))
fig_tab = []
for i, l in enumerate(lines, 1):
    m = re.search(r"\\caption\{(.+?)\}\s*$", l)
    m2 = lab.search(l)
    if m and m2:
        fig_tab.append((i, m2.group(1), m.group(1)[:60], refs.get(m2.group(1), 0)))

print(f"\n共 {len(fig_tab)} 个带 label 的 caption：")
unref = []
for i, lb, cap, n in fig_tab:
    mark = "" if n else "  <== 未被引用"
    print(f"  line {i}  {lb:28s} ref={n}  {cap}{mark}")
    if not n:
        unref.append(lb)
print("\n未被引用的 label:", unref)
