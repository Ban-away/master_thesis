# -*- coding: utf-8 -*-
"""把 u14 自标定阈值统一为复算值 0.7999（表、正文、图注三处）。"""
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_ars3"

with open(TEX, "r", encoding="utf-8") as f:
    s = f.read()

shutil.copyfile(TEX, BAK)

PATCHES = [
    # 表格单元
    (r"u14 & 45.0\% & 0.7920 & 0.68\% & 未触发 & --- \\",
     r"u14 & 45.0\% & 0.7999 & 0.68\% & 未触发 & --- \\"),
    # 正文叙述
    ("u14 因其健康段自身分数离散度大、$P_{99}$ 被抬到 0.792，退化段的分数增量始终不足以越过该门槛。",
     "u14 因其健康段自身分数离散度大、$P_{99}$ 被抬到 0.7999，退化段的分数增量始终不足以越过该门槛。"),
    # 图注
    ("u14 的自标定阈值为 0.792，全程未触发",
     "u14 的自标定阈值为 0.7999，全程未触发"),
]

for old, new in PATCHES:
    cnt = s.count(old)
    if cnt != 1:
        print("!! 原串出现 %d 次，非 1：%s" % (cnt, old[:70]))
        sys.exit(1)
    s = s.replace(old, new)

with open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已统一 u14 阈值 %d 处 -> 0.7999" % len(PATCHES))
print("备份:", BAK)

# 复查：全文不应再有 0.792
import re
res = re.findall(r"0\.792[0-9]?", s)
print("0.792 残留:", len(res), res)
