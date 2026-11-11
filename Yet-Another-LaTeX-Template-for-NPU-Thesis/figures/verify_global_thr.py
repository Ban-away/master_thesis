# -*- coding: utf-8 -*-
"""复核 5.6 节全局阈值口径：k=3 首告警落点与健康段越线率。"""
import json
import numpy as np

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, "r", encoding="utf-8") as f:
    d = json.load(f)

DD = d["detection_delay.json"]
us = DD["unit_scores"]
thr_g = float(DD["threshold"])
print("全局阈值 P99 = %.6f\n" % thr_g)

# 论文 L1917 断言
PAPER = {"11": (0.9, 9.06), "14": (2.5, 27.91), "15": (3.4, 13.23), "20": (2.0, 11.06)}

print("%-5s %-10s %-10s %-10s %-10s" % ("机组", "首告警%", "论文%", "越线率%", "论文%"))
print("-" * 56)
for u, name in [("11", "u11"), ("14", "u14"), ("15", "u15"), ("20", "u20")]:
    obj = us[u]
    s = np.asarray(obj["scores"], dtype=float)
    w = np.asarray(obj["wt"], dtype=float)
    life = w.max()
    onset_t = float(obj["t_s"])

    # 全局阈值下 k=3 首告警
    run, alert_t = 0, None
    for i in range(len(s)):
        if s[i] > thr_g:
            run += 1
            if run == 3:
                alert_t = w[i]
                break
        else:
            run = 0
    alert_pct = alert_t / life * 100 if alert_t is not None else float("nan")

    healthy = w < onset_t
    rate = (s[healthy] > thr_g).sum() / healthy.sum() * 100

    print("%-5s %9.2f  %9.1f  %9.2f  %9.2f" % (name, alert_pct, PAPER[u][0], rate, PAPER[u][1]))
