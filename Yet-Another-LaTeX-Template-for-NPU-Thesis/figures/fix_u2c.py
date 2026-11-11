# -*- coding: utf-8 -*-
"""修正第 4 章公式中工况向量符号 u -> c（与 4.2.2 的 c 统一）。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()
n1 = s.count("(u)")
n2 = s.count(", u)")
s = s.replace("(u)", "(c)").replace(", u)", ", c)")
io.open(P, "w", encoding="utf-8").write(s)
print("REPL (u)=", n1, ", u)=", n2)
