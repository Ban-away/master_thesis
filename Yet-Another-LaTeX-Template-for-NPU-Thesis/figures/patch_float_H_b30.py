# -*- coding: utf-8 -*-
# 第三十批：图表统一[H]紧跟正文，消除浮动位置空洞，上下隙=intextsep=10pt。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
n1 = s.count("\\begin{table}[htbp]"); n2 = s.count("\\begin{figure}[htbp]")
if "\\usepackage{float}" not in s:
    s = s.replace("\\usepackage{placeins}", "\\usepackage{placeins}\n\\usepackage{float}")
s = s.replace("\\begin{table}[htbp]", "\\begin{table}[H]")
s = s.replace("\\begin{figure}[htbp]", "\\begin{figure}[H]")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK: table[H]=%d figure[H]=%d, float包已加" % (n1, n2))
