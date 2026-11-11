# -*- coding: utf-8 -*-
"""在 5.2 节图 5-2 之前插入阈值分位×聚合方式的联合敏感性图（p09 论文版）。"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_p09"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

ANCHOR = "阈值分位的选择同样受这一机制约束。"
if s.count(ANCHOR) != 1:
    print("锚点匹配数 =", s.count(ANCHOR)); sys.exit(1)

BLOCK = r"""阈值之外，窗口分数的聚合方式同样影响同一分位下的判定效果。图~\ref{fig:threshold-joint} 在六档分位与四种聚合方式上交叉评估：低分位段（$P_{85}$ 至 $P_{93}$）后段均值与均值两类聚合比窗口最大值聚合高 0.03 至 0.06，$P_{97}$ 之后回落；$P_{99}$ 处最大值聚合反超至 0.901，次优的前三最大值均值聚合为 0.897，四条线在该档的误报率同时降至 0.10 至 0.13。聚合方式与分位的这种互补关系说明，分位与聚合不应各自单独确定，而应按误报预算联合选择。

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figures/fig-threshold-joint.png}
  \caption{阈值百分位与窗口分数聚合方式的联合敏感性（完整配置，seed 42；四种聚合方式各为一条线，横轴为健康验证集分数所取的分位，圆圈标出各线在该指标下的最优点）。综合得分按五项等权计算，两个 AUC 分量不随阈值变化，曲线起伏来自 $F_1$、准确率与误报率}
  \label{fig:threshold-joint}
\end{figure}

"""

s = s.replace(ANCHOR, BLOCK + ANCHOR, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)
    print("备份 ->", BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已插入 fig:threshold-joint")
print("检查：fig:threshold-joint 出现", s.count(r"label{fig:threshold-joint}"), "次")
print("图 5-2 标签仍在：", s.count(r"label{fig:threshold-tradeoff}"), "次")
