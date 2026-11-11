# -*- coding: utf-8 -*-
import pdfplumber
P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
with pdfplumber.open(P) as pdf:
    # 1) 定位新图
    print("--- 搜『测点位置』 ---")
    for i, pg in enumerate(pdf.pages, 1):
        t = pg.extract_text() or ""
        if "测点位置" in t or "双转子涡扇发动机结构" in t:
            print(f"p{i}")
            for line in t.split("\n"):
                if "测点位置" in line or "双转子" in line or "图 2-" in line:
                    print("   ", line.strip())
    # 2) 目录末页
    print("\n--- 目录末页 p17 全文 ---")
    print((pdf.pages[16].extract_text() or "").strip()[:600])
    # 3) 目录首页条目抽样
    print("\n--- 目录首页 p13 前 25 行 ---")
    for line in (pdf.pages[12].extract_text() or "").split("\n")[:25]:
        print("   ", line.strip())
