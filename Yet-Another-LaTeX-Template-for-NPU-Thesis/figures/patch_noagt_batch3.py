# -*- coding: utf-8 -*-
"""批次3：移除实践单位数据依赖 —— 2.5 工况向量表述 + 2.6 数据集结构"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt3"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

R = []

# 2.5.2：工况向量表述与实际用法一致，去掉“真实平台可测”的说法
R.append((
"""工况向量取自真实平台可测的四个运行参数，即功率、转速、燃调阀开度与进气温度，对应 N-CMAPSS 数据集中可作为工况变量的量。""",
"""工况向量取 N-CMAPSS 的高度、马赫数、油门杆角度与进口总温四量，分别对应环境状态、飞行速度、功率指令与进气热状态，四者均可从机组运行状态直接量取，不依赖事后整定的分档规则。"""
))

# 2.6 节导语：三类 → 两类，并说明与燃机的同族关系
R.append((
"""本节说明本文实验所用的三类数据：作为方法研发主战场的 N-CMAPSS 公开数据集、作为迁移性对照的 C-MAPSS 数据集，以及 AGT-7B 燃机发电机组的实测运行数据。三类数据分别承担训练验证、对照测试与案例验证的角色，其划分与窗口构造方式在本节统一给出。""",
"""本节说明本文实验所用的两类公开数据：作为方法研发主战场的 N-CMAPSS 数据集与作为迁移性对照的 C-MAPSS 数据集。前者承担训练与验证，后者承担跨数据集对照，其划分与窗口构造方式在本节统一给出。两类数据均由燃气涡轮动力装置产生，与燃机共享“量测随工况变化、退化以水平漂移累积”的结构，这一同族关系在第~5.5.4~节展开。"""
))

# 删除 2.6.4「真实平台数据说明」整节（标题、正文、通道表、解释段）
OLD_BLOCK_START = "\\subsection{真实平台数据说明}"
OLD_BLOCK_END = "三类数据的用途汇总于表~\\ref{tab:datasets}。"
i = s.find(OLD_BLOCK_START)
j = s.find(OLD_BLOCK_END)
if i < 0 or j < 0 or j < i:
    print("[ABORT] 2.6.4 块定位失败", i, j); sys.exit(1)
s = s[:i] + s[j:]

# 用途表：两类
R.append((
"""三类数据的用途汇总于表~\\ref{tab:datasets}。""",
"""两类数据的用途汇总于表~\\ref{tab:datasets}。"""
))

R.append((
"""    \\caption{N-CMAPSS、C-MAPSS 与真实平台数据的用途}""",
"""    \\caption{N-CMAPSS 与 C-MAPSS 两类数据的用途}"""
))

# 用途表删 AGT 行
R.append((
"""        AGT-7B 机组 & 现场实测 & 模拟量 506 路（有效约 90--100），稳态为主 & 适用性案例验证 \\\\
""",
""""""
))

# 第2章小结
R.append((
"""第~2.6~节确定了 N-CMAPSS、C-MAPSS 与真实平台数据三类实验数据""",
"""第~2.6~节确定了 N-CMAPSS 主数据集与 C-MAPSS 对照数据集两类实验数据"""
))

for old, new in R:
    if s.count(old) != 1:
        print("[ABORT] 锚点计数 = %d : %s" % (s.count(old), old[:50]))
        sys.exit(1)
    s = s.replace(old, new, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次3 完成，替换 %d 处，删除 2.6.4 整节" % len(R))
print("AGT 残留:", s.count("AGT"))
print("tab:real-channels 残留:", s.count("tab:real-channels"))
