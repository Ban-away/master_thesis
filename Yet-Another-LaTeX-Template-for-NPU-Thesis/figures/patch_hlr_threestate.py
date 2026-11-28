# -*- coding: utf-8 -*-
# §5.4.2补头LR三态扫描表+图+解读(冻结最鲁棒/从头最敏感/微调居中,与enc-LR扫描互补)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_hlr_threestate"
ANCHOR = "\\label{fig:lr-robustness}\n\\end{figure}"
NEW = r"""\label{fig:lr-robustness}
\end{figure}

编码器学习率扫描（表~\ref{tab:lr-robustness}）刻画的是骨干可训两态的稳定性；为把冻结臂纳入同一鲁棒性图景，另以三态共同可训的检测头学习率为扫描维度（编码器学习率按各态固定：微调 $10^{-3}$、从头 $10^{-4}$、冻结为 0），结果见表~\ref{tab:hlr-threestate} 与图~\ref{fig:hlr-threestate}。

\begin{table}[htbp]
    \centering
    \caption{头学习率鲁棒性：三态在检测头学习率扫描下的综合得分（EP100，paper5，$n=3$，括号内收敛数）}
    \label{tab:hlr-threestate}
    \begin{tabularx}{\textwidth}{XCCC}
        \toprule
        头学习率 & 微调 & 从头 & 冻结 \\
        \midrule
        $10^{-3}$ & 0.894（3/3） & 0.885（3/3） & 0.894（3/3） \\
        $5\times10^{-3}$ & 0.854（3/3） & 0.867（3/3） & 0.889（3/3） \\
        $10^{-2}$ & 0.852（2/3） & 0.794（1/3） & 0.896（3/3） \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：编码器学习率按态固定（微调 $10^{-3}$、从头 $10^{-4}$、冻结 0）；冻结臂三档全收敛、对头学习率最鲁棒，从头臂高头学习率两个种子发散。}
\end{table}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=13.5cm]{figures/fig-hlr-threestate.png}
    \caption{三态头学习率鲁棒性曲线：冻结编码器固定故最稳，从头联合优化高头学习率最易失稳，微调居中}
    \label{fig:hlr-threestate}
\end{figure}

头学习率扫描给出与编码器学习率扫描互补的图景：冻结臂编码器固定，头学习率仅作用于轻量检测头，故三档均 3/3 收敛、得分稳定（0.894/0.889/0.896），对头学习率最鲁棒；从头臂编码器与头联合从头优化，头学习率升至 $10^{-2}$ 时两个种子发散、收敛得分降至 0.794，最敏感；微调臂居中（$10^{-2}$ 时一个种子发散）。这说明稳定性取决于哪个参数群被优化：预训练编码器一旦固定即成为稳定锚点，而可训编码器（微调/从头）在高头学习率下联合优化更易失稳。该结果与编码器学习率扫描（微调宽编码器学习率稳定）并不矛盾，二者分别刻画不同参数群的优化敏感度。"""
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入头LR三态表图")
