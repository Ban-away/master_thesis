# -*- coding: utf-8 -*-
# §4补MetroPT简介(§5.5边界讨论提及但§4未介绍)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_metropt"
PAIRS = [
(
"Petrobras 3W 是带真实相位标签的油气井多相流数据，用于跨领域过渡态对照。",
"Petrobras 3W 是带真实相位标签的油气井多相流数据，用于跨领域过渡态对照；MetroPT 为地铁空压机运行记录，含压缩机启停与卸荷阀等运行模式字段及间歇异常标注，本文仅将其用于工况向量合法性审计（其运行模式字段本身即状态标签，不构成独立工况），不参与检测性能对照。"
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
