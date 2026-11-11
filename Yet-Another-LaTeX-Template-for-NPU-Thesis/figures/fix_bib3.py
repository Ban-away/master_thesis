# -*- coding: utf-8 -*-
"""修正 bib 中残留的 HTML 转义与需保护的专有名词缩写。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
s = io.open(P, encoding="utf-8").read()

n_amp = s.count("&amp;")
s = s.replace("&amp;", "\\&")
print("&amp; 替换:", n_amp)

FIX = [
    ("title     = {USAD}", "title     = {{USAD}}"),
    ("The Precision-Recall Plot Is More Informative than the ROC Plot", "The Precision-Recall Plot Is More Informative than the {ROC} Plot"),
    ("The relationship between Precision-Recall and ROC curves", "The relationship between Precision-Recall and {ROC} curves"),
]

bad = 0
for a, b in FIX:
    n = s.count(a)
    print(f"hits={n} :: {a[:50]}")
    if n != 1:
        bad += 1
        continue
    s = s.replace(a, b)

# 检查仍存在未转义的裸 & （排除 \&）
raw_amp = [m.start() for m in re.finditer("&", s) if s[max(0, m.start()-1):m.start()] != "\\"]
print("裸 & 数量:", len(raw_amp))
for i in raw_amp[:10]:
    print("   ...", s[max(0, i-40):i+20].replace("\n", " "))

if bad == 0:
    io.open(P, "w", encoding="utf-8").write(s)
    print("written")
else:
    print("有锚点失败，未写盘")
