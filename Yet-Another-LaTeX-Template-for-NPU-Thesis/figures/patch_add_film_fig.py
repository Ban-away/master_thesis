# -*- coding: utf-8 -*-
"""在第 4.2.2 节插入工况条件化调制结构图。"""
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
TEX = TEX.replace("NPU-Thesis", "NPU-Thesis")

with open(TEX, "r", encoding="utf-8") as f:
    s = f.read()

OLD = "缩放支路以 $1+\\gamma$ 的形式实现：当工况变化使 $\\gamma$ 偏离零时，隐变量各维的幅度被缩放，对应重构基准的尺度调节；当 $\\gamma=0$ 时缩放退化为恒等，不改变隐变量。平移支路以 $\\delta$ 直接叠加，对应重构基准的水平调节。同一工况向量同时生成缩放与平移参数，两支路相互配套，保证调制的一致性。"

NEW = OLD + """

图~\\ref{fig:film-structure} 给出调制在框架中的位置与数据流向：工况支路与隐变量支路在解码前汇合，工况不进入时序编码器，调制只改变隐变量的尺度与水平。

\\begin{figure}[htbp]
  \\centering
  \\includegraphics[width=\\textwidth]{figures/fig-film-structure.png}
  \\caption{工况条件化调制的双支路结构与数据流向（工况向量 $c$ 经两层线性嵌入生成缩放参数 $\\gamma$ 与平移参数 $\\delta$，作用于重参数化之后的隐变量 $z$；调制参数共 $10L=640$ 个，$L=64$）}
  \\label{fig:film-structure}
\\end{figure}"""

cnt = s.count(OLD)
if cnt != 1:
    print("!! 锚点出现 %d 次" % cnt)
    sys.exit(1)

s = s.replace(OLD, NEW)

with open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已插入 fig:film-structure")
