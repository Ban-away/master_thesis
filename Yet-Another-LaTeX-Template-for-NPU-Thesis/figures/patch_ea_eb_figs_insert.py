# -*- coding: utf-8 -*-
# 插入E-A/E-B曲线图引用+更新引导句。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ea_eb_figs"
PAIRS = [
("数据效率与学习率鲁棒性的完整网格分别见表~\\ref{tab:data-efficiency} 与表~\\ref{tab:lr-robustness}。",
 "数据效率与学习率鲁棒性的完整网格分别见表~\\ref{tab:data-efficiency} 与表~\\ref{tab:lr-robustness}，趋势曲线见图~\\ref{fig:data-efficiency} 与图~\\ref{fig:lr-robustness}。"),
("范式决定表征是否具备时间演化结构",
 r"""\begin{figure}[htbp]
    \centering
    \includegraphics[width=13.5cm]{figures/fig-data-efficiency.png}
    \caption{数据效率曲线：三态综合得分随训练窗预算的变化（微调最省数据且最稳，随机低预算大量发散）}
    \label{fig:data-efficiency}
\end{figure}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=13.5cm]{figures/fig-lr-robustness.png}
    \caption{学习率鲁棒性曲线：微调宽学习率稳定（3/3 收敛），随机高学习率发散、须降至 $10^{-4}$（括号内为收敛种子数）}
    \label{fig:lr-robustness}
\end{figure}

范式决定表征是否具备时间演化结构"""),
]
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常:", bad); sys.exit(1)
shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处" % len(PAIRS))
