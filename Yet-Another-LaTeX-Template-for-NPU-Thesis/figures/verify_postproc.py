# -*- coding: utf-8 -*-
"""用中期考核 npz 复算判据层改进 A1/A3/C1/C2，核对论文表 tab:postprocessing。"""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import roc_auc_score

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\sq_analysis_data.npz"
z = np.load(P, allow_pickle=True)

val_sq = z["val_sq_sensor"]
val_conds = z["val_conds"]
val_max = z["val_scores_max"]
test_sq = z["test_sq_sensor"]
test_conds = z["test_conds"]
test_max = z["test_scores_max"]
test_y = z["test_y"].astype(int)
test_yl = z["test_yl"].astype(int)


def metrics(scores, y, yl, thr):
    pred = scores > thr
    TP = int(np.sum(pred & (y == 1)))
    FP = int(np.sum(pred & (y == 0)))
    FN = int(np.sum(~pred & (y == 1)))
    TN = int(np.sum(~pred & (y == 0)))
    prec = TP / (TP + FP) if TP + FP else 0
    rec = TP / (TP + FN) if TP + FN else 0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
    fpr = FP / (FP + TN) if FP + TN else 0
    acc = (TP + TN) / (TP + FP + FN + TN)
    return dict(f1=f1, fpr=fpr, acc=acc, prec=prec, rec=rec)


def comp(scores, thr):
    m = metrics(scores, test_y, test_yl, thr)
    auc_l = roc_auc_score(test_yl, scores)
    auc_f = roc_auc_score(test_y, scores)
    return (auc_l + auc_f + m["f1"] + m["acc"] + (1 - m["fpr"])) / 5, m, auc_l


# 基准
thr_base = np.percentile(val_max, 99)
base, mb, aul_b = comp(test_max, thr_base)
print("基准(max_P99)        综合=%.4f  F1=%.4f  FPR=%.4f  AUC_l=%.4f" % (base, mb["f1"], mb["fpr"], aul_b))

# A1 逆误差加权
w = 1.0 / (val_sq.mean(axis=0) + 1e-8)
w = w / w.sum()
s1 = (test_sq * w[None, :]).sum(axis=1)
v1 = (val_sq * w[None, :]).sum(axis=1)
t1 = np.percentile(v1, 99)
c1_, m1, a1 = comp(s1, t1)
print("A1 逆误差加权        综合=%.4f  变化=%+.4f  (论文 -0.048)" % (c1_, c1_ - base))

# A3 方差归一化
sd = val_sq.std(axis=0) + 1e-8
s3 = (test_sq / sd[None, :]).mean(axis=1)
v3 = (val_sq / sd[None, :]).mean(axis=1)
t3 = np.percentile(v3, 99)
c3_, m3, a3 = comp(s3, t3)
print("A3 方差归一化        综合=%.4f  变化=%+.4f  (论文 -0.092)" % (c3_, c3_ - base))

# C1 K 均值五簇分簇 P99（作用在 max 分数上）
km = KMeans(n_clusters=5, random_state=42, n_init=10).fit(np.vstack([val_conds, test_conds]))
cv = km.predict(val_conds)
ct = km.predict(test_conds)
thr_c = np.full(5, thr_base)
for c in range(5):
    mk = cv == c
    if mk.sum() > 10:
        thr_c[c] = np.percentile(val_max[mk], 99)
pred_thr = thr_c[ct]
m_c1 = metrics(test_max, test_y, test_yl, 0)  # 占位
# 用逐窗阈值重算
pred = test_max > pred_thr
TP = int(np.sum(pred & (test_y == 1))); FP = int(np.sum(pred & (test_y == 0)))
FN = int(np.sum(~pred & (test_y == 1))); TN = int(np.sum(~pred & (test_y == 0)))
prec = TP / (TP + FP) if TP + FP else 0
rec = TP / (TP + FN) if TP + FN else 0
f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
fpr = FP / (FP + TN) if FP + TN else 0
acc = (TP + TN) / (TP + FP + FN + TN)
auc_l = roc_auc_score(test_yl, test_max)
auc_f = roc_auc_score(test_y, test_max)
c_c1 = (auc_l + auc_f + f1 + acc + (1 - fpr)) / 5
print("C1 五簇分簇 P99      综合=%.4f  变化=%+.4f  (论文 -0.002)" % (c_c1, c_c1 - base))

# C2 = A3 分数 + 分簇阈值
cv2 = km.predict(val_conds); ct2 = km.predict(test_conds)
thr_c2 = np.full(5, t3)
for c in range(5):
    mk = cv2 == c
    if mk.sum() > 10:
        thr_c2[c] = np.percentile(v3[mk], 99)
pred2 = s3 > thr_c2[ct2]
TP = int(np.sum(pred2 & (test_y == 1))); FP = int(np.sum(pred2 & (test_y == 0)))
FN = int(np.sum(~pred2 & (test_y == 1))); TN = int(np.sum(~pred2 & (test_y == 0)))
prec = TP / (TP + FP) if TP + FP else 0
rec = TP / (TP + FN) if TP + FN else 0
f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
fpr = FP / (FP + TN) if FP + TN else 0
acc = (TP + TN) / (TP + FP + FN + TN)
auc_l2 = roc_auc_score(test_yl, s3)
auc_f2 = roc_auc_score(test_y, s3)
c_c2 = (auc_l2 + auc_f2 + f1 + acc + (1 - fpr)) / 5
print("C2 A3+分簇阈值       综合=%.4f  变化=%+.4f  (论文 -0.071)" % (c_c2, c_c2 - base))
