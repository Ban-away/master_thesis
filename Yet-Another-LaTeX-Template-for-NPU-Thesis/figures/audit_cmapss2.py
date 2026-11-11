# -*- test -*-
"""打印 cross_full_gpu2 的完整结构，核对 FD001 / FD004 各项指标。"""
import json

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据\all_experiment_data.json"
with open(P, encoding="utf-8") as f:
    d = json.load(f)

sub = d["cross_full_gpu2.json"]
print(json.dumps(sub, ensure_ascii=False, indent=2)[:4000])
