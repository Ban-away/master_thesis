# -*- coding: utf-8 -*-
# 新增"工况条件化增益的跨子集复现"小节(方案A:DS04/DS07/FDI D-A)+表+图，插入§5.4.2后、跨数据集泛化节前的位置。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_film_crossval"

ANCHOR = "\\section{跨数据集泛化验证}"
NEW = r"""\subsection{工况条件化增益的跨子集复现}

主集 DS02 上工况条件化（FiLM）带来 0.0445 的综合得分增益（$p=0.001$）。为检验这一增益是否依赖单一数据集，在 N-CMAPSS 的 DS04 与 DS07 两个子集上以相同协议重复开/关 FiLM 对照（D 臂开 FiLM、A 臂关 FiLM，各 5 个种子），并在 FDI-DS04 传感器故障数据集上做旁证。各对照均含输入改造与变分正则，仅 FiLM 开关不同。因 DS04/DS07 数据尺度较大，FiLM 检测头在标准学习率下偶发梯度爆炸，统一施加头部梯度裁剪（范数 1.0）以稳定训练，编码器裁剪保持与主线一致。

结果见表~\ref{tab:film-gain} 与图~\ref{fig:film-gain}。三个退化检测数据集的 FiLM 增益均为正且显著：DS04 为 $+0.0642\pm0.0120$（$n=5$，$p=0.0003$），DS07 为 $+0.0666\pm0.0122$（$n=4$，$p=0.0017$，一个种子训练发散未纳入），与主集 DS02 的 $+0.0445$ 方向一致、量级相当。FDI-DS04 传感器故障任务的增益较小（$+0.0159\pm0.0076$，$p=0.0095$）但仍显著。这表明工况条件化的收益在退化检测任务上可跨子集复现，而在传感器故障任务上减弱，与工况调制的机理一致：退化检测中工况变化主导正常分数分布，条件化收益大；传感器故障的判据更多依赖通道间残差，条件化收益相对有限。

\begin{table}[htbp]
    \centering
    \caption{工况条件化（FiLM）增益的跨数据集对照（D$-$A，paper5\_full，配对 $t$ 检验）}
    \label{tab:film-gain}
    \begin{tabularx}{\textwidth}{XCCCC}
        \toprule
        数据集 & 任务 & D$-$A & $n$ & $p$ \\
        \midrule
        N-CMAPSS DS02（主集） & 退化 & $+0.0445$ & 5 & 0.001 \\
        N-CMAPSS DS04 & 退化 & $+0.0642\pm0.0120$ & 5 & 0.0003 \\
        N-CMAPSS DS07 & 退化 & $+0.0666\pm0.0122$ & 4 & 0.0017 \\
        FDI-DS04 & 传感器故障 & $+0.0159\pm0.0076$ & 5 & 0.0095 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：D 臂开 FiLM、A 臂关 FiLM，其余配置一致；DS04/DS07/FDI 施加头部梯度裁剪稳定训练。$n$ 为收敛配对数。}
\end{table}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=13.5cm]{figures/fig-film-gain.png}
    \caption{工况条件化增益 D$-$A 的跨数据集森林图（点为配对均值，横线为$\pm$标准差，虚线为主集 DS02 参考）}
    \label{fig:film-gain}
\end{figure}

"""

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW + ANCHOR)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入满血FiLM跨子集小节")
