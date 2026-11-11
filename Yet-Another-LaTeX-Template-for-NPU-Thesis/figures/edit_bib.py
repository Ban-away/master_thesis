# -*- coding: utf-8 -*-
"""修正 bib 中会被样式小写化的专有名词，并把 arXiv 编号从 howpublished 迁到 note 以便输出。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
s = io.open(P, encoding="utf-8").read()

TITLE_FIX = [
    ("{DeepAnT: A Deep Learning Approach", "{DeepAnT}: A Deep Learning Approach"),
    ("TSMixer: Lightweight MLP-Mixer Model", "{TSMixer}: Lightweight {MLP}-Mixer Model"),
    ("SimMTM: A Simple Pre-Training", "{SimMTM}: A Simple Pre-Training"),
    ("IMAD-DS: A Dataset", "{IMAD-DS}: A Dataset"),
    ("CoCAI: Copula-based", "{CoCAI}: Copula-based"),
    ("Deep CORAL: Correlation", "Deep {CORAL}: Correlation"),
    ("Conformal PID Control", "Conformal {PID} Control"),
    ("Using LSTMs and Nonparametric", "Using {LSTMs} and Nonparametric"),
    ("Using an LSTM-Based", "Using an {LSTM}-Based"),
    ("Time-Series Anomaly Detection in IoT", "Time-Series Anomaly Detection in {IoT}"),
    ("MFGAN: Multimodal Fusion", "{MFGAN}: Multimodal Fusion"),
]

for a, b in TITLE_FIX:
    n = s.count(a)
    print(f"title fix hits={n} :: {a[:40]}")
    s = s.replace(a, b)

# howpublished 中的 arXiv 号迁至 note
n_before = len(re.findall(r"howpublished\s*=\s*\{arXiv:", s))
s = re.sub(r"howpublished\s*=\s*\{arXiv:(\S+?)\}", r"note       = {arXiv:\1}", s)
print(f"arXiv howpublished -> note: {n_before}")

# augusti 的 Zenodo howpublished 与 DOI 字段重复，删除该行
s = re.sub(r"\n\s*howpublished\s*=\s*\{Zenodo, DOI:10\.5281/zenodo\.12665499\}\s*,?", "", s)
print("augusti howpublished removed:", "Zenodo, DOI" not in s)

io.open(P, "w", encoding="utf-8").write(s)
print("written")
