# -*- coding: utf-8 -*-
"""修正 1.2.2 中“当前燃机数据平台”重复"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt9"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = """从工程侧看，统计类方法仍是当前燃机数据平台的主力。当前燃机数据平台已部署的清洗与检测算法，以基于标准差与四分位距的统计准则、DBSCAN 密度聚类、Hampel 滤波与分位数回归包络线为主，缺失值处理按空缺率分层"""
NEW = """从工程侧看，统计类方法仍是燃机数据平台的主力：已部署的清洗与检测算法以基于标准差与四分位距的统计准则、DBSCAN 密度聚类、Hampel 滤波与分位数回归包络线为主，缺失值处理按空缺率分层"""

if s.count(OLD) != 1:
    print("[ABORT] 锚点计数 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已修正")
