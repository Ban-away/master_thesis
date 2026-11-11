# -*- coding: utf-8 -*-
"""第二批修正：消融表注口径、C-MAPSS 工况表述、表 3-1 晚段指标标注。"""
import io
import shutil

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

PATCHES = []

# ---------- 表 5-10 消融：补足两种基准口径 ----------
PATCHES.append((
    "{\\footnotesize $^{\\dagger}$ 五个随机种子的均值与标准差；$^{\\ddagger}$ 单次运行，未作显著性检验。}",
    "{\\footnotesize $^{\\dagger}$ 五个随机种子的均值与标准差，变化量相对同口径的五种子基准 0.886 计算；$^{\\ddagger}$ 单次运行，未作显著性检验，变化量相对单批运行的 C0 基准 0.901 计算。两类基准不混用。}",
    "表5-10 表注补口径",
))

# ---------- 表 3-1：0.856~0.968 是晚段 AUC ----------
PATCHES.append((
    "预训练范式失配 & 掩码重构骨干 AUC 0.856 至 0.968",
    "预训练范式失配 & 掩码重构骨干 AUC(late) 0.856 至 0.968",
    "表3-1 标注晚段",
))

# ---------- C-MAPSS：实际有 5 个运行区间，但跨区间窗口比例为 0 ----------
PATCHES.append((
    "原因是 C-MAPSS 各发动机在单一工况序列下运行，工况维度不提供跨工况判别信息，条件化机制没有可学习的调制结构。",
    "原因是 C-MAPSS 的工况在时间上不跨越运行区间，实测跨区间窗口比例为零，工况维度在给定子集内不提供判别信息，条件化机制没有可学习的调制结构。",
    "5.5.3 C-MAPSS 工况表述",
))

PATCHES.append((
    "第二类是工况维度不含判别信息：单工况序列下条件化机制没有可学习的调制结构，去除调制后综合得分反而略升。",
    "第二类是工况维度不含判别信息：工况不随寿命跨越运行区间时，条件化机制没有可学习的调制结构，去除调制后综合得分反而略升。",
    "5.7 适用条件表述",
))

for old, new, note in PATCHES:
    n = s.count(old)
    if n != 1:
        raise SystemExit("[失败] %s 命中 %d 次：%s" % (note, n, old[:46]))
    s = s.replace(old, new, 1)
    print("[OK] %s" % note)

shutil.copyfile(TEX, TEX + ".bak_audit2")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("\n已写回")
