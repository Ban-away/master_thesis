# -*- coding: utf-8 -*-
"""修正 2.5.2 工况向量可获取性的表述：高度/马赫数属飞行状态，非机组运行状态"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt7"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """四者均可从机组运行状态直接量取，不依赖事后整定的分档规则。"""
NEW = """四者均可随运行过程同步记录，不依赖事后整定的分档规则。"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已修正")
