# -*- coding: utf-8 -*-
"""统一图注格式：面板说明由「（(a) …」改为「（其中 (a) 为 …」，并补上图 2-2 的派生量说明。
全部替换断言唯一命中。
"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # 图 2-2：吸收原图底部说明句，标题不再宣称"气路截面分布"（截面位置已由图 2-1 承担）
    (
        r"\caption{N-CMAPSS 数据集十四通道的物理类型构成与气路截面分布}",
        r"\caption{N-CMAPSS 数据集十四通道的物理类型构成（四类通道均为布置在气路与转子上的物理测点，不含由测点换算得到的派生量）}",
    ),
    # 图 2-3
    (
        r"（(a) 各通道与高度、马赫数、油门角、进口总温的 Pearson 相关系数；",
        r"（其中 (a) 为各通道与高度、马赫数、油门角、进口总温的 Pearson 相关系数；",
    ),
    # 图 2-3 的 (b)
    (
        r"(b) 通道两两相关系数的下三角矩阵，红框标出",
        r"(b) 为通道两两相关系数的下三角矩阵，红框标出",
    ),
    # 图 2-4
    (
        r"（(a) 以高度、马赫数、油门角、进口总温对每个通道作最小二乘回归的 $R^{2}$，",
        r"（其中 (a) 为以高度、马赫数、油门角、进口总温对每个通道作最小二乘回归的 $R^{2}$，",
    ),
    (
        r"(b) 固定巡航窗口内寿命早期与末期样本的均值差，",
        r"(b) 为固定巡航窗口内寿命早期与末期样本的均值差，",
    ),
    (
        r"(c) 同一窗口内 T50 的样本级分布，",
        r"(c) 为同一窗口内 T50 的样本级分布，",
    ),
    # 图 2-6
    (
        r"（(a) 六台机组全量样本按 25 行抽 1 行得到 196266 点的飞行包线，",
        r"（其中 (a) 为六台机组全量样本按 25 行抽 1 行得到 196266 点的飞行包线，",
    ),
    (
        r"(b) 机组 \#2 第 3 循环的完整航段，",
        r"(b) 为机组 \#2 第 3 循环的完整航段，",
    ),
    (
        r"(c) 高度分布按 1 kft 分箱；(d) 六台机组的循环数与样本量）",
        r"(c) 为高度分布按 1 kft 分箱；(d) 为六台机组的循环数与样本量）",
    ),
    # 图 2-7
    (
        r"（(a) 六台机组的剩余寿命随绝对循环数递减的轨迹，",
        r"（其中 (a) 为六台机组的剩余寿命随绝对循环数递减的轨迹，",
    ),
    (
        r"(b) DS01 与 DS02 首台机组被改写的健康参数轨迹；",
        r"(b) 为 DS01 与 DS02 首台机组被改写的健康参数轨迹；",
    ),
    (
        r"(c) 十个健康参数在两个子集的峰值幅度（$\times10^{3}$），",
        r"(c) 为十个健康参数在两个子集的峰值幅度（$\times10^{3}$），",
    ),
    (
        r"(d) 六台机组高压涡轮效率修正量随循环的增长，",
        r"(d) 为六台机组高压涡轮效率修正量随循环的增长，",
    ),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()
    fails = []
    for old, new in RULES:
        n = src.count(old)
        if n != 1:
            fails.append((n, old[:60]))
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
