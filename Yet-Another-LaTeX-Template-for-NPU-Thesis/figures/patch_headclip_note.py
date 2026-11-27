# -*- coding: utf-8 -*-
# 满血FiLM小节补head-clip定量差异句：DS02 D臂±head-clip差0.0037可忽略。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_headclip_note"
PAIRS = [
(
"统一施加头部梯度裁剪（范数 1.0）以稳定训练，编码器裁剪保持与主线一致。",
"统一施加头部梯度裁剪（范数 1.0）以稳定训练，编码器裁剪保持与主线一致。该稳定化对收敛结果的影响可忽略：DS02 检测臂在施加与不施加头部裁剪下综合得分仅差 0.0037（0.9272 对 0.9235），故跨子集对照的增益结论不受稳定化影响。"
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
