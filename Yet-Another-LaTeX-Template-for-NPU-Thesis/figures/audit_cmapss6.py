# -*- coding: utf-8 -*-
"""确认 C-MAPSS 的 composite 字段是五项还是八项口径。"""
import json, os

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
with open(os.path.join(DATA, "all_experiment_data.json"), encoding="utf-8") as f:
    d = json.load(f)

for name in ("cross_full_FD001", "cross_full_FD004"):
    e = d["cross_full_gpu2.json"][name]
    print("\n===== %s =====" % name)
    for cfg in ("full", "noFiLM"):
        m = e[cfg]["metrics"]
        print("  %s metrics keys: %s" % (cfg, list(m.keys())))
        c5 = (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5
        c8 = (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])
              + m["prec"] + m["rec"] + (1 - m.get("fnr", 1 - m["rec"]))) / 8
        print("    composite = %.6f | c5 = %.6f | c8 = %.6f | %s" % (
            e[cfg]["composite"], c5, c8,
            "五项" if abs(c5 - e[cfg]["composite"]) < 1e-6 else ("八项" if abs(c8 - e[cfg]["composite"]) < 1e-6 else "都不是")))
