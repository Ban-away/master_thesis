# -*- coding: utf-8 -*-
# 第七批：加入FiLM消融图和人工智能生成合成内容说明。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
PAIRS = [
    (
        r"Independent 的 Filtered 表包含 2946 行、45 个参数。",
        r"""图~\ref{fig:chronos-film-ablation} 将上述结果按 AUC、正常误报率和校准方式汇总，便于同时比较条件调制收益与工作点可用性。

\begin{figure}[htbp]
  \centering
  \includegraphics[width=13.5cm]{figures/fig-chronos-film-ablation.png}
  \caption{Chronos-FiLM 消融与校准对照。（a）UCI-MGT 与 Independent 上 FiLM、无 FiLM 和 ARX 的中位 AUC；（b）三种模型的最高正常误报率；（c）UCI-MGT 归纳校准与不同序列内部署校准窗口下的最高正常误报率。Independent 结果为 42、123、456 三组种子的汇总}
  \label{fig:chronos-film-ablation}
\end{figure}

Independent 的 Filtered 表包含 2946 行、45 个参数。"""
    ),
    (
        r"""\cleardoublepage
%%=============================================================================%
%% 参考文献以及附录""",
        r"""\section{人工智能生成合成内容说明}

本文研究过程中使用人工智能工具辅助完成部分实验脚本编写、图表生成和文字修订。实验数据均来自公开数据集或明确标注的受控合成异常，结果由可复现脚本计算生成。人工智能未替代研究者的实验设计、数据核验与结论判断，作者对最终内容负责。

\cleardoublepage
%%=============================================================================%
%% 参考文献以及附录"""
    ),
]
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_figure_ai_b7")
for old, new in PAIRS:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处完成" % len(PAIRS))
