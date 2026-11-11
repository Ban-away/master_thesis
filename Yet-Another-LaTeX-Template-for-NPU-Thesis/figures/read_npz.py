# -*- coding: utf-8 -*-
"""读 npz，定位六类判据层改进的原始结果。"""
import numpy as np
import os

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
for fn in ["attn_eval_data.npz", "sq_analysis_data.npz", "novae_eval_data.npz"]:
    p = os.path.join(D, fn)
    if not os.path.exists(p):
        print("缺失:", fn)
        continue
    z = np.load(p, allow_pickle=True)
    print("=" * 68)
    print(fn, " 键数:", len(z.files))
    for k in z.files:
        a = z[k]
        shape = getattr(a, "shape", None)
        if a.dtype == object or shape == ():
            print("  %-26s  %-10s  %s" % (k, str(shape), str(a.item())[:110] if a.dtype == object or shape == () else str(a)[:110]))
        else:
            print("  %-26s  %-12s  dtype=%s" % (k, str(shape), a.dtype))
    print()
