# -*- coding: utf-8 -*-
# 补充实验入论文:A1变分C0 noVAE差0.009(p0.041)小而显著;A3拼接臂差0.014(p0.118ns)定量佐证。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_supp_results"
PAIRS = [
("五个种子的重复实验给出完整配置 0.482、去除变分正则 0.484，差 0.002，各种子方向不一致，该差异不构成可分辨增益，变分正则作为上限项而非均值增益。",
 "五个种子的重复实验给出完整配置 0.482、去除变分正则 0.484，差 0.002，各种子方向不一致，该低预算差异不构成可分辨增益。主配置 C0 下的配对消融则显示，去除变分正则使综合得分由 0.9221 降至 0.9129（差 0.0092，配对 $t$ 检验 $p=0.041$，五个种子方向一致），即变分正则带来小而显著的均值增益，源于其对隐空间的结构约束；该增益量级远小于输入改造与工况条件化，不构成对确定性重构性能上限的突破。"),
("故特征级调制在机理上优于输入拼接。",
 "故特征级调制在机理上优于输入拼接。C0 口径下的配对对照给出定量佐证：拼接臂综合得分均值 0.9086，略低于 FiLM 的 0.9221（差 0.0135，配对 $t$ 检验 $p=0.118$，未达显著），方向与机理分析一致但效应较小。"),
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
