# -*- coding: utf-8 -*-
"""分章统计：节数、小节数、小结数、表数、图数。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

SEC, SUB, SUM, TAB, FIG, CH = r"\section{", r"\subsection{", r"\subsection{本节小结}", r"\begin{table}", r"\begin{figure}", r"\chapter{"

idx = [i for i in range(len(s)) if s.startswith(CH, i)]
idx.append(len(s))

for k in range(len(idx) - 1):
    seg = s[idx[k]:idx[k + 1]]
    title = seg[len(CH):seg.index("}", len(CH))]
    print(f"ch{k+1:<2} sections={seg.count(SEC):2d} subsec={seg.count(SUB):2d} "
          f"summary={seg.count(SUM):2d} tables={seg.count(TAB):2d} figs={seg.count(FIG):2d} :: {title[:30]}")

print("\nTOTAL section =", s.count(SEC), "| subsection =", s.count(SUB),
      "| summary =", s.count(SUM), "| tables =", s.count(TAB), "| figs =", s.count(FIG))
