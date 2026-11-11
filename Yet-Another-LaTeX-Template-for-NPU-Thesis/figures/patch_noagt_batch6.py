# -*- coding: utf-8 -*-
"""表 2-3 表头「实测得分」易被误读为实测数据，改为「本文得分」"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt6"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = r"范式 & 代表模型 & 优化目标 & 表征侧重 & 判据匹配 & 实测得分 \\"
NEW = r"范式 & 代表模型 & 优化目标 & 表征侧重 & 判据匹配 & 本文得分 \\"

if s.count(OLD) != 1:
    print("[ABORT] 表头锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("表头已改")
