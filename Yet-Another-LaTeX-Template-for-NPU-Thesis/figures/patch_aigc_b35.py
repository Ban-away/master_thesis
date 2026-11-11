# -*- coding: utf-8 -*-
# 第35批：中文摘要首段重写
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_aigc35"

PAIRS = [
    (r"""    燃气轮机在高温、高压、高转速条件下长期运行，关键部件的性能随运行时间累积而缓慢劣化。这类退化表现为传感通道的水平漂移，早期征兆微弱；健康基准本身又随工况显著变化。工程现场通常只有健康数据，缺少异常标注。本文因此以预训练时序大模型为基础，提出 Chronos-FRD 检测框架，回答两个问题：预训练先验怎样转化为检测能力，重构基准又怎样随工况变化。""",
     r"""    燃气轮机在高温、高压、高转速条件下长期运行，关键部件性能随运行时间累积而缓慢劣化，表现为传感通道的水平漂移，早期征兆微弱，健康基准本身又随工况显著变化。工程现场通常只有健康数据、缺少异常标注。本文以预训练时序大模型为基础提出 Chronos-FRD 检测框架，回答预训练先验怎样转化为检测能力、重构基准又怎样随工况变化这两个问题。"""),
]

src = io.open(TEX, encoding="utf-8").read()

bad = [(i, src.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if src.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)

shutil.copyfile(TEX, BAK)
print("已备份 ->", BAK)

for i, (o, n) in enumerate(PAIRS, 1):
    src = src.replace(o, n)

io.open(TEX, "w", encoding="utf-8", newline="").write(src)
print("OK：%d 段完成" % len(PAIRS))
