import pdfplumber, re
p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\yanputhesis-sample.pdf"
with pdfplumber.open(p) as pdf:
    print("总页数", len(pdf.pages))
    print("-" * 70)
    for i, pg in enumerate(pdf.pages, 1):
        t = pg.extract_text() or ""
        caps = [ln.strip() for ln in t.split("\n")
                if re.match(r"图\s*\d+\s*[\.\-‐]\s*\d+", ln.strip())]
        n_img = len(pg.images)
        if caps or n_img:
            print(f"p{i:>3}  图片元素{n_img:>2}")
            for c in caps:
                print(f"      {c[:78]}")
