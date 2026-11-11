# -*- coding: utf-8 -*-
"""对比 ablation_v3_final.json 与 all_experiment_data.json 内 ablation_gpu0.json，
判定哪一个才是论文表 5-10 的取数源。"""
import json

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"

def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5

def c8(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"]
            + m["prec"] + m["rec"] + (1 - m["fpr"]) + (1 - m["fnr"])) / 8

# --- ablation_v3_final.json
with open(D + r"\ablation_v3_final.json", encoding="utf-8") as f:
    v3 = json.load(f)
print("[ablation_v3_final.json] type=%s" % type(v3).__name__)
if isinstance(v3, dict):
    print("  顶层键:", list(v3.keys()))

def show_block(tag, blk):
    if not isinstance(blk, dict):
        print("  %-10s -> %s" % (tag, type(blk).__name__)); return
    print("  %-10s 字段: %s" % (tag, list(blk.keys())))
    for k in ("best_metrics", "metrics"):
        m = blk.get(k)
        if isinstance(m, dict):
            try:
                print("             %s: c5=%.6f  c8=%.6f" % (k, c5(m), c8(m)))
            except KeyError as e:
                print("             %s: 缺字段 %s" % (k, e))
    for k in ("best_composite", "best_composite_5", "composite"):
        if k in blk:
            print("             %s = %.6f" % (k, blk[k]))

print("\n=== ablation_v3_final.json ===")
if isinstance(v3, dict):
    for name in ("full", "noVAE", "noRecon", "noFiLM", "restoreIN"):
        if name in v3:
            show_block(name, v3[name])

# --- all_experiment_data.json -> ablation_gpu0.json
with open(D + r"\all_experiment_data.json", encoding="utf-8") as f:
    allx = json.load(f)
g0 = allx.get("ablation_gpu0.json", {})
print("\n=== all_experiment_data.json / ablation_gpu0.json ===")
for name in ("full", "noVAE", "noRecon", "noFiLM", "restoreIN"):
    if name in g0:
        show_block(name, g0[name])

# --- 逐配置对比
print("\n=== 逐配置五项值对比（v3_final 现算 vs gpu0 best_composite_5） ===")
print("%-10s %14s %14s %14s" % ("配置", "v3现算c5", "gpu0_metrics现算c5", "gpu0_best_composite_5"))
for name in ("full", "noVAE", "noRecon", "noFiLM", "restoreIN"):
    a = b = None
    if name in v3 and isinstance(v3[name], dict):
        m = v3[name].get("best_metrics") or v3[name].get("metrics")
        if isinstance(m, dict):
            try: a = c5(m)
            except KeyError: pass
    if name in g0 and isinstance(g0[name], dict):
        m = g0[name].get("best_metrics")
        if isinstance(m, dict):
            try: b = c5(m)
            except KeyError: pass
        cc = g0[name].get("best_composite_5")
    else:
        cc = None
    print("%-10s %14s %14s %14s" % (
        name,
        ("%.6f" % a) if a else "-",
        ("%.6f" % b) if b else "-",
        ("%.6f" % cc) if cc else "-"))
