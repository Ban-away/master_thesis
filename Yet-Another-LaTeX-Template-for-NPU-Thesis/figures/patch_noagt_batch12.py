# -*- coding: utf-8 -*-
"""批次12：末句再收紧一行，收束第3章末页"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt12"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """本章的证据结构为一处损失、一次响应与一个稳定性检验，分别给出必要性的量级、机制是否按设计工作、是否引入新的过拟合风险，三者互补。多工况下的基准漂移、与典型方法的对比、跨数据集泛化与能力边界，见第~4~章与第~5~章。"""

NEW = """本章的证据结构为一处损失、一次响应与一个稳定性检验，分别给出必要性的量级、机制是否按设计工作、是否引入新的过拟合风险，三者互补；更宽工况下的表现见第~4~章与第~5~章。"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次12 完成")
