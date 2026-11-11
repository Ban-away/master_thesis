# -*- coding: utf-8 -*-
"""定位 PDF 中所有图/表标题所在页码，便于抽页目检。"""
import io, re, json

try:
    import pdfplumber
except ImportError:
    raise SystemExit("need pdfplumber")

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
out = []
with pdfplumber.open(PDF) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        t = page.extract_text() or ""
        for line in t.splitlines():
            m = re.match(r"^\s*([图表])\s*(\d+)[-.．]\s*(\d+)", line)
            if m:
                out.append((i, m.group(0).strip()[:60]))

for p, s in out:
    print(f"p{p}\t{s}")
print("TOTAL", len(out))
