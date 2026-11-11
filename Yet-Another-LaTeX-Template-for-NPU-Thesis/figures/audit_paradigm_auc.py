# -*- test -*-
"""递归查找 MOMENT / Moirai 的 auc_late 等指标。"""
import json


P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

print("顶层键:", list(d.keys()))


def walk(o, path="", depth=0):
    if depth > 6:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            kl = str(k).lower()
            if any(s in kl for s in ("moment", "moirai")):
                print("\n[找到]", path + "/" + str(k))
                if isinstance(v, dict):
                    for kk, vv in v.items():
                        if not isinstance(vv, (dict, list)):
                            print("   ", kk, "=", vv)
                        elif isinstance(vv, dict) and len(str(vv)) < 400:
                            print("   ", kk, "=", vv)
                else:
                    print("   ", v)
            walk(v, path + "/" + str(k), depth + 1)
    elif isinstance(o, list) and o and depth < 4:
        walk(o[0], path + "[0]", depth + 1)


walk(d)
