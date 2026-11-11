# -*- coding: utf-8 -*-
import io, os
base = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
main = io.open(os.path.join(base, "yanputhesis-sample.tex"), encoding="utf-8").read()
print("main has 基石:", "基石" in main, "| idx:", main.find("基石"))
print("main has 理论基础与数据:", "理论基础与数据" in main)
tik = os.path.join(base, "figures", "fig-organization.tikz")
print("tikz exists:", os.path.exists(tik))
if os.path.exists(tik):
    s = io.open(tik, encoding="utf-8").read()
    print("tikz 基石:", "基石" in s)
    j = s.find("第2章")
    print("---- tikz around 第2章 ----")
    print(s[max(0, j - 300): j + 400])
