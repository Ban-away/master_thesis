# -*- coding: utf-8 -*-
"""输出残留词的上下文，便于精确判断。"""
import io
import re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

with io.open(TEX, "r", encoding="utf-8") as f:
    s = f.read()

for w in ["性能下降", "负面结果", "失效场景", "失效"]:
    print("=" * 60)
    print("【%s】" % w)
    for m in re.finditer(re.escape(w), s):
        a = max(0, m.start() - 45)
        b = min(len(s), m.end() + 45)
        line = s[:m.start()].count("\n") + 1
        ctx = s[a:b].replace("\n", " ")
        print("  L%-5d …%s…" % (line, ctx))
