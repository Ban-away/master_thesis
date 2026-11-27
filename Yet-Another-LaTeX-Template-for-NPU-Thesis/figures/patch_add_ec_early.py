# -*- coding: utf-8 -*-
# 补E-C跨域迁移+早段AUC陈述(§5.4.2);c维数消融精度统一四位小数。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ec_early"
PAIRS = [
(
"两项结果分别支持权重先验与数据效率的作用。",
"两项结果分别支持权重先验与数据效率的作用。预训练权重的价值在跨域迁移与早段检测上进一步体现：跨域迁移对照（源域 DS01/DS03 训练、目标域 DS02 测试，预训练与随机初始化各 3 个种子）中，预训练迁移综合得分均值 DS01$\\to$DS02 为 0.886、DS03$\\to$DS02 为 0.915，分别高于随机初始化的 0.832 与 0.837（$+0.054$ 与 $+0.078$），且随机迁移在 DS01 上有一个种子发散、预训练全部收敛。早段检测以退化前半段对健康段的排序能力衡量，微调在 300/600 窗预算下早段 AUC 达 0.728/0.747，冻结为 0.668/0.692，随机仅 0.491/0.498（近随机水平），说明预训练经微调后能在退化早期、信号尚弱时即建立判别力。"
),
(
"在 DS02 上仅用飞行高度一维工况时 FiLM 增益为 $+0.028$，加入马赫数后为 $+0.041$，使用四维完整工况时为 $+0.0445$",
"在 DS02 上仅用飞行高度一维工况时 FiLM 增益为 $+0.0283$，加入马赫数后为 $+0.0409$，使用四维完整工况时为 $+0.0445$"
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
