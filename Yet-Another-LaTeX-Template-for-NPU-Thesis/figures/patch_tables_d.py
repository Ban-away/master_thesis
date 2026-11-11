# -*- coding: utf-8 -*-
"""表 2-7 的 tabularx 列系数再分配，消除“全生命/周期”断词。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    (r"\begin{tabularx}{\textwidth}{>{\hsize=0.90\hsize}C>{\hsize=0.85\hsize}C>{\hsize=1.35\hsize}C>{\hsize=0.90\hsize}C}",
     r"\begin{tabularx}{\textwidth}{>{\hsize=0.85\hsize}C>{\hsize=0.80\hsize}C>{\hsize=1.55\hsize}C>{\hsize=0.80\hsize}C}"),
    (r"主数据集：训练、验证与测试",
     r"主数据集（训练/验证/测试）"),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()
    fails = []
    for old, new in RULES:
        n = src.count(old)
        if n != 1:
            fails.append((n, old[:70]))
            continue
        src = src.replace(old, new)
    if fails:
        print("!! 未唯一命中：")
        for n, s in fails:
            print("   count=%d  %s" % (n, s))
        sys.exit(1)
    with io.open(TEX, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("已写入 %d 处" % len(RULES))


if __name__ == "__main__":
    main()
