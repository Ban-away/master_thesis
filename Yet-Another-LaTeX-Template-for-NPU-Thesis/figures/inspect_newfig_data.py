# -*- coding: utf-8 -*-
import json, numpy as np, io, os

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"

print("==== sensor_analysis.json ====")
with io.open(os.path.join(D, "sensor_analysis.json"), "r", encoding="utf-8") as f:
    print(json.dumps(json.load(f), ensure_ascii=False, indent=1)[:2000])

print("\n==== sq_analysis_data.npz keys ====")
z = np.load(os.path.join(D, "sq_analysis_data.npz"), allow_pickle=True)
for k in z.files:
    a = z[k]
    print(f"{k}: shape={a.shape} dtype={a.dtype}")
    if a.dtype == object or a.size < 40:
        print("   ", a)
    elif a.ndim == 1:
        print("    head:", a[:6])
