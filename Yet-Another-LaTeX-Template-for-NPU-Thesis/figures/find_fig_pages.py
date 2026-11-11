import pdfplumber
p = "yanputhesis-sample.pdf"
keys = ["燃机典型退化形式的传导路径", "十一种方法的综合得分", "五个消融配置的综合得分", "八个 N-CMAPSS 子集的三项指标"]
with pdfplumber.open(p) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        t = page.extract_text() or ""
        for k in keys:
            if k in t.replace(" ", ""):
                print(f"p{i}: {k}")
