# -*- coding: utf-8 -*-
"""第三轮：消除同句内「综合得分」重复。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

FIX = [
    ("；在涵盖统计方法、传统机器学习与深度自编码的十种非基座基线中综合得分最高，最强基线为 0.696。",
     "；在涵盖统计方法、传统机器学习与深度自编码的十种非基座基线中，最强基线为 0.696。"),
    ("，在包含统计方法、传统机器学习方法与深度学习方法的十种基线中综合得分最高；",
     "，高于包含统计方法、传统机器学习方法与深度学习方法的十种基线；"),
]

bad = 0
for a, b in FIX:
    n = s.count(a)
    print(("unique" if n == 1 else "hits=%d" % n) + "  " + a[:28])
    if n != 1:
        bad += 1
    else:
        s = s.replace(a, b)

if bad:
    print("未写盘")
else:
    io.open(P, "w", encoding="utf-8").write(s)
    print("OK")
