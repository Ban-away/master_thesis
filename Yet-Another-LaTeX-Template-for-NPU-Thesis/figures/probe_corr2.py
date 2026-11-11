# -*- coding: utf-8 -*-
"""核实 r>=0.999 的通道配对，输出全部高相关对"""
import numpy as np

P = r"D:\Development\paper\data\N-CMAPSS\data_set\redesign\nc_corr.npz"
z = np.load(P, allow_pickle=True)
C = z["C"]; names = [str(x) for x in z["names"]]

print("通道顺序:", names)
print()
n = len(names)
pairs_999, pairs_95 = [], []
for i in range(n):
    for j in range(i + 1, n):
        r = C[i, j]
        if abs(r) >= 0.999:
            pairs_999.append((names[i], names[j], r))
        elif abs(r) > 0.95:
            pairs_95.append((names[i], names[j], r))

print("=== r >= 0.999 的对（共 %d 对）===" % len(pairs_999))
for a, b, r in sorted(pairs_999, key=lambda t: -abs(t[2])):
    print("  %-5s - %-5s  r = %.6f" % (a, b, r))

print()
print("=== 0.95 < r < 0.999 的对：共 %d 对 ===" % len(pairs_95))
print("（正文称“另有 22 对超过 0.95”，此处为该区间的实际计数）")

print()
print("=== 指定核查 ===")
for a, b in [("T30", "Nc"), ("T24", "Nc"), ("P15", "P21"), ("Ps30", "P40")]:
    i, j = names.index(a), names.index(b)
    print("  %-5s - %-5s  r = %.6f" % (a, b, C[i, j]))
