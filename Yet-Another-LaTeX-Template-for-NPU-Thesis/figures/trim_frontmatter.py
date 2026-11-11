# -*- coding: utf-8 -*-
"""前置部分精简：删术语表（定义 + 输出）、删图目录、删表目录；缩写表保留前置。"""
import re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
lines = open(P, encoding="utf-8").read().split("\n")
n0 = len(lines)

# 1) 删除 \newglossaryentry 定义块（从第一个 entry 到 \makeglossaries 之前）
i0 = next(i for i, l in enumerate(lines) if l.lstrip().startswith("\\newglossaryentry{"))
i1 = next(i for i, l in enumerate(lines) if l.strip().startswith("\\makeglossaries"))
entry_cnt = sum(1 for i in range(i0, i1) if lines[i].lstrip().startswith("\\newglossaryentry{"))
del lines[i0:i1]

# 2) 删除 术语表输出、图目录、表目录
drop = []
for i, l in enumerate(lines):
    s = l.strip()
    if s.startswith("\\printglossary[title=术语表"):
        drop.append(i)
    elif s == "\\listoffigures" or s.startswith("\\listoffigures "):
        drop.append(i)
    elif s == "\\listoftables" or s.startswith("\\listoftables "):
        drop.append(i)
if len(drop) != 3:
    print("警告：命中行数异常", len(drop))
for i in reversed(drop):
    del lines[i]

# 3) 同步修正 glsaddall 行注释
for i, l in enumerate(lines):
    if l.strip().startswith("\\glsaddall"):
        lines[i] = l.split("%")[0].rstrip() + "                          % 将全部缩写条目加入索引"

new = "\n".join(lines)
open(P, "w", encoding="utf-8").write(new)
print(f"删除 glossary entry {entry_cnt} 条，前置输出行 {len(drop)} 行；{n0} -> {len(lines)} 行")
print("剩余 check:")
for kw in ("\\printglossary", "\\listoffigures", "\\listoftables", "\\newglossaryentry"):
    print(f"  {kw}: {new.count(kw)}")
