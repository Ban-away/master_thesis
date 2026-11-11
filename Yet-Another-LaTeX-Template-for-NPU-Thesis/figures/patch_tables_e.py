# -*- coding: utf-8 -*-
"""收口：表 4-1 五列重分配、表 2-7 文案缩短、正文术语与表同步。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # 表 4-1：五列 13.8cm 上限内重分配
    (r"\begin{tabular}{p{2.8cm}p{3.2cm}p{2.2cm}p{2.6cm}p{2.8cm}}",
     r"\begin{tabular}{p{2.8cm}p{3.0cm}p{2.1cm}p{2.8cm}p{3.1cm}}"),
    (r"被丢弃或归属模糊",
     r"被丢弃或模糊"),

    # 表 2-7：「多机组全生命周期」压到一行
    (r"14 通道 + 4 工况，多机组全生命周期",
     r"14 通道 + 4 工况、全生命周期"),

    # 正文术语与表同步
    (r"隐空间条件化把“工况差异”压缩为数百个调制参数",
     r"隐空间调制把“工况差异”压缩为数百个调制参数"),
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
