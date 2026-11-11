# -*- coding: utf-8 -*-
"""表 2-5 / 2-6 / 2-7 / 4-1 的列宽与文案收敛，消除末行单字与断词。"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    # --- 表 2-5：划分方式列与评估列略宽，长句缩短 ---
    (r"\begin{tabular}{p{2.4cm}p{3.2cm}p{3.6cm}p{5.4cm}}",
     r"\begin{tabular}{p{3.0cm}p{3.4cm}p{3.6cm}p{5.4cm}}"),
    (r"按样本随机划分 & 同机组、同运行段混排 & 对相同分布的新样本是否有效 & 不适用：相邻窗口高度自相关，等价于训练集泄漏",
     r"样本随机划分 & 同机组、同段混排 & 对同分布新样本是否有效 & 不适用：相邻窗口高度自相关，等价于训练集泄漏"),
    (r"按时间前后划分 & 同机组早期训练、后期测试 & 对同一机组未来时段的预测能力 & 部分适用，但退化段不可避免进入测试",
     r"时间前后划分 & 同机组早期训练、后期测试 & 对同机组未来时段的预测能力 & 部分适用，但退化段不可避免进入测试"),
    (r"按机组划分 & 训练机组与测试机组不重叠 & 对未见机组的泛化能力 & 本文采用，接近工程部署",
     r"机组划分 & 训练机组与测试机组不重叠 & 对未见机组的泛化 & 本文采用，接近工程部署"),

    # --- 表 2-6：纳入列与通道类别列略宽，判断依据列相应回收 ---
    (r"\begin{tabular}{p{2.3cm}p{1.7cm}p{1.4cm}p{8.6cm}}",
     r"\begin{tabular}{p{2.4cm}p{1.7cm}p{1.6cm}p{8.3cm}}"),
    (r"协议字与计数器等 & 其余约 415 & 否 & 非独立物理量测，属设定值与备用记录",
     r"协议与计数等 & 其余约 415 & 否 & 非独立物理量测，属设定值与备用记录"),

    # --- 表 4-1：首列加宽，长短语收敛 ---
    (r"\begin{tabular}{p{2.2cm}p{3.6cm}p{2.2cm}p{3.0cm}p{3.2cm}}",
     r"\begin{tabular}{p{2.9cm}p{3.3cm}p{2.2cm}p{2.8cm}p{3.2cm}}"),
    (r"分段独立模型 & 每工况独立训练或独立估计边界 & 线性增长 & 被丢弃或归属模糊 & 判据需分段标定，跨段不可比",
     r"分段独立模型 & 各工况独立训练与边界估计 & 线性增长 & 被丢弃或归属模糊 & 判据需分段标定，跨段不可比"),
    (r"隐空间条件化 & 共享模型，调制参数搬移基准 & 数百个参数 & 可在工况空间连续插值 & 基准随工况平滑变化，判据全程一致",
     r"隐空间调制 & 共享模型，调制参数搬移基准 & 数百参数 & 可在工况空间连续插值 & 基准随工况平滑变化，判据全程一致"),

    # --- 表 2-7：tabularx 四列改为不等宽，避免断词 ---
    (r"\label{tab:datasets}" + "\n" + r"    \begin{tabularx}{\textwidth}{CCCC}",
     r"\label{tab:datasets}" + "\n" + r"    \begin{tabularx}{\textwidth}{>{\hsize=0.90\hsize}C>{\hsize=0.85\hsize}C>{\hsize=1.35\hsize}C>{\hsize=0.90\hsize}C}"),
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
