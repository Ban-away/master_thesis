# -*- coding: utf-8 -*-
"""扫描 tex 中所有"第 X.Y 节"式引用，输出引用处上下文与目标小节真实标题。"""
import io, re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\xref_audit.txt"

with io.open(TEX, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

# 建立节号 -> 标题
ch = 0
sec = 0
sub = 0
map2 = {}
map3 = {}
sec_owner = {}
for i, ln in enumerate(lines):
    if re.match(r"^\\chapter\{", ln):
        ch += 1; sec = 0; sub = 0
    elif re.match(r"^\\section\{", ln):
        sec += 1; sub = 0
        title = re.sub(r"^\\section\{", "", ln).rstrip("}")
        map2["%d.%d" % (ch, sec)] = (title, i + 1)
    elif re.match(r"^\\subsection\{", ln):
        sub += 1
        title = re.sub(r"^\\subsection\{", "", ln).rstrip("}")
        map3["%d.%d.%d" % (ch, sec, sub)] = (title, i + 1)

pat = re.compile(r"第\s*~?\s*(\d+\.\d+(?:\.\d+)?)\s*~?\s*节")
out = []
for i, ln in enumerate(lines):
    for m in pat.finditer(ln):
        num = m.group(1)
        if num.count(".") == 1:
            tgt = map2.get(num, ("<不存在>", 0))
        else:
            tgt = map3.get(num, ("<不存在>", 0))
        s = max(0, m.start() - 40)
        ctx = ln[s:m.end() + 40].replace("\n", " ")
        out.append("[%d] 引用=%s -> 目标=%s (行%d) | %s" % (i + 1, num, tgt[0], tgt[1], ctx))

out.append("")
out.append("===== 二级小节清单 =====")
for k in sorted(map2.keys(), key=lambda x: (int(x.split(".")[0]), int(x.split(".")[1]))):
    out.append("%s  %s  (行%d)" % (k, map2[k][0], map2[k][1]))
out.append("")
out.append("===== 三级小节清单 =====")
for k in sorted(map3.keys(), key=lambda x: tuple(int(y) for y in x.split("."))):
    out.append("%s  %s  (行%d)" % (k, map3[k][0], map3[k][1]))

with io.open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("REFS=%d" % (len(out) - 1))
