import pdfplumber, re
p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.pdf"
with pdfplumber.open(p) as pdf:
    print("总页数", len(pdf.pages))
    resid, chap, toc = [], {}, []
    for i, page in enumerate(pdf.pages, 1):
        t = page.extract_text() or ""
        flat = t.replace(" ", "").replace("\u3000", "")
        if "本节小结" in flat:
            resid.append(i)
        for c in range(1, 7):
            m = re.search(rf"第{c}章", flat)
            if m and c not in chap and i > 5:
                head = flat[:40]
                if re.match(rf"第{c}章", head) or ("章" in head and "目录" not in head and len(flat) < 300):
                    chap[c] = i
        if "目录" in flat[:20] or flat.startswith("目"):
            toc.append(i)
    print("残留 本节小结 的页:", resid if resid else "无")
    print("各章起始页:", chap)
    print("目录相关页:", toc)
