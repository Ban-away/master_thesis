# -*- coding: utf-8 -*-
"""补齐 5.6 改数的三处余留：第 3 章口径、英文摘要、局限措辞。"""
import io
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

PAIRS = [
    # 第 3 章：原句断言“全部在退化阶段告警”，与 5.6 复算相反
    (
        r"在最终配置下，$k=1$ 时四台测试机组全部在退化阶段产生告警；随 $k$ 增大，告警时刻推迟，提前量相应减小，$k$ 与误报抑制、提前量之间的权衡在第~5.6~节详细分析。",
        r"在最终配置下四台测试机组均产生了告警，但如第~5.6~节所示，跨机组共用阈值时告警落在健康段而非退化段；$k$ 与误报抑制、告警时点之间的权衡在第~5.6~节详细分析。"
    ),
    # 英文摘要
    (
        r"Late-stage AUC exceeds 0.93 on all eight subsets and a held-out unit reaches 0.874; all four test units alarm about 34 to 41 hours before the labelled onset.",
        r"Late-stage AUC exceeds 0.93 on all eight subsets and a held-out unit reaches 0.874. On detection latency, a cross-unit threshold raises the healthy-segment crossing rate to 9--28\%; after per-unit self-calibration one unit alarms about 20 hours before the labelled onset, two confirm about 10 hours after it, and one does not trigger, so the demonstrated capability is confirmation within roughly ten hours of the onset rather than tens of hours of early warning."
    ),
    # 局限：措辞随口径调整
    (
        r"仿真数据的退化过程由模型生成，其退化速率与真实燃机的差异可能影响提前量的外推。",
        r"仿真数据的退化过程由模型生成，其退化速率与真实燃机的差异可能影响告警时点的外推。"
    ),
]

with io.open(TEX, "r", encoding="utf-8") as f:
    text = f.read()

bad = 0
for old, new in PAIRS:
    n = text.count(old)
    if n != 1:
        print(f"!! 命中 {n} 次: {old[:50]}")
        bad += 1
        continue
    text = text.replace(old, new)

if bad:
    sys.exit(1)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(text)

print("三处补齐完成，字符数:", len(text))
for kw in ("34 to 41", "34 至 41", "全部在退化阶段产生告警", "影响提前量的外推"):
    print(f"  残留 {kw}: {text.count(kw)}")
