# -*- coding: utf-8 -*-
"""图 3-2 caption 同步：条形 -> 点图（位置编码，截断轴不夸大小幅差异）。"""
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_capseed"

OLD = "右栏条形横轴自 0.82 起，非零基线）"
NEW = "右栏为点图，横轴虽自 0.82 起，位置编码不夸大小幅差异）"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

cnt = s.count(OLD)
if cnt != 1:
    print("锚点计数 =", cnt, "，终止")
    sys.exit(1)

if not shutil._samefile(TEX, BAK):
    try:
        shutil.copyfile(TEX, BAK)
    except Exception as e:
        print("备份失败", e)

s = s.replace(OLD, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：图 3-2 caption 已由条形改为点图表述")
