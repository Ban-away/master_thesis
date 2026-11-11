# -*- coding: utf-8 -*-
"""逐机组：退化起点窗口 vs 自标定阈值下 k=3 首告警窗口，输出带符号的差值。
1 窗 = 60 s（由检测延迟步数与窗口数之比反推），故 hours = delta*60/3600。
"""
import os

import numpy as np

DATA = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据"
z = np.load(os.path.join(DATA, "sq_analysis_data.npz"), allow_pickle=False)
SC = z["test_scores_max"].astype(float)
Y = z["test_y"].astype(bool)
YL = z["test_yl"].astype(bool)
U = z["test_units"]
SEG = 60.0 / 3600.0  # 每个窗口对应的小时数


def first_k(s, thr, k=3):
    run = 0
    for i, v in enumerate(s > thr):
        run = run + 1 if v else 0
        if run >= k:
            return i - k + 1
    return -1


print("机组  窗数  退化起点  晚期起点")
for u in np.unique(U):
    m = U == u
    print(f"u{u}  {int(m.sum())}  {int(np.argmax(Y[m]))}  {int(np.argmax(YL[m]))}")

print()
print("r     阈值       告警窗   差值(窗)  提前/滞后(h)  健康越线%  退化段越线%")
for u in np.unique(U):
    m = U == u
    s = SC[m]
    n = len(s)
    onset = int(np.argmax(Y[m]))
    late = int(np.argmax(YL[m]))
    for r in (0.05, 0.10, 0.20):
        thr = float(np.percentile(s[: int(n * r)], 99))
        al = first_k(s, thr, 3)
        if al < 0:
            print(f"u{u} r={r:.2f} {thr:.6f}  未触发   ---   ---   {np.mean(s[:onset]>thr)*100:.2f}  ---")
            continue
        delta = onset - al
        print(f"u{u} r={r:.2f} {thr:.6f}  {al}  {delta:+d}  {delta*SEG:+.2f}  "
              f"{np.mean(s[:onset]>thr)*100:.2f}  {np.mean(s[onset:]>thr)*100:.2f}")

print()
print("== 全局 P99 阈值（验证集 427 窗）下的对照 ==")
val = z["val_sq_sensor"].astype(float)
VS = z["val_scores_max"].astype(float)
gthr = float(np.percentile(VS, 99))
print("全局阈值 =", gthr)
for u in np.unique(U):
    m = U == u
    s = SC[m]
    onset = int(np.argmax(Y[m]))
    al = first_k(s, gthr, 3)
    delta = onset - al
    print(f"u{u}  告警窗 {al}（寿命 {al/len(s)*100:.1f}%）  差值 {delta:+d} 窗  "
          f"{delta*SEG:+.2f} h  健康越线 {np.mean(s[:onset]>gthr)*100:.2f}%  "
          f"窗数比 {(onset-al)/max(onset,1):.3f}")
