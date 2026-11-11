import pdfplumber
p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\燃机资料\基于数据和模型的燃机人工智能（ai）数据分析系统开发项目总体研究方案设计报告.pdf"
with pdfplumber.open(p) as pdf:
    print("页数", len(pdf.pages))
    for i, pg in enumerate(pdf.pages, 1):
        imgs = len(pg.images)
        t = (pg.extract_text() or "").replace("\n", " ")[:60]
        print(f"p{i:>3} 图{imgs} | {t}")
