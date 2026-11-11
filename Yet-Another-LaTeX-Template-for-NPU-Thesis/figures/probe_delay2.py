# -*- coding: utf-8 -*-
import json, statistics as st
base = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\方案设计\V5\实验数据"
big = json.load(open(base + r"\all_experiment_data.json", encoding="utf-8"))
d = big["detection_delay.json"]
print("threshold:", d.get("threshold"))
for k in ("k=1", "k=2", "k=3", "k=5"):
    print(f"\n--- delays[{k}] ---")
    print(json.dumps(d["delays"][k], ensure_ascii=False, indent=1))
print("\n--- unit_scores ---")
for u, v in d["unit_scores"].items():
    print(u, ":", {kk: v[kk] for kk in list(v.keys())[:8]})

sd = json.load(open(base + r"\seed_results_9seeds.json", encoding="utf-8"))
comp = [v["composite"] for v in sd.values()]
print(f"\n种子数 {len(sd)}  综合均值 {st.mean(comp):.4f}  标准差 {st.stdev(comp):.4f}")
print("逐种子:", ", ".join(f"{k}:{v['composite']:.3f}({v['threshold']})" for k, v in sd.items()))
