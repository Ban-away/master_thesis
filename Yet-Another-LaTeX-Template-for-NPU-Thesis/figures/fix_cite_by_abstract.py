# -*- coding: utf-8 -*-
"""依据已抓取的摘要（abstracts.json），修正引用描述与原文不符的 5 处。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

FIX = [
    # ① krasnikov2026unsupervised：原文结论是「IForest 不足、AE 更好、TCN-AE 最稳」，
    #    原稿却写成「工程侧偏好可解释判据，与之观察一致」——把结论用反了
    (r"这一分布反映出工程实践对算法可解释性与部署成本的偏好，这与 Krasnikov 等在过程复杂的工业时序上所做真实案例研究的观察一致：工程侧偏好可解释的判据，而复杂工况下的误报主要来自未被建模的运行状态切换\cite{krasnikov2026unsupervised}。这一偏好也暴露出两个问题：",
     r"这一分布反映出工程实践对算法可解释性与部署成本的偏好。但可解释并不等于够用：Krasnikov 等在真实生产设备采集的工业时序上做实证后发现，孤立森林这类经典方法不足以刻画非周期、多尺度的过程变化，自编码器一类模型的表现更稳定，其中时序卷积自编码器最为稳健\cite{krasnikov2026unsupervised}。这一观察也暴露出两个问题："),
    # ② ares2026gnnreview：该综述实际聚焦网络安全与工业控制系统的入侵检测，
    #    不宜写成通用「动态时序上的图神经网络检测」
    (r"Ares-Robledo 等对动态时序上的图神经网络检测做了系统评述\cite{ares2026gnnreview}。",
     r"此外，针对动态关系建模的图神经网络检测也已出现系统综述，其覆盖以网络安全与工业控制系统的入侵检测为主\cite{ares2026gnnreview}。"),
    # ③ kottapalli2025foundation：其分类维度是架构、输出形式、变量支持、规模、训练目标
    (r"Kottapalli 等的综述则从数据与架构两个维度梳理了同类模型的谱系\cite{kottapalli2025foundation}",
     r"Kottapalli 等的综述则按架构设计、输出形式与训练目标等维度梳理了同类模型的谱系\cite{kottapalli2025foundation}"),
    # ④ wadinger2024changepoint：检测的是动力学模式在空间/时间/频谱上的变化，非「统计突变」
    (r"Wadinger 等以在线动态模式分解处理工业数据流的变点检测，把模态演化与统计突变联系起来\cite{wadinger2024changepoint}",
     r"Wadinger 等以带控制的在线动态模式分解处理工业数据流的变点检测，把动力学模式在空间、时间与频谱上的变化同设备老化、季节性联系起来\cite{wadinger2024changepoint}"),
    # ⑤ angelopoulos2023conformal：该文正是为缓解分布漂移而设计的在线保形方法，
    #    不应笼统说「依赖可交换性假设」
    (r"不过这类保证依赖可交换性假设，与燃机的时变工况并不天然吻合。",
     r"不过覆盖率保证的有效性取决于漂移的幅度与平稳性，与燃机的连续工况迁移并不天然吻合。"),
    # ⑥ yan2019combustor：按摘要改为「层级学习排气温度特征作分类器输入」
    (r"Yan 与 Yu 针对燃机燃烧室提出了以深度学习为核心的异常检测方案，并把准确性与可靠性作为设计目标\cite{yan2019combustor}",
     r"Yan 与 Yu 以深度学习从燃烧室排气温度的测点数据中层级学习特征，并以学到的特征作为神经网络分类器的输入来提升检测率\cite{yan2019combustor}"),
    # ⑦ paparrizos2026guide 无摘要可取，进一步弱化到「只陈述指南性质」
    (r"Paparrizos 等则在系统性指南中对时序异常检测的完整流程做了梳理\cite{paparrizos2026guide}",
     r"Paparrizos 等则对时序异常检测做了系统性的梳理\cite{paparrizos2026guide}"),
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
    print("OK 7 处按摘要校正")
else:
    print("有失败锚点，未写盘")
