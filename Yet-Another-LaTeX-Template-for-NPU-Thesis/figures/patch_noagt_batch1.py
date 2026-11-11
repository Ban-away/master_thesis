# -*- coding: utf-8 -*-
"""批次1：移除实践单位数据依赖 —— 摘要（中/英）与第1章"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt1"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

R = []

# --- 中文摘要：删末句，并把 C-MAPSS 收尾改为正面界定 ---
R.append((
    "向 C-MAPSS 的迁移未出现机制性失效，得分差异来自训练规模与子集复杂度。对 AGT-7B 燃机发电机组实测数据的适用性分析表明，框架适用于稳态运行段的跨通道多变量检测，并给出部署前可执行的通道清洗与健康基线构造路径。",
    "向 C-MAPSS 的迁移未出现机制性失效，得分差异来自训练规模与子集复杂度，表明能力边界由数据条件刻画而非由机型划定。"
))

# --- 英文摘要：对应删除 ---
R.append((
    " Migration to C-MAPSS shows no mechanistic failure, the difference attributable to training scale and subset complexity. Real gas turbine data indicate applicability to steady-state multi-channel detection, and yield a channel-cleaning and baseline-construction procedure that can be executed before deployment.",
    " Migration to C-MAPSS shows no mechanistic failure, the difference attributable to training scale and subset complexity, which places the capability boundary on data conditions rather than on machine type."
))

# --- 1.1 工程背景：去掉机型与测点清单，保留产业事实与固定阈值失效 ---
OLD246 = """从工程实践看，燃机状态监测的硬件与数据基础已相对成熟。主流燃机原始设备制造商依托分布于在役机组的远程监测中心，通过云边协同的方式完成高频采集、边缘推理与集中分析，向用户提供性能监测与故障预警服务；国内电力企业与科研机构也相继建设了面向燃机的智慧运维平台，把机组台账、运行数据、报警记录与检修记录纳入统一管理。针对 AGT-7B 燃机发电机组建设的燃机数据分析系统即属此类，其功能覆盖机型管理、机组台账、测点协议、启停记录、故障记录、标签字典、数据集管理与算法研发，曲线分析模块以“机器初判、人工确认”的方式完成启动、并网与停机等关键事件的标记，支持多参数按时间轴同步查看与异常段复核，为算法研究提供了基础数据条件。该机组的测点体系涵盖燃机前机匣与后机匣振动、齿轮箱高速轴与低速轴轴振动、发电机前后轴承振动，发电机定子绕组与定子铁芯温度，汽端与励端轴瓦温度、轴承回油温度，主机与辅机滑油供油及回油温度，以及功率给定、燃调阀开度、导叶调试开环电流给定等控制量，剔除重复与备用布置后约有近百路有效物理通道，构成典型的多源异构量测集合。然而在告警环节"""
NEW246 = """从工程实践看，燃机状态监测的硬件与数据基础已相对成熟。主流燃机原始设备制造商依托分布于在役机组的远程监测中心，通过云边协同的方式完成高频采集、边缘推理与集中分析，向用户提供性能监测与故障预警服务；国内电力企业与科研机构也相继建设了面向燃机的智慧运维平台，把机组台账、运行数据、报警记录与检修记录纳入统一管理，并以“机器初判、人工确认”的方式完成启动、并网与停机等关键事件的标记。这类平台积累的量测覆盖气路温度与压力、转子转速、功率、滑油温度与振动等类别，通道数自数十路至数百路不等，构成典型的多源异构量测集合。然而在告警环节"""
R.append((OLD246, NEW246))

# --- 1.1 第二点困难：删去具体机组举例 ---
R.append((
    "以某型燃机的参数关联分析为例，文昌、陆丰、陵水、东方等不同机组的同类测点给出了各自的物理量程，起动、慢车、同慢、1 MW、2 MW 各过程的数据范围也分别界定，环境温度还按 $-15$～15 ℃ 与 15～30 ℃ 分档。",
    "以公开数据中的多机组样本为例，同型机组的同类测点在相同工况下的正常区间亦随安装与标定差异而不同，跨机组直接套用统计边界会同时抬高误报与漏报。"
))

# --- 1.2.2 统计方法：去掉机组指向 ---
R.append((
    "AGT-7B 机组配套数据分析系统已部署的清洗与检测算法，以基于标准差与四分位距的统计准则",
    "当前燃机数据平台已部署的清洗与检测算法，以基于标准差与四分位距的统计准则"
))

# --- 1.2.4 辨识基准：去掉“真实平台” ---
R.append((
    "与本文真实平台的连续工况迁移并不相同",
    "与燃机运行中随负荷连续变化的工况迁移并不相同"
))

for old, new in R:
    if s.count(old) != 1:
        print("[ABORT] 锚点计数 = %d : %s" % (s.count(old), old[:60]))
        sys.exit(1)
    s = s.replace(old, new, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次1 完成，替换 %d 处" % len(R))
print("AGT 残留:", s.count("AGT"))
