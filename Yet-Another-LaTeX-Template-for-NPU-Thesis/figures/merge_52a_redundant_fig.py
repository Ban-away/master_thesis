# -*- coding: utf-8 -*-
"""1) 删除图 5-3（fig:method-compare）——与表 5-6 同源同数据，信息完全重合
2) 合并 5.2.2「总体对比结果」与 5.2.3「结果分析」为一节「结果与分析」
   两节本是同一论证的两半：报数 + 归因。"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_merge52"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

# 1) 标题合并
OLD1 = "\\subsection{总体对比结果}"
NEW1 = "\\subsection{结果与分析}"
if s.count(OLD1) != 1:
    print("标题锚点 =", s.count(OLD1)); sys.exit(1)
s = s.replace(OLD1, NEW1, 1)

# 2) 删除「结果分析」小节标题行
OLD2 = "\n\\subsection{结果分析}\n"
if s.count(OLD2) != 1:
    print("小节锚点 =", s.count(OLD2)); sys.exit(1)
s = s.replace(OLD2, "\n", 1)

# 3) 删除图 5-3 的 figure 环境
OLD3 = """\\begin{figure}[htbp]
  \\centering
  \\includegraphics[width=0.96\\textwidth]{figures/fig-method-compare.png}
  \\caption{十一种方法的综合得分、$F_1$ 与 AUC(late) 对比（灰：传统统计与距离方法；橙：深度自编码器；红：本文方法）}
  \\label{fig:method-compare}
\\end{figure}

"""
if s.count(OLD3) != 1:
    print("figure 锚点 =", s.count(OLD3)); sys.exit(1)
s = s.replace(OLD3, "", 1)

# 4) 引导句改为指向表格，保留其后有价值的分析
OLD4 = ("图~\\ref{fig:method-compare} 以三个面板的分组条形呈现同一结果，三个面板依次对应综合得分、"
        "$F_1$ 与 AUC(late)，颜色区分方法族。三项指标的排序在各方法间基本一致，差别在于幅度：")
NEW4 = ("表~\\ref{tab:method-compare} 中三项指标的排序在各方法间基本一致，差别在于幅度：")
if s.count(OLD4) != 1:
    print("引导句锚点 =", s.count(OLD4)); sys.exit(1)
s = s.replace(OLD4, NEW4, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已合并 5.2.2/5.2.3 并删除图 5-3")
print("fig:method-compare 残留:", s.count("fig:method-compare"))
print("fig:threshold-tradeoff 次数:", s.count("fig:threshold-tradeoff"))
