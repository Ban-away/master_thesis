# -*- coding: utf-8 -*-
# 第十一批：仅调整摘要关键词前间距，保留全部摘要内容。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
pairs = [
    ("""\\renewenvironment{keywords}{%
    \\vspace{1\\baselineskip}\\par""", """\\renewenvironment{keywords}{%
    \\vspace{-8pt}\\par"""),
    ("""\\renewenvironment{engkeywords}{%
    \\vspace{1\\baselineskip}\\par""", """\\renewenvironment{engkeywords}{%
    \\vspace{-8pt}\\par"""),
]
bad = [(i, s.count(o)) for i, (o, n) in enumerate(pairs, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_keywords_spacing_b11")
for old, new in pairs:
    s = s.replace(old, new)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：仅调整中英文关键词前间距")
