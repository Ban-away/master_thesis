# -*- coding: utf-8 -*-
# 论文新增"突变异常的双分支检测扩展"小节(§5.6判据层边界后)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_dualbranch"
ANCHOR = "\\subsection{三类适用条件}"
NEW = r"""\subsection{突变异常的双分支检测扩展}

前述判据层分析针对渐变退化，其连续多窗确认机制在抑制健康瞬态的同时，也会滤除突变（突发）故障——突变故障恰以单窗或短窗尖峰为形态。为在不破坏渐变检测的前提下扩展突变检测能力，本文提出双分支判据。

诊断表明突变故障分两类形态：SKAB 传感器故障表现为单一通道持续高误差（故障通道持续长度均值 3.6 窗），FDI 部件故障表现为多通道短暂协同（故障检出窗平均 2.03 个高误差通道）。据此突变分支按故障类型分治：传感器故障用逐通道持续性判据（同通道连续 $\geq 2$ 窗高误差），部件故障用空间一致性判据（$\geq 3$ 通道协同高误差），两者取或。渐变分支保持原重构分数与时间确认不变，双分支在决策层融合。

表~\ref{tab:dual-branch} 给出双分支在突变数据上的效果（自标定阈值）。在强瞬态抑制（$k=3$）下，渐变单独分支对 SKAB 召回仅 0.157、对 FDI 短暂故障召回为 0；加入突变分支后 SKAB 召回升至 0.297（$F_1$ 由 0.271 升至 0.458，误报率保持 0），FDI 召回由 0 恢复至 0.118。突变分支找回了被时间确认滤除的故障。

\begin{table}[H]
    \centering
    \caption{双分支突变检测效果（自标定阈值，$k=3$ 强瞬态抑制）}
    \label{tab:dual-branch}
    \begin{tabularx}{\textwidth}{LCCCC}
        \toprule
        数据集/分支 & 精确率 & 召回 & $F_1$ & 误报率 \\
        \midrule
        SKAB 渐变单独 & 1.000 & 0.157 & 0.271 & 0.000 \\
        SKAB 双分支 & 1.000 & 0.297 & 0.458 & 0.000 \\
        FDI 渐变单独 & --- & 0.000 & 0.000 & 0.000 \\
        FDI 双分支 & 0.944 & 0.118 & 0.209 & 0.032 \\
        \bottomrule
    \end{tabularx}
\end{table}

该扩展以不破坏渐变检测为硬约束。在 N-CMAPSS 上，突变分支触发的健康窗均已被渐变分支覆盖，新增健康误报为 0，组合后健康误报率与渐变单独分支一致（0.077），渐变检测能力完全保持。

须指出，双分支判据能消除健康瞬态误报并找回部分突变故障，但召回仍受重构分数信噪比限制（SKAB 0.297、FDI 0.118）：部分故障窗的重构误差本就不高，判据无法恢复不产生尖峰的弱故障。进一步提升需在特征层增强故障信号的可分性，属后续工作。

\subsection{三类适用条件}"""
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入双分支突变检测小节")
