# -*- coding: utf-8 -*-
"""按版心宽度上限回收表 2-5 / 4-1 的列宽，消除 Overfull，并同步压缩长句。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # 表 2-5：四列上限 14.2cm
    (r"\begin{tabular}{p{3.0cm}p{3.4cm}p{3.6cm}p{5.4cm}}",
     r"\begin{tabular}{p{2.8cm}p{3.2cm}p{3.4cm}p{4.8cm}}"),
    (r"样本随机划分 & 同机组、同段混排 & 对同分布新样本是否有效 & 不适用：相邻窗口高度自相关，等价于训练集泄漏",
     r"样本随机划分 & 同机组同段混排 & 对同分布新样本是否有效 & 不适用：相邻窗口自相关，等价于训练集泄漏"),
    (r"机组划分 & 训练机组与测试机组不重叠 & 对未见机组的泛化 & 本文采用，接近工程部署",
     r"机组划分 & 训练机组与测试机组不重叠 & 未见机组的泛化 & 本文采用，接近工程部署"),

    # 表 4-1：五列上限 13.8cm
    (r"\begin{tabular}{p{2.9cm}p{3.3cm}p{2.2cm}p{2.8cm}p{3.2cm}}",
     r"\begin{tabular}{p{2.8cm}p{3.2cm}p{2.2cm}p{2.6cm}p{2.8cm}}"),
    (r"判据需分段标定，跨段不可比",
     r"判据分段标定，跨段不可比"),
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
