"""核验 n04 阈值权衡图上的 P99 操作点能否用论文数据复现（C0：F1 0.890 / R 0.845 / FPR 0.129）。"""
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\sq_analysis_data.npz"
d = np.load(P, allow_pickle=True)
print("keys:", list(d.keys()))
val = d["val_scores_max"].astype(float)
test = d["test_scores_max"].astype(float)
y = d["test_y"]
print("test_y unique:", np.unique(y)[:10], "shape", y.shape)
print("val n=%d test n=%d" % (len(val), len(test)))

thr = float(np.percentile(val, 99))
print("thr(P99 of val) = %.18f" % thr)
print("论文 C0 thr      = 0.0010165901621803641")
print("diff = %.3e" % abs(thr - 0.0010165901621803641))

def metrics(thr):
    pred = (test > thr).astype(int)
    tp = int(((pred == 1) & (y == 1)).sum())
    fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum())
    tn = int(((pred == 0) & (y == 0)).sum())
    P_ = tp / max(tp + fp, 1)
    R = tp / max(tp + fn, 1)
    F1 = 2 * P_ * R / max(P_ + R, 1e-12)
    FPR = fp / max(fp + tn, 1)
    return tp, fp, fn, tn, P_, R, F1, FPR

tp, fp, fn, tn, P_, R, F1, FPR = metrics(thr)
print("TP %d FP %d FN %d TN %d" % (tp, fp, fn, tn))
print("P=%.3f R=%.3f F1=%.3f FPR=%.3f" % (P_, R, F1, FPR))
print("论文 C0: TP 20020 FP 1287 FN 3681 TN 8704 / P 94.0%% R 84.5%% F1 0.890 FPR 12.9%%")

# 阈值扫描 P80 - P99.9，共 24 点（n04 用同一网格）
qs = np.linspace(80, 99.9, 24)
rows = []
for q in qs:
    t = float(np.percentile(val, q))
    m = metrics(t)
    rows.append((q, m[6], m[5], m[7]))
best = max(rows, key=lambda r: r[1])
print("扫描点数 %d，F1 最大点: P%.1f -> F1=%.3f R=%.3f FPR=%.3f" % (len(rows), best[0], best[1], best[2], best[3]))
for r in rows[::4]:
    print("  P%.1f  F1=%.3f  R=%.3f  FPR=%.3f" % r)
