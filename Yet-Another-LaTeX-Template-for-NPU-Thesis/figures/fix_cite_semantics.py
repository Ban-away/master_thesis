# -*- coding: utf-8 -*-
"""修正 4 处引用描述与文献实际内容不符的问题（依据 bib title 核对）。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

FIX = [
    # A ruff2021 论点方向写反：该文主张 shallow 与 deep 共享评分函数，差异来自表征获取方式
    (r"而把浅层判据与深层判据放在同一框架下比较的统一评述则指出，两类方法的分野更多来自判据构造方式而非表征能力\cite{ruff2021}。",
     r"而把浅层判据与深层判据放在同一框架下比较的统一评述则指出，两者的评分函数可以共享，分野主要来自表征的获取方式\cite{ruff2021}。"),
    # B park2018 实为「机器人辅助喂食」场景的 LSTM-VAE，不宣写「以重构概率替代重构误差」
    (r"Park 等把同类结构用于机器人辅助场景中的多模态异常检测，并以重构概率作为判据\cite{park2018}。",
     r"Park 等把长短期记忆网络与变分自编码器结合，用于机器人辅助喂食场景的多模态异常检测\cite{park2018}。"),
    # C yan2019combustor 题名为「准确、可靠的燃烧室异常检测」，无「工况波动干扰」之论
    (r"Yan 与 Yu 针对燃机燃烧室的异常检测给出了深度学习方案，并强调了工况波动对判据的干扰\cite{yan2019combustor}",
     r"Yan 与 Yu 针对燃机燃烧室提出了以深度学习为核心的异常检测方案，并把准确性与可靠性作为设计目标\cite{yan2019combustor}"),
    # D paparrizos2026guide 题名仅为指南，不应编造「三个层面」的具体枚举
    (r"Paparrizos 等的实践指南则从数据划分、指标定义与基线选择三个层面给出了可操作的规范\cite{paparrizos2026guide}",
     r"Paparrizos 等则在系统性指南中对时序异常检测的完整流程做了梳理\cite{paparrizos2026guide}"),
]

bad = 0
for a, b in FIX:
    n = s.count(a)
    print(("unique" if n == 1 else f"hits={n}") + " :: " + a[:40])
    if n != 1:
        bad += 1
        continue
    s = s.replace(a, b)

if bad == 0:
    io.open(P, "w", encoding="utf-8").write(s)
    print("OK 4 处引用描述已校正")
else:
    print("有失败锚点，未写盘")
