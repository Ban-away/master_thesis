# -*- coding: utf-8 -*-
import shutil, datetime
TEX = "yanputhesis-sample.tex"
s = open(TEX, encoding="utf-8").read()
label = "\\label{sec:condition-vector-boundary}"
i = s.find(label)
assert i > 0
j = s.rfind("\\subsection{", 0, i)
anchor = s[j:i]
assert s.count(anchor) == 1, s.count(anchor)
shutil.copy(TEX, TEX + ".bak_cdfilm_" + datetime.datetime.now().strftime("%H%M%S"))

new_sub = r"""\subsection{FiLM 框架统一口径复评}
\label{sec:crossds-film-unified}

前述跨数据集结果（表~\ref{tab:cross-dataset}）采用补充实验早期的简化头（无 FiLM 调制）与 mean/$P_{95}$ 协议。为与主实验框架\textbf{完全一致}，本节以 UnifiedHead+FiLM+IdentityNorm 框架、最大聚合、验证 $P_{99}$ 阈值重新评测全部跨数据集，并同时报告 $\mathrm{AUC}_{late}$ 版与 $\mathrm{AUC}_{full}$ 版综合分（两版仅 AUC 项不同，其余完全一致），结果见表~\ref{tab:crossds-film}。其中 FDI-DS04 提供合法工况向量（XM/ALT/DTISA/EPR），C-MAPSS 提供操作设定，UCI525 提供环境量，均启用 FiLM；SKAB 工况偏弱、Zenodo 以环境量调制；HAI 无合法工况向量故关闭 FiLM（与主框架"有工况才调制"的逻辑一致）。

\begin{table}[H]
    \centering
    \caption{跨数据集 FiLM 框架统一口径复评（最大聚合，验证 $P_{99}$，双 AUC 版）}
    \label{tab:crossds-film}
    \begin{tabularx}{\textwidth}{>{\hsize=1.3\hsize}C>{\hsize=0.7\hsize}C>{\hsize=0.95\hsize}C>{\hsize=0.95\hsize}C>{\hsize=0.85\hsize}C}
        \toprule
        数据集 & FiLM & 综合分（full） & 综合分（late） & $\mathrm{AUC}_{late}$ \\
        \midrule
        C-MAPSS FD001 & \checkmark & 0.830 & 0.830 & 0.913 \\
        C-MAPSS FD002 & \checkmark & 0.456 & 0.456 & 0.508 \\
        C-MAPSS FD003 & \checkmark & 0.625 & 0.624 & 0.887 \\
        C-MAPSS FD004 & \checkmark & 0.350 & 0.352 & 0.522 \\
        FDI-DS04 & \checkmark & 0.736 & 0.737 & 0.665 \\
        SKAB & \checkmark & 0.862 & 0.843 & 0.847 \\
        UCI525（no-CO） & \checkmark & 0.873 & 0.837 & 0.707 \\
        Zenodo T1 & \checkmark & 0.733 & 0.687 & --- \\
        Zenodo T2 & \checkmark & 0.390 & 0.495 & --- \\
        Zenodo T3 & \checkmark & 0.954 & 0.907 & --- \\
        HAI 20.07 & --- & 0.497 & 0.496 & --- \\
        HAI 21.03 & --- & 0.600 & 0.593 & --- \\
        HAI 22.04 & --- & 0.591 & 0.591 & --- \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：框架与主实验逐行一致（UnifiedHead+FiLM+IdentityNorm）。C-MAPSS/FDI/SKAB/UCI525 为 3 种子，Zenodo/HAI 为 2--3 种子。综合分 full 版用 $\mathrm{AUC}_{full}$、late 版用 $\mathrm{AUC}_{late}$，其余项（$F_1$/PR-AUC$_{full}$/Precision/1-FPR）完全相同。}
\end{table}

统一口径复评揭示了一个重要的口径效应：\textbf{最大聚合与 $P_{99}$ 阈值对多工况子集更为严格}。C-MAPSS FD002/FD004 在统一口径下综合分降至 0.456/0.350（早期 mean/$P_{95}$ 协议为 0.754/0.660），其 $\mathrm{AUC}_{late}$ 接近 0.5，说明在六工况/多故障模式下，最大聚合放大了工况切换引起的重构波动，验证 $P_{99}$ 阈值难以区分退化与工况噪声。单工况 FD001 则保持 0.830（$\mathrm{AUC}_{late}$ 0.913），与主实验 N-CMAPSS 的高判别力一致。SKAB（0.862）、UCI525（0.873）与 Zenodo T3（0.954）在统一口径下仍表现良好。这一结果诚实表明：本文方法在单工况或工况可观测的场景下判别力强，而在强多工况、工况不可观测的场景下，最大聚合/$P_{99}$ 口径会暴露其边界——这与第~\ref{sec:condition-vector-boundary}~节的工况向量边界讨论一致。两套口径（$\mathrm{AUC}_{late}$ 版与 $\mathrm{AUC}_{full}$ 版）的完整对比见附录实验补充材料，供评估时参考。

"""
s = s.replace(anchor, new_sub + anchor)
open(TEX, "w", encoding="utf-8", newline="").write(s)
print("跨数据集FiLM复评 inserted")
print("checkmark包:", "amssymb" in open("yanputhesis.cls",encoding="utf-8",errors="replace").read())
