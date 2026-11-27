# -*- coding: utf-8 -*-
# 审计纠正:三态"显著优于冻结"过度声称(Welch p=0.29未显著)改为统计诚实表述。微调>随机p=0.035显著;微调>冻结方向性。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_threestate_sig"
PAIRS = [
(
"该对照在完全一致的学习率与协议下给出清晰排序：微调显著优于冻结，冻结优于随机。",
"该对照在完全一致的学习率与协议下给出清晰排序：微调均值最高且唯一五种子全部收敛，显著优于随机初始化（Welch $t$ 检验 $p=0.035$），优于冻结为方向性趋势（冻结运行间方差大、收敛种子仅 3 个，差异未达统计显著）。"
),
(
"权重对照表明，一致协议下微调显著优于冻结与随机，随机仅在降低学习率后才接近微调",
"权重对照表明，一致协议下微调均值最高且唯一全收敛，显著优于随机、方向性优于冻结，随机仅在降低学习率后才接近微调"
),
(
"一致协议下微调显著优于冻结与随机（0.9221>0.8421>0.6750），随机仅在降低编码器学习率后才接近微调",
"一致协议下微调均值最高且唯一全收敛（0.9221>0.8421>0.6750），显著优于随机（$p=0.035$）、方向性优于冻结（冻结方差大未达显著），随机仅在降低编码器学习率后才接近微调"
),
]
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常:", bad); sys.exit(1)
shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处" % len(PAIRS))
