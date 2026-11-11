# -*- coding: utf-8 -*-
"""复算表 5-13 与图 5-7 的告警时点、滞后小时数"""
import os
import numpy as np

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\03_实验数据"
z = np.load(os.path.join(DATA, "sq_analysis_data.npz"), allow_pickle=False)
print("keys:", list(z.keys()))

S = z["test_scores_max"].astype(float)
U = z["test_units"].astype(int) if "test_units" in z.keys() else None
Y = z["test_y"].astype(int)
YL = z["test_yl"].astype(int)

R_SELF = 0.05
SEG = 60.0 / 3600.0

def first_k(s, thr, k):
    for i in range(len(s) - k + 1):
        if np.all(s[i:i + k] > thr):
            return i
    return -1

print()
print("%-6s %8s %8s %8s %10s %10s %10s" % ("unit", "n", "onset%", "alert%", "delta_win", "hour(60s)", "table"))
table = {11: "滞后 9.9 h", 14: "未触发", 15: "滞后 10.3 h", 20: "提前 20.2 h"}
for u in sorted(set(U.tolist())):
    m = U == u
    s = S[m]; n = len(s)
    onset = int(np.argmax(Y[m]))
    thr = float(np.percentile(s[: int(n * R_SELF)], 99))
    al = first_k(s, thr, 3)
    if al < 0:
        print("%-6d %8d %8.1f %8s %10s %10s %10s" % (u, n, onset / n * 100, "—", "—", "—", table.get(u, "")))
        continue
    d = al - onset
    print("%-6d %8d %8.1f %8.1f %10d %10.2f %10s" % (
        u, n, onset / n * 100, al / n * 100, d, d * SEG, table.get(u, "")))
