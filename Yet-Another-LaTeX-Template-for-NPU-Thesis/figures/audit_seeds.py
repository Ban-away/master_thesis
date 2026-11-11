# -*- coding: utf-8 -*-
"""九种子 9 seed 的八项 / 五项全面对账（字段为扁平结构）。"""
import json, statistics

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(D + r"\seed_results_9seeds.json", encoding="utf-8") as f:
    sd = json.load(f)

recs = [dict(r, seed=int(k)) for k, r in sd.items()]

def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5

def c8(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"]
            + m["prec"] + m["rec"] + (1 - m["fpr"]) + (1 - m["fnr"])) / 8

rows = []
for r in recs:
    rows.append({
        "seed": r["seed"],
        "thr": r.get("threshold"),
        "c5": c5(r), "c8": c8(r),
        "f1": r["f1"], "auc_late": r["auc_late"], "auc_full": r["auc_full"],
        "acc": r["acc"], "fpr": r["fpr"], "rec": r["rec"], "prec": r["prec"],
        "rec8": r.get("composite"),
    })

print("=== 逐 seed ===")
print("%-6s %-14s %10s %10s %8s %9s %9s %8s %8s %10s" %
      ("seed", "阈值", "c5", "c8", "F1", "AUC_late", "AUC_full", "acc", "FPR", "记录composite"))
for x in rows:
    print("%-6s %-14s %10.6f %10.6f %8.4f %9.6f %9.6f %8.4f %8.4f %10s" % (
        x["seed"], str(x["thr"]), x["c5"], x["c8"], x["f1"],
        x["auc_late"], x["auc_full"], x["acc"], x["fpr"],
        ("%.6f" % x["rec8"]) if x["rec8"] is not None else "-"))

def stat(col):
    v = [x[col] for x in rows if x[col] is not None]
    return statistics.mean(v), statistics.pstdev(v), min(v), max(v)

print("\n=== 汇总（n=%d） ===" % len(rows))
for col, label in (("c5", "综合得分(五项)"), ("c8", "综合得分(八项)")):
    mu, sdd, lo, hi = stat(col)
    print("%-16s 均值 %.6f  标准差 %.6f  区间 %.6f–%.6f" % (label, mu, sdd, lo, hi))

print()
for col, label in (("f1", "F1"), ("auc_late", "AUC(late)"), ("auc_full", "AUC(full)"),
                   ("acc", "acc"), ("fpr", "FPR"), ("rec", "Recall"), ("prec", "Precision")):
    mu, sdd, lo, hi = stat(col)
    print("%-12s 均值 %.4f ± %.4f   区间 %.4f–%.4f" % (label, mu, sdd, lo, hi))

mu5, s5, lo5, hi5 = stat("c5")
mu8, s8, lo8, hi8 = stat("c8")
print("\n五项：最低 %.4f 最高 %.4f，与均值偏差最大 %.4f" % (lo5, hi5, max(abs(lo5-mu5), abs(hi5-mu5))))
print("八项：最低 %.4f 最高 %.4f，与均值偏差最大 %.4f" % (lo8, hi8, max(abs(lo8-mu8), abs(hi8-mu8))))
