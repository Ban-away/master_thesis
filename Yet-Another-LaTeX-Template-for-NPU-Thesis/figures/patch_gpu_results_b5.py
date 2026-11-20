# -*- coding: utf-8 -*-
# 第五批：加入Chronos-FiLM与无FiLM同协议GPU对照结果。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
PAIRS = [
    (
        r"Independent 的 Filtered 表包含 2946 行、45 个参数。",
        r"""为进一步核验 Chronos-FiLM 是否优于无调制的同类结构，在 RTX 3090 上补充了同协议 GPU 对照。UCI-MGT 上，30 轮训练的 FiLM 与无 FiLM 中位 AUC 分别只有 0.5447 与 0.5431，均明显低于 ARX 的 0.8783，说明当前动态预测头在该任务上整体不适用，而不是 FiLM 单独失效。Independent 上，42、123、456 三组种子的 FiLM 平均中位 AUC 为 0.9608$\pm$0.0100，无 FiLM 为 0.8348$\pm$0.0586；对应 PR-AUC 为 0.8583 与 0.4573，最高正常误报率为 2.0\% 与 25.5\%。FiLM 相对无调制提高约 0.126，且与 ARX 的 0.9628 接近。两组结果共同说明，条件调制的收益依赖数据结构与响应形式，不能跨数据集直接外推。

Independent 的 Filtered 表包含 2946 行、45 个参数。"""
    ),
    (
        r"这些对照使 Chronos-FiLM 的优势和边界都有了参照，而不是仅由单一数据集上的高分支持。",
        r"新增的 GPU 对照进一步显示，UCI-MGT 上 FiLM 与无 FiLM 的 AUC 都只有约 0.54，而 Independent 上 FiLM 的平均 AUC 为 0.9608，明显高于无调制的 0.8348，且接近 ARX。这些对照使 Chronos-FiLM 的优势和边界都有了参照，而不是仅由单一数据集上的高分支持。"
    ),
]
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_gpu_results_b5")
for old, new in PAIRS:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处完成" % len(PAIRS))
