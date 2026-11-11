# -*- coding: utf-8 -*-
import io

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

old = "阈值之外，窗口分数的聚合方式同样影响同一分位下的判定效果。"
new = "判定效果不止取决于阈值分位，也取决于窗口分数的聚合方式。"

assert s.count(old) == 1, s.count(old)
s = s.replace(old, new, 1)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK 首句已改")
