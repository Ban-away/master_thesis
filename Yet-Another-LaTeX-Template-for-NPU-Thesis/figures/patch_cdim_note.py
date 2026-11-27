# -*- coding: utf-8 -*-
# 满血FiLM小节补c维数检测消融句：增益随c充分性递增(1维+0.028/2维+0.041/4维+0.045)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_cdim_note"
PAIRS = [
(
"故跨子集对照的增益结论不受稳定化影响。",
"故跨子集对照的增益结论不受稳定化影响。工况维数消融进一步表明增益随条件充分性递增：在 DS02 上仅用 1 维工况（alt）时 FiLM 增益为 $+0.028$，2 维（alt+Mach）为 $+0.041$，4 维全工况为 $+0.0445$，与工况向量对传感器的解释力趋势一致，说明条件化收益取决于工况信息的充分程度。"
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
