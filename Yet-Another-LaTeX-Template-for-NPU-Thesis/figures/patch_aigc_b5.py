# -*- coding: utf-8 -*-
"""AIGC 降率 第 5 批：摘要（中英）与绪论瓶颈段。"""
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_aigc5"

PAIRS = [
# L210 中文摘要
("    燃气轮机长期运行于高温、高压、高转速环境，关键部件性能随运行时间累积而缓慢劣化。渐变退化以传感通道水平漂移为特征、早期征兆微弱，且健康基准随工况显著变化；工程现场通常只有健康数据，没有异常标注。本文以预训练时序大模型为基础，提出 Chronos-FRD 检测框架，围绕两个问题展开：预训练先验如何转化为检测能力，重构基准如何随工况变化。",
 "    燃气轮机在高温、高压、高转速条件下长期运行，关键部件的性能随运行时间累积而缓慢劣化。这类退化表现为传感通道的水平漂移，早期征兆微弱；健康基准本身又随工况显著变化。工程现场通常只有健康数据，缺少异常标注。本文因此以预训练时序大模型为基础，提出 Chronos-FRD 检测框架，回答两个问题：预训练先验怎样转化为检测能力，重构基准又怎样随工况变化。"),

# L221 英文摘要
("    \\noindent Gas turbines work in high-temperature, high-pressure and high-speed environments, and key components degrade gradually over time. Degradation appears as slow channel-level drift with weak early signatures, and baselines vary across conditions; only healthy, unlabelled data exist in practice. This thesis proposes Chronos-FRD, built on pretrained time-series foundation models, to answer two questions: how the pretrained prior becomes detection capability, and how the reconstruction baseline follows operating conditions.",
 "    \\noindent Gas turbines run for long periods under high temperature, high pressure and high speed, and the performance of key components degrades slowly as operating time accumulates. The degradation shows up as a horizontal drift of sensing channels with faint early signatures, while the healthy baseline itself shifts markedly with operating conditions. In practice only healthy data are available, with no anomaly labels. This thesis therefore builds on pretrained time-series foundation models and proposes the Chronos-FRD detection framework, addressing two questions: how the pretrained prior is turned into detection capability, and how the reconstruction baseline follows the operating conditions."),

# L214 摘要结果
("四项消融给出明确排序：恢复实例归一化下降 0.177、去除工况调制下降 0.070，二者构成性能的主要来源；",
 "四项消融的排序很明确：恢复实例归一化下降 0.177、去除工况调制下降 0.070，性能的主要来源在这两项；"),
("全解冻微调（晚段 AUC 0.986）显著优于冻结（0.887）与随机初始化（0.890），说明先验必须“选对范式、放开适配”才能转化为能力。",
 "全解冻微调（晚段 AUC 0.986）明显优于冻结（0.887）与随机初始化（0.890）：先验要转化为能力，既须选对范式，也须放开适配。"),
("由此刻画出三项部署条件：健康段样本量须达千窗量级、工况维度须覆盖实际运行区间、目标退化在分数尺度上须高于域偏移与噪声之和。向 C-MAPSS 的迁移未出现机制性失效，得分差异来自训练规模与子集复杂度，表明能力边界由数据条件刻画而非由机型划定。",
 "部署条件由此可刻画为三条：健康段样本量须达千窗量级、工况维度须覆盖实际运行区间、目标退化在分数尺度上须高于域偏移与噪声之和。向 C-MAPSS 的迁移未出现机制性失效，得分差异来自训练规模与子集复杂度——能力边界由数据条件刻画，而非由机型划定。"),

# L258 绪论瓶颈
("三代方法的共同瓶颈在于对健康基准的处理方式。燃机的健康基准并非单一静态对象，而是随工况连续变化的一族分布：同一健康部件在不同负荷与环境温度下的量测分布本就不同。以单一基准覆盖全部工况，必然在某些工况下产生系统性偏移，而偏移在异常分数的时间形态上与退化起始几乎不可区分。要突破这一瓶颈，检测方法需要具备按工况重建基准的能力，而不仅仅是在既有基准上调整阈值。",
 "三代方法有一个共同瓶颈：健康基准怎么处理。燃机的健康基准不是单一静态对象，而是随工况连续变化的一族分布——同一健康部件在不同负荷与环境温度下，量测分布本就不同。用单一基准覆盖全部工况，必然在某些工况下产生系统性偏移，而偏移在异常分数的时间形态上与退化起始几乎无法区分。检测方法要突破这一瓶颈，需要具备按工况重建基准的能力，仅在既有基准上调整阈值是不够的。"),

# L326 两条路径
("把基础模型用于异常检测，目前有两条路径。第一条是预测残差路径：用基础模型对当前窗口做零样本或少样本预测，以预测误差作为异常分数。这条路径实现简单，但误差与预测难度耦合，且基础模型的预训练目标是为预测精度而非异常敏感度设计的。第二条是嵌入相似度路径：取基础模型编码器的中间表示，以健康样本的表示分布为参考，用新样本表示偏离参考分布的程度作为异常分数。",
 "基础模型用于异常检测，目前有两条路径。一条是预测残差：用基础模型对当前窗口做零样本或少样本预测，以预测误差作为异常分数。它实现简单，但误差与预测难度耦合，而基础模型的预训练目标是为预测精度而非异常敏感度设计的。另一条是嵌入相似度：取基础模型编码器的中间表示，以健康样本的表示分布为参考，用新样本表示偏离参考分布的程度作为异常分数。"),
("这条路径绕开了预测误差与难度的耦合，但仍需解决表示空间的尺度对齐与工况对齐问题。",
 "这条路径绕开了预测误差与难度的耦合，但表示空间的尺度对齐与工况对齐仍需解决。"),
]

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)

shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：第 5 批 %d 处完成" % len(PAIRS))
