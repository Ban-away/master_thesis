# -*- coding: utf-8 -*-
"""通读审计后的批量修正：FiLM 层数 / 参数规模 / AUC 口径 / 层次数 / 脉络表述 / 表列数 / C-MAPSS 工况表述。"""
import io
import os
import shutil

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

ORIG = s

# (旧串, 新串, 说明)
PATCHES = []

# ---------- A1. FiLM 实际为单个线性层（代码 nn.Linear(cond_dim, lat*2)） ----------
PATCHES.append((
    "标准化后的工况向量经一个两层线性网络嵌入为条件表示",
    "标准化后的工况向量经一个线性层嵌入为条件表示",
    "L1340 两层->单层",
))

PATCHES.append((
    "工况向量 $c$ 经两层线性嵌入生成缩放参数 $\\gamma$ 与平移参数 $\\delta$",
    "工况向量 $c$ 经线性嵌入生成缩放参数 $\\gamma$ 与平移参数 $\\delta$",
    "L1365 图注两层->单层",
))

PATCHES.append((
    "调制网络含两层嵌入，总参数为数千量级，其中直接作用于隐变量的缩放与平移参数为 $10L$（$L=64$ 时 640 个）",
    "调制网络为单个线性层，直接作用于隐变量的缩放与平移参数为 $10L$（$L=64$ 时 640 个）",
    "L1438 两层+数千->单层+640",
))

# ---------- A2. 参数规模：640 而非数千 ----------
PATCHES.append((
    "调制网络仅数千参数，相对骨干可忽略",
    "调制网络仅 640 个参数，相对骨干可忽略",
    "L1416 数千->640",
))

PATCHES.append((
    "数千个调制网络参数换得 0.070 的综合得分提升",
    "640 个调制网络参数换得 0.070 的综合得分提升",
    "L1442 数千->640",
))

# ---------- B. 0.974 / 0.524 是 AUC，不是综合得分 ----------
PATCHES.append((
    "训练时传感器与工况按同循环配对生成，综合得分可达 0.974 量级；若两者分别独立生成导致配对失配，综合得分骤降至 0.524，接近随机水平",
    "训练时传感器与工况按同循环配对生成，晚段 AUC 可达 0.974 量级；若两者分别独立生成导致配对失配，晚段 AUC 骤降至 0.524，接近随机水平",
    "L728 AUC口径",
))

PATCHES.append((
    "若在数据生成流程中传感数据与工况数据分别产生、两者的对应关系发生错位，综合得分由 0.974 降至 0.524，接近随机水平",
    "若在数据生成流程中传感数据与工况数据分别产生、两者的对应关系发生错位，晚段 AUC 由 0.974 降至 0.524，接近随机水平",
    "L1398 AUC口径",
))

PATCHES.append((
    "仅保留平移支路降至 0.833，配对失配降至 0.524，均明显低于完整配置",
    "仅保留平移支路降至 0.833，配对失配则使晚段 AUC 降至 0.524，均明显低于完整配置",
    "L1470 AUC口径",
))

# ---------- C. 第 3 章层次数：四层 ----------
PATCHES.append((
    "本节把第~3.1~节的四项设计需求组织为一个三层结构：骨干编码层将窗口映射为通道级表征，条件化重构层将表征映射到变分隐空间并按工况实施调制，检测决策层将重构误差聚合为窗口级分数并给出告警。三层以可微方式串联",
    "本节把第~3.1~节的四项设计需求组织为一个四层结构：输入改造层以训练集全局统计的标准化替换逐窗实例归一化，保留退化所依赖的水平漂移；骨干编码层将窗口映射为通道级表征；条件化重构层将表征映射到变分隐空间并按工况实施调制；检测决策层将重构误差聚合为窗口级分数并给出告警。四层以可微方式串联",
    "L1022 三层->四层",
))

# ---------- D. 第 1 章脉络数与表分类数 ----------
PATCHES.append((
    "上述五条脉络中统计与传统机器学习分列为两类，共六类，按基准构造方式整理如表~\\ref{tab:related-compare}。",
    "上述五条脉络中的统计与传统机器学习一条，在表~\\ref{tab:related-compare} 中按判据形态分列为统计方法与传统机器学习两类，故表中为六类；其余四条脉络各对应一类，按基准构造方式整理如下。",
    "L352 五条与六类口径",
))

# ---------- E. 方法名缩写 FiLM ----------
PATCHES.append((
    "Chronos-FRD（Chronos-Film Reconstruction Detector）",
    "Chronos-FRD（Chronos-FiLM Reconstruction Detector）",
    "L374 Film->FiLM",
))

# ---------- F. 表 5-9 列格式多一列 ----------
PATCHES.append((
    "\\caption{与典型检测方法的性能对比}\n    \\label{tab:method-compare}\n    \\begin{tabular}{lccccc}",
    "\\caption{与典型检测方法的性能对比}\n    \\label{tab:method-compare}\n    \\begin{tabular}{lcccc}",
    "表5-9 列数 6->5",
))

for old, new, note in PATCHES:
    n = s.count(old)
    if n != 1:
        raise SystemExit("[失败] %s 命中 %d 次（应为 1）：%s" % (note, n, old[:46]))
    s = s.replace(old, new, 1)
    print("[OK] %s" % note)

if s == ORIG:
    raise SystemExit("没有任何修改")

shutil.copyfile(TEX, TEX + ".bak_audit2")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("\n已写回，备份 .bak_audit2")
