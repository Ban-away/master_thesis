# -*- coding: utf-8 -*-
"""统计每页文字量与图片数量，定位半空白页。不修改任何文件。"""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import pdfplumber

PDF = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"

rows = []
with pdfplumber.open(PDF) as pdf:
    for i, page in enumerate(pdf.pages, 1):
        txt = page.extract_text() or ""
        nchar = len(txt.replace(" ", "").replace("\n", ""))
        nimg = len(page.images)
        # 文本区域的底部位置，粗略判断页面填充率
        bottom = 0
        for line in page.extract_text_lines():
            bottom = max(bottom, line["bottom"])
        rows.append({"page": i, "chars": nchar, "images": nimg,
                     "text_bottom": round(bottom, 1), "height": round(page.height, 1)})

print(json.dumps(rows, ensure_ascii=False))

with open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\page_density.json",
          "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)
