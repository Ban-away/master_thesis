# -*- coding: utf-8 -*-
# 第六批：修正数据范围与训练窗口口径不一致。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
PAIRS = [
    (
        r"本文的实验只涉及 FD001 与 FD004，二者分别位于“单工况单故障”与“多工况多故障”两个极端。如此选择的用意在于：方法若在单工况下失效而在多工况下有效，或反之，性能变化便来自工况结构而非数据规模。第~5.5.3~节的对照显示两者表现相近，在这两个子集上起决定作用的是训练样本量，不是工况数。",
        r"方法研发的主对照取 FD001 与 FD004，分别位于“单工况单故障”与“多工况多故障”两个极端；跨数据集验证同时报告 FD002 与 FD003，避免仅凭两个端点推断工况复杂度的影响。如此选择的用意在于：方法若在单工况下失效而在多工况下有效，或反之，性能变化便来自工况结构而非数据规模。第~5.5.3~节的对照显示两者表现相近，在这两个子集上起决定作用的是训练样本量，不是工况数。"
    ),
    (
        r"本文与深度基线使用同一划分与同一训练预算，训练窗口为 41956 个；基线旧版仅用 5000 个窗口、100 轮，两者不可直接比较。",
        r"本文与深度基线使用同一划分与同一训练预算，C0 主配置训练窗口为 1715 个；基线旧版仅用 5000 个窗口、100 轮，两者不可直接比较。"
    ),
]
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_consistency_b6")
for old, new in PAIRS:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处完成" % len(PAIRS))
