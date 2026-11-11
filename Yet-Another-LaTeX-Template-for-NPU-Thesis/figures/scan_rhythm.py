# -*- coding: utf-8 -*-
"""量化诊断：段落句长均匀度、「这一X」回指密度、模糊评价词。"""
import io, re, statistics

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()
lines = s.split("\n")

# 只取正文行（非命令行、非空）
body = [(i, l) for i, l in enumerate(lines, 1)
        if l.strip() and not l.lstrip().startswith(("\\", "%"))]
total_chars = sum(len(l) for _, l in body)

# 「这一X」回指
zhe = re.findall("这一[^，。；、\\s]{1,4}", s)
# 模糊评价词
vague = ["较为", "较强", "较好", "较为明显", "一定程度上", "相对而言", "总体上", "总体上较为"]
vc = {w: s.count(w) for w in vague}

# 每段句长（以行代段：tex 中一段一行）
rows = []
for i, l in body:
    if len(l) < 120:
        continue
    sents = [x for x in re.split("[。；]", l) if len(x.strip()) > 3]
    if len(sents) < 3:
        continue
    lens = [len(x) for x in sents]
    cv = statistics.pstdev(lens) / statistics.mean(lens)  # 变异系数，越小越均匀
    rows.append((cv, len(sents), statistics.mean(lens), i, l[:44]))
rows.sort()

out = []
out.append("正文行数=%d  正文字符≈%d" % (len(body), total_chars))
out.append("「这一X」回指次数=%d（每千字 %.1f 次）" % (len(zhe), len(zhe) / total_chars * 1000))
top = {}
for z in zhe:
    top[z] = top.get(z, 0) + 1
out.append("回指高频：" + "、".join("%s×%d" % (k, v) for k, v in sorted(top.items(), key=lambda x: -x[1])[:8]))
out.append("模糊评价词：" + "、".join("%s×%d" % (k, v) for k, v in vc.items() if v))
out.append("")
out.append("## 句长最均匀的 15 段（变异系数最小 = 节奏最像尺子量过）")
for r in rows[:15]:
    out.append("L%-5d cv=%.2f 句数=%d 均长=%d | %s" % (r[3], r[0], r[1], r[2], r[4]))
out.append("")
out.append("## 句长反差最大的 5 段（已有节奏，无需动）")
for r in rows[-5:]:
    out.append("L%-5d cv=%.2f 句数=%d 均长=%d | %s" % (r[3], r[0], r[1], r[2], r[4]))

io.open(P.replace("yanputhesis-sample.tex", r"figures\ai_rhythm.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok")
