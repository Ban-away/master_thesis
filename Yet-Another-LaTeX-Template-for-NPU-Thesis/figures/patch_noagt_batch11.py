# -*- coding: utf-8 -*-
"""批次11：进一步收紧第3章小结末段，消除章末孤页"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt11"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """本章的证据结构可概括为一处损失、一次响应与一个稳定性检验：损失给出必要性的量级，响应给出机制是否按设计工作，稳定性检验给出是否引入新的过拟合风险，三者互补，缺一项都不足以支撑“该组件必要”的判断。框架本身亦无窗口间的状态依赖：标准化只用训练集固化的统计量，重构与评分只在窗口内部完成，可逐窗在线执行而不必缓存历史量测；训练开销主要由骨干微调决定，检测头与调制网络参数占比很小，部署时对算力与存储的要求因此较为平缓。多工况下的基准漂移、与典型方法的系统对比、跨数据集泛化与能力边界分析，分别在第~4~章与第~5~章展开。"""

NEW = """本章的证据结构为一处损失、一次响应与一个稳定性检验，分别给出必要性的量级、机制是否按设计工作、是否引入新的过拟合风险，三者互补。多工况下的基准漂移、与典型方法的对比、跨数据集泛化与能力边界，见第~4~章与第~5~章。"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次11 完成")
