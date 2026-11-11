# -*- coding: utf-8 -*-
"""在所有实验数据 json 中搜索 FD001 / FD004，并复算综合得分。"""
import glob, json, os

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"


def c5(m):
    return (m["auc_late"] + m["auc_full"] + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5


def scan(o, path=""):
    hits = []
    if isinstance(o, dict):
        for k, v in o.items():
            p = path + "/" + str(k)
            if "FD001" in str(k) or "FD004" in str(k):
                hits.append((p, v))
            if isinstance(v, (dict, list)):
                hits += scan(v, p)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (dict, list)):
                hits += scan(v, path + "[%d]" % i)
    return hits


for fn in sorted(os.listdir(DATA)):
    if not fn.endswith(".json"):
        continue
    with open(os.path.join(DATA, fn), encoding="utf-8") as f:
        try:
            d = json.load(f)
        except Exception as e:
            print(fn, "load err", e); continue
    hits = scan(d)
    if not hits:
        continue
    print("\n===== %s =====" % fn)
    for p, v in hits[:12]:
        print("  path:", p)
        if isinstance(v, dict):
            print("    keys:", list(v.keys())[:10])
            for bk in ("best_composite", "composite", "best_metrics", "metrics"):
                if bk in v:
                    print("    %s = %s" % (bk, v[bk]))
            if "best_metrics" in v and isinstance(v["best_metrics"], dict):
                try:
                    print("    best_metrics -> c5 = %.4f" % c5(v["best_metrics"]))
                except Exception as ex:
                    print("    c5 err:", ex)
