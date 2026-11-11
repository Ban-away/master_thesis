# -*- coding: utf-8 -*-
"""修正 绘图_专业.py 的 fig_p06：
1) 取数字段 best_metrics -> best_metrics_5（前者是八项最优阈值下的快照）
2) 注脚的阈值来源改为真实值（full/noVAE/noRecon = max_P99，noFiLM = max_P90，restoreIN = max_P85）
不运行主脚本，避免覆盖专业绘图目录下的 10 张 PNG。"""
import io, os, shutil, sys

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\图表\专业绘图\绘图_专业.py"
BAK = P + ".bak_p06fix"

with io.open(P, encoding="utf-8") as f:
    s = f.read()

# 1) 指标键
OLD1 = '''    metrics = [("best_composite", "综合得分 ↑", 3), ("f1", "F1 ↑", 3),
               ("auc_late", "后期 AUC ↑", 3), ("fpr", "误报率 FPR ↓", 3)]'''
NEW1 = '''    # 取 best_metrics_5：五项阈值下挑出的指标快照。best_metrics 是八项阈值下的快照，
    # 拿它现算五项会得到「八项阈值下的五项分」，noVAE/noRecon/noFiLM 三组偏低 0.008~0.011。
    metrics = [("best_composite_5", "综合得分 ↑", 3), ("f1", "F1 ↑", 3),
               ("auc_late", "后期 AUC ↑", 3), ("fpr", "误报率 FPR ↓", 3)]'''

if s.count(OLD1) != 1:
    print("指标定义锚点 =", s.count(OLD1)); sys.exit(1)
s = s.replace(OLD1, NEW1, 1)

# 2) 取数
OLD2 = '''            vs.append(c5(ab[k]["best_metrics"]) if mk == "best_composite"
                      else ab[k]["best_metrics"][mk])'''
NEW2 = '''            m5 = ab[k]["best_metrics_5"]
            vs.append(c5(m5) if mk == "best_composite_5" else m5[mk])'''

if s.count(OLD2) != 1:
    print("取数锚点 =", s.count(OLD2)); sys.exit(1)
s = s.replace(OLD2, NEW2, 1)

# 3) 注脚阈值来源
OLD3 = ('             "完整配置为 max_P99，去变分与去重构为 top3_P97，去工况调制与恢复 InstanceNorm 为 max_P85。",')
NEW3 = ('             "完整配置、去变分与去重构为 max_P99，去工况调制为 max_P90，恢复 InstanceNorm 为 max_P85。",')

if s.count(OLD3) != 1:
    print("注脚锚点 =", s.count(OLD3)); sys.exit(1)
s = s.replace(OLD3, NEW3, 1)

if not os.path.exists(BAK):
    shutil.copyfile(P, BAK)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("fig_p06 字段与注脚已修正（未运行，PNG 未动）")
