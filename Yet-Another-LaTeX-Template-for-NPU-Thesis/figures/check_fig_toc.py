import pdfplumber, re
p = "yanputhesis-sample.pdf"
keys = ["燃机典型退化形式的传导路径与通道响应",
        "十一种方法的综合得分",
        "五个消融配置的综合得分与组件移除后的得分损失",
        "八个N-CMAPSS子集的三项指标"]
with pdfplumber.open(p) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        t = (page.extract_text() or "").replace(" ", "").replace("\u3000", "")
        hit = [k for k in keys if k in t]
        if hit:
            print(f"p{i}: " + " | ".join(hit))
