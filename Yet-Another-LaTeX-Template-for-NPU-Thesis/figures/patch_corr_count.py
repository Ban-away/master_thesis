# -*- coding: utf-8 -*-
"""修正通道相关对数：除三对 r>=0.999 之外，0.95<r<0.999 实为 19 对"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_corr19"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """其中 P15 与 P21、Ps30 与 P40、T30 与 Nc 三对的 $r$ 均不低于 0.999，另有 22 对超过 0.95。"""
NEW = """其中 P15 与 P21、Ps30 与 P40、T30 与 Nc 三对的 $r$ 均不低于 0.999，另有 19 对在 0.95 至 0.999 之间。"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已修正 22 -> 19")
