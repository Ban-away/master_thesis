# -*- coding: utf-8 -*-
"""第二轮微调：分组逻辑与动词规范化。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

FIX = [
    ("一组在自编码骨架上做文章：", "一组改造自编码骨架："),
    ("另一组把状态表示做多尺度化：", "另一组把状态表示推广到多尺度："),
    ("；MOMENT 另辟一路，改以掩码重构为预训练目标，构建了面向通用时序分析的开放模型族",
     "。MOMENT 的差别更靠前一层，它以掩码重构为预训练目标，构建了面向通用时序分析的开放模型族"),
]

bad = 0
for a, b in FIX:
    n = s.count(a)
    print(("unique" if n == 1 else "hits=%d" % n) + "  " + a[:30])
    if n != 1:
        bad += 1
    else:
        s = s.replace(a, b)

if bad:
    print("未写盘")
else:
    io.open(P, "w", encoding="utf-8").write(s)
    print("OK")
