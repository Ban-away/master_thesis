# -*- coding: utf-8 -*-
"""核对正文中点名的英文作者与 reference.bib 的第一作者姓氏是否一致。
只输出「cite 前文出现 ASCII 人名」的条目，供逐条人工比对。"""
import io, re

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
tex = io.open(BASE + r"\yanputhesis-sample.tex", encoding="utf-8").read()
bib = io.open(BASE + r"\reference.bib", encoding="utf-8").read()

# 第一作者姓氏
first = {}
for e in bib.split("\n@"):
    m = re.match(r"\w+\{([^,]+),", e)
    if not m:
        continue
    k = m.group(1).strip()
    a = re.search(r"author\s*=\s*\{(.+?)\},", e, re.S)
    if not a:
        continue
    f = a.group(1).split(" and ")[0].strip()
    if "," in f:
        surname = f.split(",")[0].strip().lstrip("{")
    else:
        surname = f.split()[-1].strip("{}").strip()
    first[k] = surname

NAME = re.compile(r"[A-Z][a-zA-Z\-]{2,}")
STOP = {"Transformer", "Attention", "Anomaly", "PatchTST", "TimesNet", "iTransformer",
        "LSTM", "CNN", "VAE", "GAN", "USAD", "OmniAnomaly", "MSCRED", "MTAD", "DBSCAN",
        "Hampel", "DeepAnT", "SoftCLT", "Numenta", "Coral", "TensorFlow", "PyTorch",
        "CUSUM", "FiLM", "KL", "AUC", "ROC", "PR", "F1", "SRU", "GRU", "MLP", "GPT",
        "N-CMAPSS", "CMAPSS", "PHM", "IEEE", "Kaggle", "Zenodo", "arXiv", "ECL", "SWaT"}

lines = []
for m in re.finditer(r"\\cite\{([^}]*)\}", tex):
    keys = [k.strip() for k in m.group(1).split(",")]
    pre = tex[max(0, m.start() - 70):m.start()]
    names = [n for n in NAME.findall(pre) if n not in STOP]
    for k in keys:
        s = first.get(k, "?")
        lines.append("%-26s bib首作者=%-16s 前文人名=%s | %s" % (
            k, s, ("/".join(names) if names else "-"), pre[-45:].replace("\n", " ")))

io.open(BASE + r"\figures\author_audit.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("rows", len(lines))
