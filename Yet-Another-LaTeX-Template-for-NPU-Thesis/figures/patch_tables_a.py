# -*- coding: utf-8 -*-
"""调整表 2-5、2-6 的列宽并压缩过长单元格文字，消除末行只剩一两个字的问题。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # 表 2-5 三种数据划分方式：长文本列加宽，末列留足一行
    (r"\begin{tabular}{p{2.6cm}p{3.0cm}p{3.4cm}p{4.2cm}}",
     r"\begin{tabular}{p{2.4cm}p{3.2cm}p{3.6cm}p{5.4cm}}"),
    (r"本文采用，最接近工程部署",
     r"本文采用，接近工程部署"),

    # 表 2-6 通道分类与纳入判断：判断依据列由 6.6 加到 8.6
    (r"\begin{tabular}{p{2.6cm}p{1.6cm}p{1.6cm}p{6.6cm}}",
     r"\begin{tabular}{p{2.3cm}p{1.7cm}p{1.4cm}p{8.6cm}}"),
    (r"地面试车工况的主分量，可作工况向量分量",
     r"试车工况的主分量，可作工况向量分量"),
    (r"非独立物理量测，或为设定值、备用与重复记录",
     r"非独立物理量测，属设定值与备用记录"),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()
    fails = []
    for old, new in RULES:
        n = src.count(old)
        if n != 1:
            fails.append((n, old[:50]))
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
