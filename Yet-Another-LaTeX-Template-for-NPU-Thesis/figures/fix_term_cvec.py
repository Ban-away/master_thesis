# -*- coding: utf-8 -*-
"""术语收敛：本文方法语境统一用"工况向量"，并在 2.5.1 给出与通用"条件向量"的衔接。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

PAIRS = [
    (
        "本文以飞行高度、马赫数、油门解析角与风扇进口总温四个工况变量构成条件向量",
        "本文以飞行高度、马赫数、油门解析角与风扇进口总温四个工况变量构成工况向量",
    ),
    (
        "工况变量经线性映射嵌入为条件向量，以特征线性调制方式作用于变分隐空间",
        "工况变量经线性映射嵌入为工况向量，以特征线性调制方式作用于变分隐空间",
    ),
    (
        "对多工况燃机检测而言，条件化调制是工况条件化的具体实现：",
        "对多工况燃机检测而言，条件化调制是工况条件化的具体实现，本文把由工况变量构成的条件向量称为工况向量：",
    ),
]

for a, b in PAIRS:
    c = s.count(a)
    print("hits=", c, "|", a[:24])
    if c != 1:
        raise SystemExit("命中数不为 1，中止")
    s = s.replace(a, b)

io.open(P, "w", encoding="utf-8").write(s)
print("OK")
