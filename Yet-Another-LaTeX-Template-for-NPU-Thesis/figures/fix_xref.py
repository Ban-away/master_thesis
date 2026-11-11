# -*- coding: utf-8 -*-
"""修正交叉引用错误（依据 xref_audit 逐条核验）。"""
import io

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
LOG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fix_xref.log"

PAIRS = [
    # (定位串, 替换后)
    ("第~2.5~节的工况条件化、第~2.4~节的输入归一化改造",
     "第~2.5~节的工况条件化、第~3.3~节的输入归一化改造"),
    ("第~5.5.2~节的对照显示两者表现相近",
     "第~5.5.3~节的对照显示两者表现相近"),
    ("第~5.6~节另设留出机组 u20", "第~5.5.2~节另设留出机组 u20"),
    ("其定量结果与归因分析已在第~2.3.4~节给出",
     "其定量结果与归因分析已在第~2.3.3~节给出"),
    ("这一点在第~6.2~节的研究局限中被列为未验证项",
     "这一点在第~6.2.3~节的研究局限中被列为未验证项"),
    ("第~6.2~节据此把\u201c健康段界定\u201d列为工程落地的首要问题",
     "第~6.2.1~节据此把\u201c健康段界定\u201d列为工程落地的首要问题"),
]

with io.open(TEX, "r", encoding="utf-8") as f:
    src = f.read()

log = []
for old, new in PAIRS:
    n = src.count(old)
    if n == 1:
        src = src.replace(old, new)
        log.append("OK  1x  %s" % old[:40])
    else:
        log.append("MISS(%d) %s" % (n, old[:40]))

with io.open(TEX, "w", encoding="utf-8") as f:
    f.write(src)
with io.open(LOG, "w", encoding="utf-8") as f:
    f.write("\n".join(log))
print("\n".join(log))
