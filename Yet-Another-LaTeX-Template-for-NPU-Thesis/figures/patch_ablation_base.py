# -*- coding: utf-8 -*-
# 修正图 5-4 正文描述：损失的基准是两套口径，不是完整配置
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ablbase"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = "右面板给出各组件移除后相对完整配置的得分损失，灰色为差异未达显著的两项。"
NEW = "右面板给出各组件移除后的得分损失，前两项以单批 C0 的 0.901 为基准、后两项以五种子均值 0.886 为基准，灰色为差异未达显著的两项。"

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("OK: 图 5-4 正文描述已对齐两套基准")
