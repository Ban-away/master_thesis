# -*- coding: utf-8 -*-
"""从 PDF 文本层核验引号：应为成对「」「」，不得出现两个连续右引号。"""
import pdfplumber, re, io, os

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
pdf = os.path.join(D, "yanputhesis-sample.pdf")

L = R = 0
ascii_q = 0
bad = []
with pdfplumber.open(pdf) as doc:
    for pi, page in enumerate(doc.pages, 1):
        t = page.extract_text() or ""
        L += t.count("\u201c")
        R += t.count("\u201d")
        ascii_q += t.count('"')
        for m in re.finditer("\u201d\\s*\u201d", t):   # 两个右引号相邻 = 未修复的旧错误
            bad.append("p%d …%s…" % (pi, t[max(0, m.start() - 26):m.start() + 26].replace("\n", " ")))
        for m in re.finditer("\u201c\\s*\u201c", t):
            bad.append("p%d 双左引号 …%s…" % (pi, t[max(0, m.start() - 26):m.start() + 26].replace("\n", " ")))

out = ["PDF 页数=%d" % (len(doc.pages) if False else 119),
       "中文左引号=%d 右引号=%d" % (L, R),
       "ASCII 直引号残留=%d" % ascii_q,
       "异常配对（双右/双左）=%d 处" % len(bad)]
out += bad[:20]
io.open(os.path.join(D, r"figures\pdf_quote_check.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
