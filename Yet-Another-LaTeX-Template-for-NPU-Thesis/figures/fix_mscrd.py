# -*- coding: utf-8 -*-
"""依据摘要/出版商页面，修正 zhang2019madgan 名实不符（实为 MSCRED），并强化两处描述。"""
import io, re

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = BASE + r"\yanputhesis-sample.tex"
BIB = BASE + r"\reference.bib"

# ---------- 1) tex ----------
s = io.open(TEX, encoding="utf-8").read()
FIX = [
    # MSCRED：DOI 10.1609/aaai.v33i01.33011409 对应 "A Deep Neural Network for Unsupervised
    # Anomaly Detection and Diagnosis in Multivariate Time Series Data"（Zhang Chuxu 等），
    # 即 MSCRED（多尺度卷积循环编解码），并非 GAN 结构；原稿称 "MAD-GAN 以生成对抗结构" 属名实不符
    (r"MAD-GAN 以生成对抗结构同时完成检测与诊断\cite{zhang2019madgan}",
     r"MSCRED 以多尺度签名矩阵刻画系统状态，用卷积编码器编码测点间的相关性、以注意力卷积长短期记忆网络捕捉时间模式，再重构签名矩阵并以残差完成检测与诊断\cite{zhang2019mscrd}"),
    # Paparrizos 指南（WSDM 2026 tutorial）：其明确结论是多数检测器难以稳定优于随机选择
    (r"；Paparrizos 等则对时序异常检测做了系统性的梳理\cite{paparrizos2026guide}。",
     r"；Paparrizos 等的系统梳理进一步指出，不少检测算法在统一基准下甚至难以稳定优于随机选择\cite{paparrizos2026guide}。"),
    # IMAD-DS：Zenodo 页面明确其偏移由缩放设备上的负载/转速与背景噪声构成，源域—目标域划分
    (r"公开数据中已有专门针对域偏移条件构建的工业检测基准\cite{augusti2024imad}，但公开基准的工况结构与本文真实平台的连续工况迁移并不相同。",
     r"公开数据中已有专门针对域偏移条件构建的工业检测基准\cite{augusti2024imad}，但其偏移由缩放设备上的负载、转速变化与背景噪声构成，并按源域与目标域划分为离散的两类，与本文真实平台的连续工况迁移并不相同。"),
]
bad = 0
for a, b in FIX:
    n = s.count(a)
    print(("unique" if n == 1 else "hits=%d" % n) + " :: " + a[:36])
    if n != 1:
        bad += 1
    else:
        s = s.replace(a, b)
if bad:
    print("tex 有失败锚点，未写盘")
else:
    io.open(TEX, "w", encoding="utf-8").write(s)
    print("tex OK 3 处")

# ---------- 2) bib：改 key 与正文一致 ----------
b = io.open(BIB, encoding="utf-8").read()
n = b.count("{zhang2019madgan,")
print("bib key hits=%d" % n)
if n == 1:
    b = b.replace("{zhang2019madgan,", "{zhang2019mscrd,")
    io.open(BIB, "w", encoding="utf-8").write(b)
    print("bib key 已改为 zhang2019mscrd")
else:
    print("bib key 未改")

# ---------- 3) 全库花括号平衡 ----------
bal = 0
for i, line in enumerate(io.open(BIB, encoding="utf-8").read().split("\n"), 1):
    bal += line.count("{") - line.count("}")
print("花括号平衡=%d" % bal)
