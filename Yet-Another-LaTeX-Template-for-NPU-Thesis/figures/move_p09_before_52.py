# -*- coding: utf-8 -*-
"""把「阈值分位 × 聚合方式」判据段与图从 5.2.3 移到 5.2 节之前（评测协议收尾处），
使顺序变为「先定判据，再比方法。"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_p09move"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD_LEAD = "判定效果不止取决于阈值分位，也取决于窗口分数的聚合方式。图~\\ref{fig:threshold-joint} 在六档分位与四种聚合方式上交叉评估："
NEW_LEAD = "阈值分位与窗口分数的聚合方式共同决定判定效果，两者都须在评测协议中先行确定。图~\\ref{fig:threshold-joint} 在六档分位（$P_{85}$ 至 $P_{99}$）与四种聚合方式上交叉评估："

BLOCK_START = "判定效果不止取决于阈值分位"
BLOCK_END = "  \\label{fig:threshold-joint}\n\\end{figure}\n\n"

i0 = s.find(BLOCK_START)
i1 = s.find(BLOCK_END, i0)
if i0 < 0 or i1 < 0:
    print("未定位到块"); sys.exit(1)
i1 += len(BLOCK_END)
BLOCK = s[i0:i1]

if BLOCK.count("label{fig:threshold-joint}") != 1:
    print("块内含标签次数异常"); sys.exit(1)

# 先删块（连同其后的空行已在 BLOCK_END 内）
s = s[:i0] + s[i1:]

# 块内改引导句
BLOCK2 = BLOCK.replace(OLD_LEAD, NEW_LEAD, 1)
if BLOCK2 == BLOCK:
    print("引导句未替换"); sys.exit(1)

# 插到 5.2 节之前
ANCHOR = "\\section{与典型检测方法的对比分析}"
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)

s = s.replace(ANCHOR, BLOCK2 + ANCHOR, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已移动 fig:threshold-joint 到 5.2 节之前")
print("标签次数:", s.count("label{fig:threshold-joint}"))
