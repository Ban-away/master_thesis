# -*- coding: utf-8 -*-
"""①找左侧越界（x0 过小）；②打印 Overfull 附近上下文定位表格。"""
import io, re
import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
LOG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.log"

print("===== 左/右越界检测（正文界 62~533pt） =====")
with pdfplumber.open(PDF) as pdf:
    for i, p in enumerate(pdf.pages, 1):
        ws = p.extract_words()
        left = [w for w in ws if w["x0"] < 50 and len(w["text"]) > 2]
        right = [w for w in ws if w["x1"] > 545]
        if left or right:
            info = []
            if left:
                info.append(f"LEFT x0={min(w['x0'] for w in left):.0f} :: " +
                            " / ".join(w["text"][:14] for w in sorted(left, key=lambda w: w["x0"])[:2]))
            if right:
                info.append(f"RIGHT x1={max(w['x1'] for w in right):.0f} :: " +
                            " / ".join(w["text"][:14] for w in sorted(right, key=lambda w: -w["x1"])[:2]))
            print(f"p{i} " + " | ".join(info))

print("\n===== Overfull \hbox 上下文 =====")
lines = io.open(LOG, encoding="utf-8", errors="replace").read().splitlines()
for i, l in enumerate(lines):
    if "Overfull \\hbox" in l:
        tail = [x for x in lines[max(0, i - 12):i] if x.strip()]
        print(f"-- {l.strip()[:100]}")
        print(f"   前文: {' '.join(t.strip()[:40] for t in tail[-3:])[:150]}")
