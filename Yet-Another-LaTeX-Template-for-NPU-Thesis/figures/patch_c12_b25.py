# -*- coding: utf-8 -*-
# 第二十五批：§5.3 新增 C12 重构vs预测目标架构对照小节（n=5）。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
ANCHOR = "改进的收益因此更可能来自输入表示、基准条件化与表征质量这些特征层要素，而不是检测头结构或训练策略的进一步复杂化。第~5.1~节的调参结论与此互为印证。"
NEW = ANCHOR + "\n\n" + r"""\subsection{重构目标与预测目标的架构对照}

第~3~章以重构误差作为判据。一个自然的疑问是：把重构目标换成预测目标（预测下一窗口），能否让工况条件通路承担更实质的响应、从而提升检测？本节在 C0 配置下对照三种架构：self（重构输入窗，即 D 臂的等价对照）、next（预测下一窗、窗级 FiLM）、next_ps（预测下一窗、逐时刻 FiLM），各 5 个随机种子，结果见表~\ref{tab:c12-arch} 与图~\ref{fig:c12-arch}。

\begin{table}[htbp]
    \centering
    \caption{重构目标与预测目标的架构对照（C0 配置，5 个随机种子，max 聚合与验证集 $P_{99}$）}
    \label{tab:c12-arch}
    \begin{tabularx}{\textwidth}{XCCC}
        \toprule
        架构 & 检测目标 & AUC(late) & 正常误报率 \\
        \midrule
        self（重构） & 重构输入窗 & 0.9812$\pm$0.0033 & 0.0759$\pm$0.0129 \\
        next（预测） & 预测下一窗 & 0.9818$\pm$0.0036 & 0.0808$\pm$0.0105 \\
        next\_ps（逐时刻预测） & 预测下一窗 & 0.9878$\pm$0.0002 & 0.2281$\pm$0.0283 \\
        D 臂（重构+窗级 FiLM） & 重构输入窗 & 0.9831$\pm$0.0032 & 0.0998$\pm$0.0246 \\
        \bottomrule
    \end{tabularx}
    \par\smallskip
    {\footnotesize 注：self 与 D 臂的等价性以消融口径综合分（AUC(late)、AUC(full)、$F_1$、准确率与误报率补项五项等权）做配对检验，差 0.0055，$p=0.079$，不显著；该口径与主结果综合分不同，仅用于本对照内部比较。}
\end{table}

self 与 D 臂各项指标接近，配对差异不显著，确认自重构对照与主框架等价。把目标换成预测后，next 与 next_ps 的检测性能并未超过重构式：next_ps 的晚段 AUC 虽略高（0.988），正常误报率却升至 0.228，约为 self（0.076）的 3 倍，综合分被误报拖低。预测式判据对健康段波动更敏感，预测下一窗的误差在正常过渡处也容易抬高，阈值难以兼顾排序能力与误报代价。

\begin{figure}[htbp]
  \centering
  \includegraphics[width=13.5cm]{figures/fig-c12-arch.png}
  \caption{重构目标与预测目标的架构对照（C0 配置，5 个随机种子）。（a）晚段 AUC：四种架构接近，next\_ps 略高；（b）正常误报率：next\_ps 显著高于其余三者，约为 self 的 3 倍}
  \label{fig:c12-arch}
\end{figure}

因此，预测目标并未带来检测增益，反而以误报率为代价；重构目标在渐变退化检测上更合适。该对照与第~5.4~节的预训练范式结论并不矛盾：预测式\emph{预训练}的表征占优（其时间演化结构契合退化过程），但下游\emph{检测目标}仍以重构式更稳。两者分别作用于表征来源与判据形态，不可混为一谈。"""
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_c12_b25")
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：§5.3 新增 C12 架构对照小节")