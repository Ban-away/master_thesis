# -*- coding: utf-8 -*-
# 第二批：同步摘要、章节小结、研究局限与数据集引用。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BIB = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
PAIRS = [
    (
        r"向 C-MAPSS 的迁移未出现机制性失效，得分差异来自工况与故障复杂度——能力边界由数据条件刻画，而非由机型划定。",
        r"向 C-MAPSS 的迁移未出现机制性失效，得分差异来自工况与故障复杂度——能力边界由数据条件刻画，而非由机型划定。补充实验进一步覆盖控制响应与配对一致性：UCI-MGT 上 ARX 的受控关系异常中位 AUC 为 0.878，Independent 真实正常数据上的功率与温度合成异常 AUC 为 0.854--0.963，FDI DS04 的 obs--truth 配对 AUC 为 0.876，AeroEngine 原 E3 在 Noise0 上的 Window AUC 为 0.958。上述结果分别对应无标签动态响应、特权参考上界与仿真故障验证，不与真实故障检出率混同。"
    ),
    (
        r"Migration to C-MAPSS shows no mechanistic failure, the difference attributable to condition and fault complexity, which places the capability boundary on data conditions rather than on machine type.",
        r"Migration to C-MAPSS shows no mechanistic failure, the difference attributable to condition and fault complexity, which places the capability boundary on data conditions rather than on machine type. Additional experiments cover control response and paired consistency: ARX reaches a median AUC of 0.878 for controlled relationship anomalies on UCI-MGT, synthetic power and temperature anomalies on Independent normal data reach 0.854--0.963, FDI DS04 reaches 0.876 with obs--truth pairing, and the original AeroEngine E3 reaches 0.958 at window level under Noise0. These results concern unlabeled dynamic response, a privileged reference upper bound, and simulated faults respectively, and are not presented as real-fault detection rates."
    ),
    (
        r"本章建立了全文方法设计的两条主线：任务定义与数据基础，理论依据与组件选择。第~2.1~节定义了燃机运行异常检测的任务形式与评价协议，给出窗口级与连续 $k$ 窗告警判定、综合得分五项指标，以及阈值仅在验证集确定的评估协议；第~2.2~节分析燃机运行数据的非平稳多分布特性与渐变退化的信号表现，指出退化以水平漂移为载体，进而提出健康基准随工况变化、水平信息须保留、异常样本稀缺三项要求；第~2.6~节确定 N-CMAPSS 主数据集与 C-MAPSS 对照数据集两类实验数据，以及按机组划分、训练验证测试严格分离的窗口构造协议。",
        r"本章建立了全文方法设计的两条主线：任务定义与数据基础，理论依据与组件选择。第~2.1~节定义了燃机运行异常检测的任务形式与评价协议，给出窗口级与连续 $k$ 窗告警判定、综合得分五项指标，以及阈值仅在验证集确定的评估协议；第~2.2~节分析燃机运行数据的非平稳多分布特性与渐变退化的信号表现，指出退化以水平漂移为载体，进而提出健康基准随工况变化、水平信息须保留、异常样本稀缺三项要求；第~2.6~节确定主数据集、迁移数据集与动态响应和配对一致性补充数据，并说明按机组划分、训练验证测试严格分离的窗口构造协议。"
    ),
    (
        r"总体而言，Chronos-FRD 验证了时序大模型预训练表征在工业异常检测场景中的价值，并给出该价值成立的条件。文中结论均对应可独立复核的实验项；对时序大模型在燃气轮机健康管理中的进一步应用，本文提供的是一组可检验的前提条件与可执行的部署路径。",
        r"补充实验没有简单重复主实验的结论。UCI-MGT 上 ARX 优于 NARX 与简化状态空间模型，说明动态结构和序列内校准是控制响应建模的基础；Independent 的真实正常数据能够支持功率与温度的条件响应和合成异常识别，但当前变量集不足以支撑振动预测。FDI 与 AeroEngine 的配对残差证明了故障可检性和定位能力，GT-SysID 的多轨迹结果则表明动态历史增益依赖具体目标与激励方式。这些对照使 Chronos-FiLM 的优势和边界都有了参照，而不是仅由单一数据集上的高分支持。总体而言，Chronos-FRD 验证了时序大模型预训练表征在工业异常检测场景中的价值，并给出该价值成立的条件。文中结论均对应可独立复核的实验项；对时序大模型在燃气轮机健康管理中的进一步应用，本文提供的是一组可检验的前提条件与可执行的部署路径。"
    ),
    (
        r"实验以 N-CMAPSS 与 C-MAPSS 两套仿真数据为主，另以 SKAB、UCI525、Zenodo 与 HAI 做同协议的外部验证，尚未在真实机组上验证；仿真数据的退化过程由模型生成，其退化速率与真实燃机的差异可能影响告警时点的外推。跨机体验证止于 C-MAPSS 四个子集，对结构差异更大、通道体系需人工建立对应的机型仍缺少证据。阈值仍须按机组重新标定：本文以跨机组验证表明表征部分可直接复用，但阈值部分的自适应机制尚未建立，机组数量较多的部署场景中这会形成运维负担。这些条件构成当前工作的适用边界，后续研究可逐项扩展。",
        r"实验以 N-CMAPSS 与 C-MAPSS 两套仿真数据为主，另以 UCI-MGT、Independent、AeroEngine、FDI-Bench、GT-SysID、SKAB、UCI525、Zenodo 与 HAI 做补充验证。UCI-MGT 与 Independent 属于真实运行数据，但没有逐点故障标签，本文只据此验证正常响应、漂移和受控合成异常；真实故障检出率仍由仿真标签数据支撑。当前结果没有覆盖真实机组完整起动、并网、停机、冷却及同步前后机匣振动，仿真退化速率与真实燃机的差异也可能影响告警时点外推。跨机体验证仍受通道对应关系约束，阈值需按机组或序列重新标定。上述条件构成当前结论的适用范围。"
    ),
]
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_supplement_b2")
for old, new in PAIRS:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

with io.open(BIB, encoding="utf-8") as f:
    b = f.read()
entries = """

@misc{uci_mgt_2024,
  title        = {Micro Gas Turbine Electrical Energy Prediction},
  howpublished = {UCI Machine Learning Repository},
  year         = {2024},
  doi          = {10.24432/C5G89M}
}

@misc{independent_gt_2017,
  title        = {Independent Gas Turbine for Electricity Generation},
  howpublished = {Mendeley Data},
  year         = {2017},
  doi          = {10.17632/6w3vy3ybhg.3}
}
"""
for key in ["uci_mgt_2024", "independent_gt_2017"]:
    if key in b:
        print("Bib key already exists:", key)
        sys.exit(1)
shutil.copyfile(BIB, BIB + ".bak_supplement_b2")
with io.open(BIB, "a", encoding="utf-8", newline="") as f:
    f.write(entries)
print("OK：正文%d处，Bib新增2条" % len(PAIRS))
