# -*- coding: utf-8 -*-
# 三态结论一致性：表3-2与§6.2总结同步为一致C0口径(微调>冻结>随机,随机降LR才≈微调)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_threestate_consist"

PAIRS = [
(
"        冻结编码器适配受限 & 低资源批冻结/随机仅 0.405/0.433；C0 下冻结 0.8955 仍低于微调 & 编码器固定、无法随任务适配 & 骨干须任务适配（3.2、5.4.2） \\\\",
"        冻结编码器适配受限 & 低资源批冻结/随机仅 0.405/0.433；一致 C0 下微调 0.9221>冻结 0.8421>随机 0.6750 & 编码器固定、无法随任务适配 & 骨干须任务适配（3.2、5.4.2） \\\\"
),
(
"权重状态三态对照（第~5.4.2~节）表明：充分训练下微调与随机初始化几乎持平、冻结略低，检测能力主体来自输入改造、条件化与范式结构；预训练权重的优势集中于样本受限场景（低资源批微调>随机>冻结）。引入预训练大模型因此包含范式选择与任务适配两个具体决策，权重先验作为数据效率的补充。",
"权重状态三态对照（第~5.4.2~节）表明：一致协议下微调显著优于冻结与随机（0.9221>0.8421>0.6750），随机仅在降低编码器学习率后才接近微调，预训练权重的优势集中于训练稳定性与样本受限场景（低资源批微调>随机>冻结）。引入预训练大模型因此包含范式选择与任务适配两个具体决策，权重先验作为训练稳定性与数据效率的补充。"
),
]

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad); sys.exit(1)
shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处完成" % len(PAIRS))
