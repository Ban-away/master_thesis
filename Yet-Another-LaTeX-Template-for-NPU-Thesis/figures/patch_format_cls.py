# -*- coding: utf-8 -*-
# 版式修正第1批：封面分类号 O242 -> TP183（中图法：人工神经网络，经图书馆编目核实）。
import io
import shutil
import sys

CLS = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis.cls"
PAIRS = [
    ("{分   \\hfill    类    \\hfill   号} & O242      \\\\ \\hline",
     "{分   \\hfill    类    \\hfill   号} & TP183     \\\\ \\hline"),
]
with io.open(CLS, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(CLS, CLS + ".bak_format_b1")
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(CLS, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：cls分类号 %d 处完成" % len(PAIRS))
