# -*- coding: utf-8 -*-
# A1补修:1137/1139把"突破性能上限"归因变分->改为协同增益+结构约束(与消融一致)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_review_fixes2"
PAIRS = [
("而完整配置在变分正则支撑下达到 0.983，重构判据的性能上限由此抬高。",
 "而完整配置在输入改造、工况条件化与变分正则协同下达到 0.983，其中输入改造与条件化分担主要增益，变分正则提供隐空间结构约束。"),
("既突破了性能上限，也为在隐空间上叠加工况调制提供了前提。",
 "既约束了确定性重构的过拟合倾向，也为在隐空间上叠加工况调制提供了前提。"),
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
