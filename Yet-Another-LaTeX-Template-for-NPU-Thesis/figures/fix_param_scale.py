# -*- coding: utf-8 -*-
"""统一调制参数量口径：调制网络总参数（数千，含两层嵌入） vs FiLM 参数（10L=640）。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

PAIRS = [
    (
        "参数量为 $O(L)$，在隐空间维度 64 时仅数千参数，相对骨干编码器约一亿参数的规模可以忽略。",
        "调制网络的总参数为数千量级（含两层嵌入），其中直接作用于隐变量的缩放与平移参数为 $10L$，在 $L=64$ 时为 640 个，相对骨干编码器约一亿参数的规模可以忽略。",
    ),
    (
        "约数千个调制参数换得 0.070 的综合得分提升",
        "数千量级的调制网络参数换得 0.070 的综合得分提升",
    ),
]

n = 0
for a, b in PAIRS:
    c = s.count(a)
    print("hits=", c, "|", a[:30])
    if c != 1:
        raise SystemExit("命中数不为 1，中止")
    s = s.replace(a, b)
    n += 1

io.open(P, "w", encoding="utf-8").write(s)
print("OK replaced", n)
