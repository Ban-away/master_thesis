# -*- coding: utf-8 -*-
# 第四批：使用Zotero中的正式期刊文献补充引用。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BIB = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
PAIRS = [
    (r"\cite{independent_gt_2017}", r"\cite{esan2019independent}"),
    (
        r"AeroEngine 数据提供 50 Hz 飞行轨迹与 SENSOR/MODEL 配对量，用于检查跨温度、跨发动机和噪声变化下的配对残差；",
        r"Park 等针对 GE 7FA 真实起动过程划分 OP0--OP7 八个操作过程，发现不同阶段的敏感参数和喷嘴故障可检测性不同\cite{park2022startup}。这一结果支持按阶段建立响应模型和校准阈值，但研究范围仍限于起动过程，不能替代完整周期验证。AeroEngine 数据提供 50 Hz 飞行轨迹与 SENSOR/MODEL 配对量，用于检查跨温度、跨发动机和噪声变化下的配对残差；"
    ),
]
OLD_BIB = """@misc{independent_gt_2017,
  title        = {Independent Gas Turbine for Electricity Generation},
  howpublished = {Mendeley Data},
  year         = {2017},
  doi          = {10.17632/6w3vy3ybhg.3}
}
"""
NEW_BIB = """@article{esan2019independent,
  author    = {Esan, Ayodele Benjamin and Ehiaguina, Vincent and Awosope, Claudius and Olatomiwa, Lanre and Egbune, Dickson},
  title     = {Data-based investigation on the performance of an independent gas turbine for electricity generation using real power measurements and other closely related parameters},
  journal   = {Data in Brief},
  year      = {2019},
  volume    = {26},
  pages     = {104444},
  doi       = {10.1016/j.dib.2019.104444}
}

@article{park2022startup,
  author    = {Park, Yeseul and Choi, Minsung and Choi, Gyungmin},
  title     = {Fault detection of industrial large-scale gas turbine for fuel distribution characteristics in start-up procedure using artificial neural network method},
  journal   = {Energy},
  year      = {2022},
  volume    = {251},
  pages     = {123877},
  doi       = {10.1016/j.energy.2022.123877}
}
"""
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("正文锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_references_b4")
for old, new in PAIRS:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

with io.open(BIB, encoding="utf-8") as f:
    b = f.read()
if b.count(OLD_BIB) != 1:
    print("Bib锚点异常，终止", b.count(OLD_BIB))
    sys.exit(1)
if "park2022startup" in b or "esan2019independent" in b:
    print("Bib key已存在，终止")
    sys.exit(1)
shutil.copyfile(BIB, BIB + ".bak_references_b4")
b = b.replace(OLD_BIB, NEW_BIB)
with io.open(BIB, "w", encoding="utf-8", newline="") as f:
    f.write(b)
print("OK：正文2处，Bib替换1条并新增Park论文")
