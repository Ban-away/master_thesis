# -*- coding: utf-8 -*-
"""把图 2-1（fig:engine-stations）从 L510 段落之后移到该段落之前。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    # 定位：目标段落行、figure 起止行
    para = None
    for i, ln in enumerate(lines):
        if "研究层面使用的公开数据集具有与之对应的结构" in ln:
            para = i
            break
    if para is None:
        print("!! 未找到目标段落")
        sys.exit(1)

    beg = end = None
    for i in range(para, min(para + 12, len(lines))):
        if lines[i].strip() == r"\begin{figure}[htbp]":
            beg = i
        if lines[i].strip() == r"\end{figure}" and beg is not None:
            end = i
            break
    if beg is None or end is None:
        print("!! 未找到紧邻的 figure 环境")
        sys.exit(1)

    if r"fig:engine-stations" not in "\n".join(lines[beg:end + 1]):
        print("!! 该 figure 不是 fig:engine-stations")
        sys.exit(1)

    fig = lines[beg:end + 1]
    # 删除 figure 及其后紧跟的一个空行
    rest = lines[:beg] + lines[end + 1:]
    drop = 0
    while drop < len(rest) and rest[beg + drop].strip() == "":
        drop += 1
    del rest[beg:beg + 1]  # 只删掉 figure 之后那一个空行，保留段落间隔

    # 在目标段落之前插入 figure 块
    new = rest[:para] + fig + [""] + rest[para:]
    with io.open(TEX, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(new))
    print("已移动图 2-1：原 L%d-L%d → 段落 L%d 之前" % (beg + 1, end + 1, para + 1))


if __name__ == "__main__":
    main()
