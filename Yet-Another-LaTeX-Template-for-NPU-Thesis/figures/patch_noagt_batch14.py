# -*- coding: utf-8 -*-
"""批次14：修正 2.6 导语的同族关系引用错位（应指向 2.2 数据特性，而非 5.5.4 的同族泛化）"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt14"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """两类数据均由燃气涡轮动力装置产生，与燃机共享“量测随工况变化、退化以水平漂移累积”的结构，这一同族关系在第~5.5.4~节展开。"""
NEW = """两类数据均由燃气涡轮动力装置产生，其“量测随工况变化、退化以水平漂移累积”的结构与燃机一致，第~2.2~节所述的数据特性由此在实验上得到对应；这一对应能延伸到多远，在第~5.5.4~节按泛化范围另行界定。"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次14 完成")
