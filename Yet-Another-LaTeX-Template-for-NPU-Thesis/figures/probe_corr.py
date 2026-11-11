# -*- coding: utf-8 -*-
"""核实 N-CMAPSS 十四通道中 r>=0.999 的配对"""
import numpy as np

P = r"D:\Development\paper\data\N-CMAPSS\data_set\redesign\nc_corr.npz"
z = np.load(P, allow_pickle=True)
print("keys:", list(z.keys()))
for k in z.keys():
    v = z[k]
    print(k, getattr(v, "shape", None), getattr(v, "dtype", None))
