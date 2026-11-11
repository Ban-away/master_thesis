import pdfplumber, re, glob, os
d = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文"
cands = glob.glob(os.path.join(d, "**", "*实施细则*pdf"), recursive=True)
print("候选规范文件:")
for c in cands:
    print(" ", c)
target = "D:\\Personal\\wxw\\西北工业大学\\学习\\0-毕业论文\\西北工业大学工程类专业学位研究生学位论文与申请学位实践成果实施细则（试行）\\《西北工业大学工程类专业学位研究生学位论文与申请学位实践成果实施细则（试行）》的通知.pdf"
with pdfplumber.open(target) as pdf:
    print("\n页数", len(pdf.pages))
    for i, pg in enumerate(pdf.pages, 1):
        t = (pg.extract_text() or "").replace("\n", " ")
        flag = ""
        for kw in ("附录", "缩略", "缩写", "前置", "目录", "编排", "符号"):
            if kw in t:
                flag += kw + " "
        print(f"p{i:>3} [{flag}] {t[:70]}")
