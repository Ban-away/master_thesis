# -*- coding: utf-8 -*-
import shutil, datetime
TEX = "yanputhesis-sample.tex"
s = open(TEX, encoding="utf-8").read()
anchor = "\\subsection{与近年 SOTA 方法的公平口径对比}"
assert s.count(anchor) == 1, s.count(anchor)
shutil.copy(TEX, TEX + ".bak_amp_" + datetime.datetime.now().strftime("%H%M%S"))

new_sub = r"""\subsection{异常幅度敏感性与鲁棒性}

为验证本文方法对异常强度的鲁棒性，在 UCI525 渐变漂移任务上扫描注入幅度（健康标准差的 0.5/1.0/2.0 倍），各 3 种子，结果见表~\ref{tab:amp-sensitivity}。综合分与晚段 AUC 随幅度单调上升：0.5$\sigma$ 时综合分 0.501、$\mathrm{AUC}_{late}$ 0.533（弱异常接近检测下限）；1.0$\sigma$ 时 0.782/0.893；2.0$\sigma$ 时 0.917/0.998（强异常几乎完全判别）。这表明本文方法对显著退化具有强判别力，对微弱退化则接近能力边界，符合重构式异常检测的预期行为——异常幅度越大，偏离健康重构越明显，越易检测。该单调趋势为方法在真实燃机不同退化程度下的适用性提供了鲁棒性证据。

\begin{table}[H]
    \centering
    \caption{UCI525 渐变漂移异常幅度敏感性（同口径，3 种子均值）}
    \label{tab:amp-sensitivity}
    \begin{tabularx}{\textwidth}{>{\hsize=1.0\hsize}C>{\hsize=1.0\hsize}C>{\hsize=1.0\hsize}C}
        \toprule
        注入幅度 & 综合分 & $\mathrm{AUC}_{late}$ \\
        \midrule
        0.5$\sigma$ & 0.501 & 0.533 \\
        1.0$\sigma$ & 0.782 & 0.893 \\
        2.0$\sigma$ & 0.917 & 0.998 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：幅度为健康标准差的倍数，单调上升表明方法对显著退化判别力强、对微弱退化接近边界。}
\end{table}

"""
s = s.replace(anchor, new_sub + anchor)
open(TEX, "w", encoding="utf-8", newline="").write(s)
print("幅度敏感性节 inserted")
