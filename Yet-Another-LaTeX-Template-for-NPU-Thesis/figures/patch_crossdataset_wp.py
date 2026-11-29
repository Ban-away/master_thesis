# -*- coding: utf-8 -*-
# 跨数据集表后补工作点指标表(F1/FPR/精确率/召回率),补齐指标呈现。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_crossdataset_wp"
ANCHOR = "CO 不作为输入。}\n\\end{table}"
NEW = r"""CO 不作为输入。}
\end{table}

表~\ref{tab:cross-dataset-wp} 补齐各数据集工作点的 $F_1$、误报率、精确率与召回率，与表~\ref{tab:cross-dataset} 的排序指标互为补充。

\begin{table}[H]
    \centering
    \caption{跨数据集工作点指标（$P_{95}$ 固定阈值，均值，种子数同表~\ref{tab:cross-dataset}）}
    \label{tab:cross-dataset-wp}
    \begin{tabularx}{\textwidth}{CCXXXX}
        \toprule
        数据集 & 子集/域 & $F_1$ & 误报率 & 精确率 & 召回率 \\
        \midrule
        C-MAPSS & FD001 & 0.708 & 0.011 & 0.934 & 0.570 \\
         & FD002 & 0.597 & 0.069 & 0.706 & 0.519 \\
         & FD003 & 0.595 & 0.069 & 0.617 & 0.579 \\
         & FD004 & 0.383 & 0.040 & 0.680 & 0.271 \\
        \midrule
        SKAB & --- & 0.756 & 0.330 & 0.661 & 0.887 \\
        UCI525 & CO 代理 & 0.803 & 0.096 & 0.909 & 0.720 \\
        Zenodo & T1 & 0.909 & 0.750 & 0.833 & 1.000 \\
         & T2 & 0.000 & 0.000 & 0.000 & 0.000 \\
         & T3 & 1.000 & 0.000 & 1.000 & 1.000 \\
        HAI & 20.07 & 0.225 & 0.096 & 0.154 & 0.419 \\
         & 21.03 & 0.280 & 0.050 & 0.193 & 0.508 \\
         & 22.04 & 0.232 & 0.050 & 0.187 & 0.306 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：工作点指标揭示排序之外的阈值可用性。SKAB 与 Zenodo T1 误报率偏高（0.330/0.750），源于健康段波动大、$P_{95}$ 阈值迁移到测试段后误报抬升；Zenodo T2 在该阈值下无检出（$F_1=0$），与其综合得分接近零能力下限一致；HAI 精确率低，健康波动抬高噪声底。早段 AUC 仅适用于具渐变早/晚结构的 N-CMAPSS 与 FDI，突发/漂移型数据集无此度量。}
\end{table}"""
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入跨数据集工作点指标表")
