# -*- coding: utf-8 -*-
import io, shutil, sys, json, os
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_appendix"
cross = json.load(open(r"D:\weixw\Documents\deepseek-harness\default-workspace\appendix_crossds.json", encoding="utf-8"))

# 跨数据集全阈值表(代表数据集, 多种子均值)
def thr_rows(ds_list):
    disp = {"fd001":"FD001","fd002":"FD002","fd003":"FD003","fd004":"FD004",
            "skab":"SKAB","uci525_noco":"UCI525","zenodo_t1":"Zenodo-T1","hai_2204":"HAI-2204"}
    rows = []
    for ds in ds_list:
        a = cross.get(ds, {})
        th = a.get("thresholds", {})
        cells = []
        for pv in ["P80","P90","P95","P99"]:
            t = th.get(pv, {})
            cells.append(f"{t.get('score',0):.3f}")
        f1 = a.get("f1",(0,0))[0]; fpr=a.get("fpr",(0,0))[0]
        rows.append(f"        {disp.get(ds,ds)} & " + " & ".join(cells) + f" & {f1:.3f} & {fpr:.3f} \\\\")
    return "\n".join(rows)

APPENDIX = r"""\appendix
%%=============================================================================%
%% 附录A 算法补充说明
%%-----------------------------------------------------------------------------%
\chapter{算法补充说明}

\section{关键符号含义汇总}
本文涉及的关键符号及其含义汇总于表~\ref{tab:symbols}。
\begin{table}[H]
    \centering
    \caption{关键符号含义汇总}
    \label{tab:symbols}
    \begin{tabularx}{\textwidth}{lLl}
        \toprule
        符号 & 含义 & 取值/维度 \\
        \midrule
        $W$ & 窗口长度（时间步） & 60 \\
        $S$ & 窗口滑移步长 & 60 \\
        $B$ & 批内窗口数 & 64 \\
        $D$ & 传感通道数 & 14 \\
        $L$ & 隐空间维度 & 64 \\
        $D_M$ & 编码器输出维度 & 768 \\
        $c$ & 工况向量 & $\mathbb{R}^4$ \\
        $x,\hat{x}$ & 输入/重构窗口张量 & $\mathbb{R}^{D\times W}$ \\
        $\phi,\theta$ & 编码器/解码器参数 & --- \\
        $z,\mu,\sigma$ & 隐变量及其均值/标准差 & $\mathbb{R}^{L}$ \\
        $\varepsilon$ & 重参数化噪声 & $\mathcal{N}(0,I)$ \\
        $\beta$ & KL 项权重 & $10^{-3}$ \\
        $\gamma,\delta$ & FiLM 缩放/平移参数 & $\mathbb{R}^{L}$ \\
        $d_i(t)$ & 通道 $i$ 退化水平漂移 & 标量 \\
        $\mu_i(c)$ & 通道 $i$ 工况 $c$ 健康基线 & 标量 \\
        $s_{t,i}$ & 时刻 $t$ 通道 $i$ 重构误差 & 标量 \\
        $s_w$ & 窗口异常分数 & 标量 \\
        $\tau$ & 告警阈值（验证 $P_{99}$） & 标量 \\
        $k$ & 连续确认窗口数 & 3 \\
        \bottomrule
    \end{tabularx}
\end{table}

\section{算法实现细节}
\subsection{输入表示改造（IdentityNorm）}
预训练编码器入口的逐窗实例归一化对每个窗口独立计算均值方差并标准化，会抹除承载退化的水平漂移。本文将其替换为恒等映射，并以训练集全局统计量 $(\mu_{\mathrm{train}},\sigma_{\mathrm{train}})$ 做标准化：
\begin{equation}
    x' = \frac{x - \mu_{\mathrm{train}}}{\sigma_{\mathrm{train}}},
\end{equation}
使退化水平信息贯穿输入、表征与判据。全局统计量仅由训练集健康数据估计，测试阶段固定不变。

\subsection{变分隐空间重构}
编码器输出经池化得到隐表示，VAE 头输出均值 $\mu$ 与对数方差 $\log\sigma^2$，按重参数化采样：
\begin{equation}
    z = \mu + \sigma \odot \varepsilon,\quad \varepsilon\sim\mathcal{N}(0,I).
\end{equation}
训练目标为重构损失与 KL 正则之和：
\begin{equation}
    \mathcal{L} = \lVert x - \hat{x}\rVert_1 + \beta\, D_{\mathrm{KL}}\big(q_\phi(z|x)\,\Vert\,p(z)\big),
\end{equation}
其中 $\beta=10^{-3}$，KL 项约束隐空间结构、缓解确定性重构的过拟合倾向。

\subsection{工况特征线性调制（FiLM）}
工况向量 $c$ 经线性映射生成逐通道缩放与平移参数，对隐空间调制：
\begin{equation}
    \gamma = W_\gamma c + b_\gamma,\quad \delta = W_\delta c + b_\delta,\quad h' = \gamma \odot h + \delta.
\end{equation}
各工况共享编码器而各具重构基准，新增调制参数约 640 个，与主模型联合优化。

\section{实验配置超参表}
主配置 C0 的超参数汇总于表~\ref{tab:hyperparam}，全部对照实验除被考察维度外均与此一致。
\begin{table}[H]
    \centering
    \caption{主配置 C0 超参数}
    \label{tab:hyperparam}
    \begin{tabularx}{\textwidth}{lLl}
        \toprule
        超参数 & 含义 & 取值 \\
        \midrule
        $W$ / $S$ & 窗口长度 / 滑移步长 & 60 / 60 \\
        EP & 训练轮数 & 300 \\
        BS & 批大小 & 64 \\
        $L$ & 隐空间维度 & 64 \\
        $\beta$ & KL 权重 & $10^{-3}$ \\
        WD & 权重衰减 & $10^{-3}$ \\
        LR\_ENC / LR\_HEAD & 编码器/头学习率 & $10^{-3}$ / $5\times10^{-3}$ \\
        GRAD\_CLIP & 梯度裁剪 & 1.0 \\
        损失 / DROP & 重构损失 / dropout & MAE / 0.2 \\
        聚合 / 阈值 & 分数聚合 / 告警阈值 & max / 验证 $P_{99}$ \\
        \bottomrule
    \end{tabularx}
\end{table}

%%=============================================================================%
%% 附录B 实验信息补充
%%-----------------------------------------------------------------------------%
\chapter{实验信息补充}
本附录补充正文因篇幅限制未完整展示的实验数据，全部结果与正文同口径（综合分 $\mathrm{paper5\_full}=(F_1+\text{PR-AUC}_{\mathrm{full}}+\mathrm{AUC}_{\mathrm{late}}+\text{Precision}+(1-\mathrm{FPR}))/5$）。

\section{三态对照逐种子完整结果}
微调、冻结、随机初始化三态在标准 C0 下的逐种子综合分见表~\ref{tab:threestate-seeds}。微调五种子全收敛；冻结与随机在标准 C0 下存在运行间不稳定，仅列稳定收敛种子。
\begin{table}[H]
    \centering
    \caption{三态对照逐种子综合分（标准 C0，DS02）}
    \label{tab:threestate-seeds}
    \begin{tabularx}{\textwidth}{lCCCCC}
        \toprule
        臂 & s42 & s123 & s456 & s789 & s2024 \\
        \midrule
        微调 & 0.9272 & 0.9087 & 0.9167 & 0.9316 & 0.9263 \\
        冻结 & 不稳 & 不稳 & 0.9034 & 0.8925 & 0.7304 \\
        随机 & 0.6021 & 发散 & 0.7651 & 0.6579 & 发散 \\
        \bottomrule
    \end{tabularx}
\end{table}
微调均值 $0.9221\pm0.0083$（5/5 收敛）；冻结稳定种子均值 0.8421（3/5）；随机稳定种子均值 0.6750（3/5）。微调显著优于随机（Welch $p=0.035$），方向性优于冻结（$p=0.29$，冻结方差大）。

\section{数据效率完整结果}
不同训练窗预算下三态的综合分与早段 AUC 见表~\ref{tab:dataeff-full}（五种子，括号内为收敛数）。
\begin{table}[H]
    \centering
    \caption{数据效率：训练窗预算 $\times$ 三态（综合分，收敛数/5）}
    \label{tab:dataeff-full}
    \begin{tabularx}{\textwidth}{lCCC}
        \toprule
        训练窗 & 微调 & 冻结 & 随机 \\
        \midrule
        300 & 0.877 (4/5) & 0.852 (5/5) & 0.717 (1/5) \\
        600 & 0.899 (5/5) & 0.862 (5/5) & 0.653 (2/5) \\
        1715 & 0.922 (5/5) & 0.842 (3/5) & 0.675 (3/5) \\
        \bottomrule
    \end{tabularx}
\end{table}
早段检测 AUC（早段退化 vs 健康）：w300 微调 0.728 / 冻结 0.668 / 随机 0.491；w600 微调 0.747 / 冻结 0.692 / 随机 0.498。各预算微调$>$冻结$>$随机，微调最省数据、早段判别力最强、低资源下最稳定。

\section{学习率鲁棒性完整结果}
编码器学习率扫描（EP100，三种子）见表~\ref{tab:lr-full}。
\begin{table}[H]
    \centering
    \caption{学习率鲁棒性（综合分，收敛数/3）}
    \label{tab:lr-full}
    \begin{tabularx}{\textwidth}{lCCC}
        \toprule
        编码器 LR & 微调 & 随机 & 随机发散 \\
        \midrule
        $10^{-3}$ & 0.912 (3/3) & 0.626 (2/3) & 1/3 \\
        $5\times10^{-4}$ & 0.899 (3/3) & 0.515 (1/3) & 2/3 \\
        $10^{-4}$ & 0.889 (3/3) & 0.887 (3/3) & 0/3 \\
        \bottomrule
    \end{tabularx}
\end{table}
微调 9/9 零发散、宽学习率稳定；随机高学习率发散，须降至 $10^{-4}$ 才稳定。

\section{跨域迁移完整结果}
预训练与随机初始化在跨子集迁移下的结果见表~\ref{tab:transfer-full}（三种子）。
\begin{table}[H]
    \centering
    \caption{跨域迁移（综合分，收敛数/3）}
    \label{tab:transfer-full}
    \begin{tabularx}{\textwidth}{lCCCC}
        \toprule
        迁移 & 预训练 & 随机 & $\Delta$ & 随机发散 \\
        \midrule
        DS01$\to$DS02 & 0.886 (3/3) & 0.832 (2/3) & $+0.054$ & 1/3 \\
        DS03$\to$DS02 & 0.915 (3/3) & 0.837 (3/3) & $+0.078$ & 0/3 \\
        \bottomrule
    \end{tabularx}
\end{table}
预训练迁移性能更高、早段检测更强（DS01 早段 AUC 0.827 vs 0.771；DS03 0.837 vs 0.758）、更稳定。

\section{FiLM 跨数据集验证完整结果}
开/关 FiLM 配对对照（head-clip 稳定化）见表~\ref{tab:film-full}。
\begin{table}[H]
    \centering
    \caption{FiLM 跨数据集配对增益（D$-$A）}
    \label{tab:film-full}
    \begin{tabularx}{\textwidth}{lCCCCC}
        \toprule
        数据集 & 任务 & D$-$A 均值$\pm$std & n & $p$ & 收敛 \\
        \midrule
        DS02 & 退化 & $+0.0445$ & 5 & 0.001 & 5/5 \\
        DS04 & 退化 & $+0.0642\pm0.0120$ & 5 & 0.00028 & 5/5 \\
        DS07 & 退化 & $+0.0666\pm0.0122$ & 4 & 0.00165 & 4/5 \\
        FDI-DS04 & 传感器故障 & $+0.0159\pm0.0076$ & 5 & 0.00954 & 5/5 \\
        \bottomrule
    \end{tabularx}
\end{table}
三个退化数据集 FiLM 增益均显著（$p<0.002$）方向一致；增益任务相关（退化大、传感器故障小）。

\section{工况维数消融完整结果}
FiLM 增益随工况向量维数变化见表~\ref{tab:cdim-full}（A 臂基准 0.8776）。
\begin{table}[H]
    \centering
    \caption{工况维数消融（DS02）}
    \label{tab:cdim-full}
    \begin{tabularx}{\textwidth}{lCCC}
        \toprule
        工况维数 & D 均值 & n & D$-$A \\
        \midrule
        1 维 (alt) & 0.9059 & 3 & $+0.0283$ \\
        2 维 (alt+Mach) & 0.9185 & 2 & $+0.0409$ \\
        4 维 (全) & 0.9221 & 5 & $+0.0445$ \\
        \bottomrule
    \end{tabularx}
\end{table}
FiLM 增益随工况信息充分性递增。head-clip 口径对照：DS02 D 臂 nohc 0.9272 vs hc 0.9235（差 0.0037），稳定化不改变结论。

\section{跨数据集全阈值结果}
跨数据集在不同阈值分位下的综合分（多种子均值）见表~\ref{tab:crossds-thr}，正文仅报告固定 $P_{95}$ 主值。
\begin{table}[H]
    \centering
    \caption{跨数据集全阈值综合分（均值）}
    \label{tab:crossds-thr}
    \begin{tabularx}{\textwidth}{lCCCCcc}
        \toprule
        数据集 & P80 & P90 & P95 & P99 & $F_1$ & FPR \\
        \midrule
""" + thr_rows(["fd001","fd002","fd003","fd004","skab","uci525_noco","zenodo_t1","hai_2204"]) + r"""
        \bottomrule
    \end{tabularx}
\end{table}
注：FD001 单工况单故障最易（0.890），工况/故障复杂度增加性能下降（FD004 0.660）；SKAB 突发故障排序好但工作点误报偏高（FPR 0.330）；Zenodo/HAI 漂移/攻击场景供泛化边界分析。

\section{TSB-AD-M 基准广覆盖评测}
为评估框架在更广时序异常检测基准上的泛化，本文在 TSB-AD-M 基准（200 条序列）上以固定 $P_{99}$ 阈值协议评测，覆盖 195/200（97.5\%），共 47 次运行、229 条序列记录，汇总见表~\ref{tab:tsbad}。
\begin{table}[H]
    \centering
    \caption{TSB-AD-M 基准汇总（固定 $P_{99}$ 协议）}
    \label{tab:tsbad}
    \begin{tabularx}{\textwidth}{lCC}
        \toprule
        指标 & 均值 & 标准差 \\
        \midrule
        PR-AUC & 0.4483 & 0.3591 \\
        AUC-ROC & 0.7338 & 0.2203 \\
        $F_1$（$P_{99}$） & 0.3718 & 0.3515 \\
        \bottomrule
    \end{tabularx}
\end{table}
指标方差较大，反映 TSB-AD-M 序列类型高度异质；框架在排序型指标（AUC 0.734）上表现稳定，工作点 $F_1$ 受序列异质性与固定阈值限制。该结果供广覆盖泛化边界参考，与本文燃机渐变退化主任务口径不同。

\section{传统基线完整对比}
统计/传统机器学习基线（MAD、PCA、KNN）在 SKAB 与 HAI 上的完整指标见表~\ref{tab:trad-baseline}。
\begin{table}[H]
    \centering
    \caption{传统基线完整对比（AUC / $F_1$ / FPR）}
    \label{tab:trad-baseline}
    \begin{tabularx}{\textwidth}{lCCC}
        \toprule
        数据集 & MAD & PCA & KNN \\
        \midrule
        SKAB & 0.886 / 0.789 / 0.001 & 0.528 / 0.037 / 0.010 & 0.886 / 0.758 / 0.010 \\
        HAI & 0.460 / 0.015 / 0.010 & 0.455 / 0.041 / 0.010 & 0.587 / 0.156 / 0.010 \\
        \bottomrule
    \end{tabularx}
\end{table}
传统基线在 SKAB 突发故障上排序尚可（MAD/KNN AUC 0.886）但召回有限；在 HAI 攻击场景上普遍较弱（AUC 0.45--0.59），与本文跨数据集结论一致。

%%-----------------------------------------------------------------------------%
%% 缩写表
%%-----------------------------------------------------------------------------%
\glsaddall
\printglossary[type=\acronymtype,title=缩写表,nonumberlist]
"""

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
START = "\\appendix"
END = "\\backmatter"
i = s.find(START); j = s.find(END)
if i < 0 or j < 0 or j < i:
    print("锚点异常", i, j); sys.exit(1)
if s.count(START) != 1 or s.count(END) != 1:
    print("锚点不唯一", s.count(START), s.count(END)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s[:i] + APPENDIX + "\n" + s[j:]
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：附录A/B 已补充")
