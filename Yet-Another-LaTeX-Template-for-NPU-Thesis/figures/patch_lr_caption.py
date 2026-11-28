# -*- coding: utf-8 -*-
# 图5-6图注更新为三态(加冻结恒定参考线)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_lr_caption"
PAIRS = [
("\\caption{学习率鲁棒性曲线：微调与随机初始化的综合得分随编码器学习率的变化（括号内为收敛种子数）}",
 "\\caption{编码器学习率鲁棒性曲线（三态）：微调与从头（随机初始化）的综合得分随编码器学习率的变化（括号内为收敛种子数）；冻结编码器固定，得分恒定（虚线，不随编码器学习率变化）}"),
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
