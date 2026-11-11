# -*- coding: utf-8 -*-
"""用中期考核 npz 复算判据层改进 A1/A3/C1/C2（不依赖 sklearn）。"""
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\sq_analysis_data.npz"
z = np.load(P, allow_pickle=True)

val_sq = z["val_sq_sensor"].astype(np.float64)
val_conds = z["val_conds"].astype(np.float64)
val_max = z["val_scores_max"].astype(np.float64)
test_sq = z["test_sq_sensor"].astype(np.float64)
test_conds = z["test_conds"].astype(np.float64)
test_max = z["test_scores_max"].astype(np.float64)
test_y = z["test_y"].astype(np.int64)
test_yl = z["test_yl"].astype(np.int64)


def auc(y, s):
    """Mann-Whitney AUC，等价 roc_auc_score。"""
    pos = s[y == 1]
    neg = s[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    # 用秩次法，避免 O(n^2)
    allv = np.concatenate([pos, neg])
    order = np.argsort(allv, kind="mergesort")
    ranks = np.empty(len(allv), dtype=np.float64)
    ranks[order] = np.arange(1, len(allv) + 1, dtype=np.float64)
    # 处理并列：按平均秩
    _, inv, cnt = np.unique(allv, return_inverse=True, return_counts=True)
    if (cnt > 1).any():
        sums = np.zeros(len(cnt))
        np.add.at(sums, inv, ranks)
        ranks = (sums / cnt)[inv]
    r_pos = ranks[:len(pos)].sum()
    return (r_pos - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def metrics(score, thr, y):
    pred = score > thr
    TP = int(np.sum(pred & (y == 1))); FP = int(np.sum(pred & (y == 0)))
    FN = int(np.sum(~pred & (y == 1))); TN = int(np.sum(~pred & (y == 0)))
    prec = TP / (TP + FP) if TP + FP else 0.0
    rec = TP / (TP + FN) if TP + FN else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    fpr = FP / (FP + TN) if FP + TN else 0.0
    acc = (TP + TN) / (TP + FP + FN + TN)
    return dict(f1=f1, fpr=fpr, acc=acc)


def composite(score, thr):
    m = metrics(score, thr, test_y)
    return (auc(test_yl, score) + auc(test_y, score) + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5


def kmeans(X, k=5, n_init=10, iters=100, seed=42):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        idx = rng.choice(len(X), k, replace=False)
        C = X[idx].copy()
        for _ in range(iters):
            d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
            lab = d.argmin(axis=1)
            newC = np.array([X[lab == j].mean(axis=0) if (lab == j).any() else C[j] for j in range(k)])
            if np.allclose(newC, C):
                C = newC
                break
            C = newC
        d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
        lab = d.argmin(axis=1)
        inertia = ((X - C[lab]) ** 2).sum()
        if best is None or inertia < best[0]:
            best = (inertia, lab, C)
    return best[1], best[2]


THR = 99.0
thr_base = np.percentile(val_max, THR)
base = composite(test_max, thr_base)
print("基准 max_P99            综合=%.4f" % base)

# A1
w = 1.0 / (val_sq.mean(axis=0) + 1e-8); w = w / w.sum()
s1 = (test_sq * w[None, :]).sum(axis=1)
t1 = np.percentile((val_sq * w[None, :]).sum(axis=1), THR)
c1 = composite(s1, t1)
print("A1 逆误差加权           综合=%.4f  变化=%+.4f   论文 -0.048" % (c1, c1 - base))

# A3
sd = val_sq.std(axis=0) + 1e-8
s3 = (test_sq / sd[None, :]).mean(axis=1)
v3 = (val_sq / sd[None, :]).mean(axis=1)
t3 = np.percentile(v3, THR)
c3 = composite(s3, t3)
print("A3 方差归一化           综合=%.4f  变化=%+.4f   论文 -0.092" % (c3, c3 - base))

# C1：五簇分簇阈值（作用在 max 分数）
lab_v, _ = kmeans(np.vstack([val_conds, test_conds]))
lv = lab_v[:len(val_conds)]
lt = lab_v[len(val_conds):]
thr_c = np.full(5, thr_base)
for c in range(5):
    mk = lv == c
    if mk.sum() > 10:
        thr_c[c] = np.percentile(val_max[mk], THR)
pred = test_max > thr_c[lt]
TP = int(np.sum(pred & (test_y == 1))); FP = int(np.sum(pred & (test_y == 0)))
FN = int(np.sum(~pred & (test_y == 1))); TN = int(np.sum(~pred & (test_y == 0)))
prec = TP / (TP + FP) if TP + FP else 0; rec = TP / (TP + FN) if TP + FN else 0
f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
fpr = FP / (FP + TN) if FP + TN else 0
acc = (TP + TN) / (TP + FP + FN + TN)
c_c1 = (auc(test_yl, test_max) + auc(test_y, test_max) + f1 + acc + (1 - fpr)) / 5
print("C1 五簇分簇 P99         综合=%.4f  变化=%+.4f   论文 -0.002" % (c_c1, c_c1 - base))

# C2 = A3 分数 + 分簇阈值
thr_c2 = np.full(5, t3)
for c in range(5):
    mk = lv == c
    if mk.sum() > 10:
        thr_c2[c] = np.percentile(v3[mk], THR)
pred2 = s3 > thr_c2[lt]
TP = int(np.sum(pred2 & (test_y == 1))); FP = int(np.sum(pred2 & (test_y == 0)))
FN = int(np.sum(~pred2 & (test_y == 1))); TN = int(np.sum(~pred2 & (test_y == 0)))
prec = TP / (TP + FP) if TP + FP else 0; rec = TP / (TP + FN) if TP + FN else 0
f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
fpr = FP / (FP + TN) if FP + TN else 0
acc = (TP + TN) / (TP + FP + FN + TN)
c_c2 = (auc(test_yl, s3) + auc(test_y, s3) + f1 + acc + (1 - fpr)) / 5
print("C2 A3+分簇阈值          综合=%.4f  变化=%+.4f   论文 -0.071" % (c_c2, c_c2 - base))
