# -*- coding: utf-8 -*-
# 补E-A数据效率表+E-B学习率鲁棒性表入§5.4.2(结论性实验完整数据呈现)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ea_eb_tables"
ANCHOR = "范式决定表征是否具备时间演化结构"
NEW = r"""数据效率与学习率鲁棒性的完整网格分别见表~\ref{tab:data-efficiency} 与表~\ref{tab:lr-robustness}。

\begin{table}[htbp]
    \centering
    \caption{数据效率：不同训练窗预算下三态的综合得分（paper5\_full，括号内为收敛种子数/总数）}
    \label{tab:data-efficiency}
    \begin{tabularx}{\textwidth}{XCCC}
        \toprule
        训练窗 & 微调 & 冻结 & 随机 \\
        \midrule
        300 & 0.877（4/5） & 0.852（5/5） & 0.717（1/5） \\
        600 & 0.899（5/5） & 0.862（5/5） & 0.653（2/5） \\
        1715（C0） & 0.922（5/5） & 0.842（3/5） & 0.675（3/5） \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：均值按收敛种子计；随机臂低预算下大量发散（300 窗仅 1/5 收敛），微调最省数据且最稳。早段 AUC（退化前半段对健康段）：微调 0.728/0.747、冻结 0.668/0.692、随机 0.491/0.498（300/600 窗），微调早段判别力最强。}
\end{table}

\begin{table}[htbp]
    \centering
    \caption{学习率鲁棒性：编码器学习率扫描下微调与随机的综合得分（EP100 预算，paper5，$n=3$）}
    \label{tab:lr-robustness}
    \begin{tabularx}{\textwidth}{XCCC}
        \toprule
        编码器学习率 & 微调 & 随机 & 随机发散 \\
        \midrule
        $10^{-3}$ & 0.912（3/3） & 0.626（2/3） & 1/3 \\
        $5\times10^{-4}$ & 0.899（3/3） & 0.515（1/3） & 2/3 \\
        $10^{-4}$ & 0.889（3/3） & 0.887（3/3） & 0/3 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：EP100 消融预算，paper5 口径组内可比；微调三档学习率均 3/3 收敛、宽学习率稳定，随机高学习率发散、须降至 $10^{-4}$ 才稳定并接近微调。}
\end{table}

"""
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW + ANCHOR)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入E-A/E-B表")
