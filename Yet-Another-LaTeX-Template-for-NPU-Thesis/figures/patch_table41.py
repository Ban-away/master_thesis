# -*- coding: utf-8 -*-
"""表 4-1（多工况重构基准的三条组织路线）列宽与措辞微调，消除末行单字。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    (r"\begin{tabular}{p{2.6cm}p{3.2cm}p{2.4cm}p{2.6cm}p{3.2cm}}",
     r"\begin{tabular}{p{2.2cm}p{3.6cm}p{2.2cm}p{3.0cm}p{3.2cm}}"),
    (r"分段独立模型 & 每个工况独立训练或独立估计边界 & 随工况数线性增长 & 被丢弃或归属模糊 & 判据需分段标定，跨段不可比",
     r"分段独立模型 & 每工况独立训练或独立估计边界 & 线性增长 & 被丢弃或归属模糊 & 判据需分段标定，跨段不可比"),
    (r"隐空间条件化 & 共享模型，以调制参数搬移基准 & 增加数百个参数 & 可在工况空间连续插值 & 基准随工况平滑变化，判据全程一致",
     r"隐空间条件化 & 共享模型，调制参数搬移基准 & 数百个参数 & 可在工况空间连续插值 & 基准随工况平滑变化，判据全程一致"),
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
