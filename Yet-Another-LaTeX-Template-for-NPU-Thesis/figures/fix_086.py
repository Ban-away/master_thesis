import io, sys

p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
text = io.open(p, encoding="utf-8").read()

reps = [
    ("确定性重构配置的综合得分长期无法突破 0.86 附近的天花板",
     "确定性重构配置的 AUC(late) 长期停留在 0.86 附近"),
    ("无论骨干容量如何增大，综合得分都无法突破约 0.86 的水平",
     "无论骨干容量如何增大，AUC(late) 都无法突破约 0.86 的水平"),
    ("确定性重构存在约 0.86 的性能上限",
     "确定性重构的 AUC(late) 存在约 0.86 的上限"),
    ("确定性重构天花板 & 综合得分无法突破约 0.86 &",
     "确定性重构天花板 & AUC(late) 无法突破约 0.86 &"),
    ("确定性重构无法突破约 0.86 的综合得分，而完整配置在变分正则支撑下达到 0.886。",
     "确定性重构的 AUC(late) 无法突破约 0.86，而完整配置在变分正则支撑下 AUC(late) 达到 0.986。"),
    ("第~3.1.4~节指出确定性重构的性能天花板约 0.86，最终配置 0.901 的得分高于该水平",
     "第~3.1.4~节指出确定性重构的 AUC(late) 天花板约 0.86，最终配置的 AUC(late) 0.986 高于该水平"),
    ("整体得分 0.901 高于确定性重构天花板（约 0.86），证明组合有效",
     "整体 AUC(late) 0.986 高于确定性重构天花板（约 0.86），证明组合有效"),
    ("确定性重构存在 0.86 附近的性能天花板（第~3.1~节）",
     "确定性重构的 AUC(late) 存在 0.86 附近的天花板（第~3.1~节）"),
    ("确定性重构在其余组件齐备时的上限约为 0.86，而单次移除变分模块后综合得分仍有 0.870，正是因为输入侧改造与工况条件化仍在支撑结果。",
     "确定性重构的 AUC(late) 在其余组件齐备时的上限约为 0.86，完整配置的 AUC(late) 为 0.986，两者的差距正是变分正则被引入的理由；单次移除变分模块后综合得分仍有 0.870，是因为输入侧改造与工况条件化仍在支撑整体结果。"),
    ("突破 0.86 附近的确定性重构天花板",
     "突破 0.86 附近的确定性重构 AUC 天花板"),
    ("该结构突破了确定性重构约 0.86 的性能上限",
     "该结构突破了确定性重构约 0.86 的 AUC(late) 上限"),
]

miss = []
for old, new in reps:
    if text.count(old) == 0:
        miss.append(old)
        continue
    text = text.replace(old, new)

io.open(p, "w", encoding="utf-8", newline="\n").write(text)
out = "MISS=%d\n" % len(miss) + "\n".join("  - " + m[:36] for m in miss)
io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fix_086.log", "w", encoding="utf-8").write(out)
