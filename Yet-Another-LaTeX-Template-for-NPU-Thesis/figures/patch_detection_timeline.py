# -*- coding: utf-8 -*-
# §5.6插入早/晚段划分时序图(全寿命进度轴+RUL标注),与现有阈值轨迹图互补。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_detection_timeline"
ANCHOR = "\\subsection{两种口径的对照与方法边界}"
NEW = r"""图~\ref{fig:detection-timeline} 进一步以全寿命进度为轴给出早/晚段划分，直观说明"晚期有多晚"。晚期定义为退化后半程（RUL 低于退化跨度一半），其起点在全寿命 62\%--73\% 处，仍剩半数退化寿命，故晚期检出并不算迟；早期（退化前半）越线率仅 31\%--67\%，晚期 100\%，能力缺口在早期漏检而非晚期太迟。健康段的孤立尖峰（幅值可远超退化段）是瞬态误报的来源，须由连续多窗确认抑制。

\begin{figure}[H]
  \centering
  \includegraphics[width=13.5cm]{figures/fig-detection-timeline.png}
  \caption{退化识别的早/晚段划分（横轴为全寿命进度，纵轴为逐窗分数对数）：绿健康段、黄早期退化（退化前半）、红晚期退化（退化后半）；绿点线为退化起点，红点线为晚段起点（RUL 降至退化跨度一半）；金虚线为全局 $P_{99}$ 阈值。晚期分数持续越线（100\%），早期仅部分越线（31\%--67\%）}
  \label{fig:detection-timeline}
\end{figure}

\subsection{两种口径的对照与方法边界}"""
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：插入早/晚段划分时序图")
