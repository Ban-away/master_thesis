"""定位新插入图所在页，便于逐页目视复核。"""
import pypdf
import os

PDF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "yanputhesis-sample.pdf")
r = pypdf.PdfReader(PDF)
keys = ["七个补充子集", "九个随机种子", "十四通道重构误差", "阈值分位从 80",
        "气路截面分布", "物理类型构成"]
for i, p in enumerate(r.pages):
    t = p.extract_text() or ""
    for k in keys:
        if k in t:
            print("p%-4d %s" % (i + 1, k))
print("total pages", len(r.pages))
