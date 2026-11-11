# -*- coding: utf-8 -*-
"""表 2-1 / 2-3 / 3-1 / 3-2 / 3-4 的末行单字收口。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # 表 2-1
    (r"依赖真实退化起始标注",
     r"依赖真实起始标注"),

    # 表 2-3
    (r"无显式自由度",
     r"隐式"),

    # 表 3-1：失效模式列加宽，成因列相应收窄
    (r"\begin{tabular}{p{2.4cm}p{3.4cm}p{3.4cm}p{2.4cm}}",
     r"\begin{tabular}{p{3.2cm}p{3.2cm}p{3.2cm}p{3.0cm}}"),
    (r"表征缺少时间演化结构",
     r"表征缺时间演化结构"),

    # 表 3-2：设计需求列文案压到一行
    (r"输入须保留水平信息 & 输入改造层",
     r"保留水平信息 & 输入改造层"),
    (r"健康基准随工况变化 & 条件化重构层",
     r"基准随工况变化 & 条件化重构层"),
    (r"判据需变分隐空间支撑 & 条件化重构层",
     r"判据需变分空间 & 条件化重构层"),

    # 表 3-4
    (r"与预训练一致，但检测失效",
     r"与预训练一致，但失效"),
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
