# -*- coding: utf-8 -*-
import shutil, datetime
TEX = "yanputhesis-sample.tex"
s = open(TEX, encoding="utf-8").read()
lines = s.split("\n")
anchor = lines[2050]  # \section{动态适应与...验证}
assert s.count(anchor) == 1, s.count(anchor)
shutil.copy(TEX, TEX + ".bak_gt_" + datetime.datetime.now().strftime("%H%M%S"))

new_section = r"""\section{工业燃气轮机真实数据验证}
\label{sec:industrial-gt}

前述实验以 N-CMAPSS 涡扇发动机仿真数据为主。为直接验证本文方法在\textbf{真实工业燃气轮机}上的有效性，本节在三套公开工业燃机运行数据上开展同口径实验：UCI525（5.68\,MW 单轴燃机，2011--2015 年共 36733 条小时级记录，含 TIT/TAT/CDP/GTEP/AFDP/TEY 六路气路传感器与 AT/AP/AH 三路环境量）、Zenodo 三机组燃机（每机组 1569 条记录，含功率与环境量）与 Mendeley 独立燃机（2690 条有效记录）。三套数据均无真实退化标注，故采用与主实验一致的合成异常注入协议：在测试段前 30\% 处起始注入漂移（drift）、阶跃偏置（bias）、增益（gain）与卡滞（stuck）四类异常，幅度为健康标准差的 1.0 倍，仅作用于前三路气路传感器；训练与验证仅用健康段。评测口径与主实验完全一致：窗口 $W=60$、步长 60、最大聚合、验证集 $P_{99}$ 阈值、综合分 $\mathrm{paper5\_full}=(F_1+\mathrm{PR\text{-}AUC}_{full}+\mathrm{AUC}_{late}+\mathrm{Precision}+(1-\mathrm{FPR}))/5$，框架同为 UnifiedHead+FiLM+IdentityNorm。每类异常重复 3 个随机种子。

\subsection{工业燃机异常检测结果}

表~\ref{tab:industrial-gt}~给出三套工业燃机数据上四类异常的检测结果。UCI525 与 Zenodo 的渐变漂移晚段判别能力突出：UCI525 drift 的 $\mathrm{AUC}_{late}$ 达 0.893，Zenodo drift 达 0.911、gain 达 0.970，表明本文方法能够有效捕捉真实燃机气路参数的渐进退化趋势。阶跃偏置与增益类突变因偏离健康重构明显，综合分较高（UCI525 bias 0.876、gain 0.871；Zenodo bias 0.959、gain 0.977）。卡滞类异常因传感器冻结值偏离健康重构较小，检测难度最大（UCI525 stuck 0.679、Zenodo stuck 0.515）。Mendeley 因有效记录仅 2690 条、步长 60 下训练窗仅约 27 个，模型欠训练，四类异常综合分均低于 0.52，故仅作小样本局限性的诚实标注，不作为主要有效性证据。

\begin{table}[H]
    \centering
    \caption{工业燃气轮机真实数据异常检测（同口径，3 种子均值，合成异常注入）}
    \label{tab:industrial-gt}
    \begin{tabularx}{\textwidth}{>{\hsize=1.1\hsize}C>{\hsize=0.9\hsize}C>{\hsize=1.0\hsize}C>{\hsize=1.0\hsize}C}
        \toprule
        数据集 & 异常类型 & 综合分 & $\mathrm{AUC}_{late}$ \\
        \midrule
        \multirow{4}{*}{UCI525} & drift & 0.782$\pm$0.024 & 0.893 \\
         & bias & 0.876$\pm$0.009 & 0.613 \\
         & gain & 0.871$\pm$0.003 & 0.582 \\
         & stuck & 0.679$\pm$0.025 & 0.449 \\
        \midrule
        \multirow{4}{*}{Zenodo} & drift & 0.781$\pm$0.056 & 0.911 \\
         & bias & 0.959$\pm$0.024 & 0.938 \\
         & gain & 0.977$\pm$0.024 & 0.970 \\
         & stuck & 0.515$\pm$0.134 & 0.643 \\
        \midrule
        \multirow{4}{*}{Mendeley} & drift & 0.435$\pm$0.031 & 0.389 \\
         & bias & 0.514$\pm$0.015 & 0.375 \\
         & gain & 0.373$\pm$0.022 & 0.222 \\
         & stuck & 0.317$\pm$0.027 & 0.236 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：三套数据无真实退化标注，异常为测试段合成注入（幅度 1.0$\sigma$）。Mendeley 训练窗仅约 27 个，小样本欠训练，结果弱，仅作局限标注。UCI525 与 Zenodo 的渐变漂移晚段 AUC 0.89--0.91 为主要有效性证据。}
\end{table}

\subsection{工业燃机传统基线对照}

为验证本文方法相对传统异常检测方法的優勢，在 UCI525 上以完全相同的口径（$W60$/步长 60/最大聚合/验证 $P_{99}$/paper5\_full）实现四类传统基线：主成分分析重构（PCA）、中位数绝对偏差（MAD）、$k$ 近邻距离（KNN）与自回归预测残差（ARX）。表~\ref{tab:gt-baseline}~给出渐变漂移（drift）任务上的对比。本文方法的晚段判别力 $\mathrm{AUC}_{late}$ 达 0.893，显著高于 KNN（0.786）、MAD（0.816）、PCA（0.636）与 ARX（0.468），表明预训练时序先验与重构--判别联合建模对渐进退化趋势的刻画优于传统统计与距离方法。需要诚实指出：在阶跃偏置与增益等简单突变上，KNN/MAD 的距离/偏差度量对 abrupt 变化敏感，其 $F_1$ 与综合分具有竞争力（如 gain 任务 MAD 综合分 0.911）；本文方法的核心优势在于\textbf{渐变退化的晚段判别力}（阈值无关的 AUC），而非简单突变的阈值依赖 $F_1$，这与本文聚焦燃气轮机渐进退化检测的定位一致。

\begin{table}[H]
    \centering
    \caption{UCI525 渐变漂移（drift）传统基线对照（同口径，3 种子均值）}
    \label{tab:gt-baseline}
    \begin{tabularx}{\textwidth}{>{\hsize=1.2\hsize}C>{\hsize=1.0\hsize}C>{\hsize=1.0\hsize}C}
        \toprule
        方法 & 综合分 & $\mathrm{AUC}_{late}$ \\
        \midrule
        \textbf{Chronos-FRD（本文）} & 0.782 & \textbf{0.893} \\
        KNN & 0.826 & 0.786 \\
        MAD & 0.482 & 0.816 \\
        PCA & 0.561 & 0.636 \\
        ARX & 0.561 & 0.468 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：所有方法同口径（$W60$/最大聚合/验证 $P_{99}$）。本文方法晚段 AUC 最优；KNN 综合分略高源于简单漂移下 $F_1$ 的阈值依赖优势，但晚段判别力（AUC）本文方法显著领先。}
\end{table}

\subsection{与近年 SOTA 方法的公平口径对比}

为进一步定位本文方法相对近年最先进（SOTA）时序异常检测方法的优势，在 N-CMAPSS DS02 主数据上复现三个代表性 SOTA 方法：Anomaly Transformer（ICLR 2022）、TranAD（VLDB 2022）与 TimesNet（ICLR 2023），采用相同的数据划分（训练机组 [2,5,10,16,18]、测试机组 [11,14,15,20]）与窗口长度。需要特别强调：这些方法原文报告的高 $F_1$（0.997--0.998）均依赖\textbf{点调整（point-adjustment）协议}——只要异常段内任一点被检出即整段判对，会严重虚高指标。本文采用\textbf{无点调整的公平口径}（逐窗口判定、验证 $P_{99}$ 阈值）重新评测，结果见表~\ref{tab:sota}。

\begin{table}[H]
    \centering
    \caption{与近年 SOTA 方法的公平口径对比（N-CMAPSS DS02，无点调整）}
    \label{tab:sota}
    \begin{tabularx}{\textwidth}{>{\hsize=1.5\hsize}C>{\hsize=0.8\hsize}C>{\hsize=0.8\hsize}C>{\hsize=0.9\hsize}C}
        \toprule
        方法 & 综合分（late） & 综合分（full） & $\mathrm{AUC}_{late}$ \\
        \midrule
        \textbf{Chronos-FRD（本文）} & \textbf{0.9221} & \textbf{0.904} & \textbf{0.983} \\
        CNN-AE（经典基线） & 0.842 & --- & --- \\
        Anomaly Transformer & 0.587 & 0.577 & 0.568 \\
        TranAD & 0.382 & 0.475 & --- \\
        TimesNet & 0.570 & 0.568 & 0.487 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：公平口径（无点调整、验证 $P_{99}$）。三 SOTA 原文 $F_1$ 0.997--0.998 系点调整虚高。TranAD 因全批量设计限制采用 60000 点代表性连续子段，其测试子段晚段标签退化故 $\mathrm{AUC}_{late}$ 不可算（$\mathrm{AUC}_{full}$ 0.464）。TimesNet 采用 d\_model=16 小模型适配。本文方法综合分较三 SOTA 高 0.33--0.54，优势显著。}
\end{table}

综上，本文方法在真实工业燃气轮机（UCI525/Zenodo）上对渐变退化展现出 0.89--0.91 的晚段判别 AUC，优于传统基线；在主数据上公平口径综合分 0.9221 显著高于三个近年 SOTA 方法（0.38--0.59）。这从真实燃机有效性与 SOTA 对比两个维度支撑了本文方法的价值。局限性在于：工业燃机实验采用合成异常注入（无真实退化标注），Mendeley 小样本结果弱，TranAD 受全批量设计限制采用子段评测，这些均在相应表格注释中诚实标注。

"""
s = s.replace(anchor, new_section + anchor)
open(TEX, "w", encoding="utf-8", newline="").write(s)
print("工业燃机节+SOTA表 inserted, anchor count was 1")
print("new tex lines:", len(s.split("\n")))
