# -*- coding: utf-8 -*-
"""复算 5.6 节表 5-13 全部单元格，与论文逐项对照。"""
import json
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

us = d["detection_delay.json"]["unit_scores"]
UNITS = [("11", "u11", 30.2, 0.0217, 1.29, "35.6", 9.9),
         ("14", "u14", 45.0, 0.7920, 0.68, None, None),
         ("15", "u15", 32.4, 0.0120, 1.92, "40.9", 10.3),
         ("20", "u20", 24.4, 0.0048, 3.32, "15.0", -20.2)]

print("%-5s %-9s %-10s %-10s %-10s %-9s" % ("机组", "起点%", "自标定阈值", "健康段越线", "首告警%", "相对起点(h)"))
print("-" * 70)

report = {}
for u, name, p_onset, p_thr, p_rate, p_alert, p_lag in UNITS:
    obj = us[u]
    s = np.asarray(obj["scores"], dtype=float)
    w = np.asarray(obj["wt"], dtype=float)
    life = w.max()
    onset_t = float(obj["t_s"])

    # 前 5% 寿命健康窗口
    warm = w <= 0.05 * life
    if warm.sum() < 20:                     # 前 5% 窗口太少时回退到最少 20 窗
        warm = np.zeros(len(w), dtype=bool)
        warm[:20] = True
    thr = float(np.percentile(s[warm], 99))

    # 健康段越线率（起点之前）
    healthy = w < onset_t
    rate = float((s[healthy] > thr).sum()) / healthy.sum() * 100

    # k=3 连续确认，自标定窗口之后才开始计数
    alert_t = None
    run = 0
    last_idx = None
    for i in range(len(s)):
        if not warm[i]:
            if s[i] > thr:
                run += 1
                if run == 3:
                    alert_t = w[i]
                    last_idx = i
                    break
            else:
                run = 0
    alert_pct = (alert_t / life * 100) if alert_t is not None else None
    lag_h = ((alert_t - onset_t) / 3600.0) if alert_t is not None else None

    print("%-5s %7.1f   %10.4f   %8.2f%%   %-9s %s" % (
        name, onset_t / life * 100, thr, rate,
        ("%.1f" % alert_pct) if alert_pct is not None else "未触发",
        ("%+.1f" % lag_h) if lag_h is not None else "--"))
    report[name] = dict(thr=thr, rate=rate, alert=alert_pct, lag=lag_h, warm=int(warm.sum()))

print("\n--- 与论文表 5-13 对照 ---")
for (u, name, p_onset, p_thr, p_rate, p_alert, p_lag) in UNITS:
    r = report[name]
    ok_thr = abs(r["thr"] - p_thr) < 2e-3 or (p_thr != 0 and abs(r["thr"] - p_thr) / p_thr < 0.05)
    ok_rate = abs(r["rate"] - p_rate) < 0.15
    ok_alert = (r["alert"] is None and p_alert is None) or (
        r["alert"] is not None and p_alert is not None and abs(r["alert"] - float(p_alert)) < 1.0)
    ok_lag = (r["lag"] is None and p_lag is None) or (
        r["lag"] is not None and p_lag is not None and abs(r["lag"] - p_lag) < 1.5)
    flag = "OK " if (ok_thr and ok_rate and ok_alert and ok_lag) else "差异"
    print("%-4s %s 阈值 %.4f/%.4f  越线 %.2f/%.2f  告警 %s/%s  时差 %s/%s  (自标定窗 %d)" % (
        name, flag, r["thr"], p_thr, r["rate"], p_rate,
        ("%.1f" % r["alert"]) if r["alert"] is not None else "无", p_alert,
        ("%.1f" % r["lag"]) if r["lag"] is not None else "无", p_lag, r["warm"]))
