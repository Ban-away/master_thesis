# -*- coding: utf-8 -*-
"""核验 Zotero 中无 Crossref DOI 的 arXiv/会议条目：抓 arxiv.org/abs 页面标题比对。"""
import urllib.request, re, io, time

CHK = [
    ("kottapalli2025foundation", "2504.04011", "Foundation Models for Time Series: A Survey"),
    ("yan2019combustor", "1908.09238", "Accurate and Reliable Anomaly Detection for Gas Turbine Combustors"),
    ("wadinger2024changepoint", "2407.05976", "Change-Point Detection in Industrial Data Streams"),
    ("alamir2024model", "2405.08349", "Model-Free Unsupervised Anomaly Detection Framework"),
    ("lee2023soft", "2312.16424", "Soft Contrastive Learning for Time Series"),
    ("krasnikov2026unsupervised", "2604.13928", "Unsupervised Anomaly Detection in Process-Complex Industrial Time Series"),
    ("angelopoulos2023conformal", "2307.16895", "Conformal PID Control for Time Series Prediction"),
]

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\arxiv_check.txt", "w", encoding="utf-8")

for key, aid, frag in CHK:
    try:
        req = urllib.request.Request("https://arxiv.org/abs/" + aid,
                                     headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
        m = re.search(r'<meta name="citation_title" content="([^"]+)"', html)
        t = m.group(1) if m else "(no title tag)"
        ok = all(w.lower() in t.lower() for w in frag.split()[:2])
        out.write(f"{'OK ' if ok else 'CHK'} {key} arXiv:{aid} | {t[:96]}\n")
    except Exception as e:
        out.write(f"ERR {key} arXiv:{aid} | {e}\n")
    time.sleep(0.5)

# 无 arXiv 的会议/数据集条目，仅登记以便人工判断
out.write("\n以下条目无 Crossref DOI 且非 arXiv，无法在线核验（来自用户 Zotero 库）：\n")
for k in ["dong2023simmtm (NeurIPS 2023)", "augusti2024imad (Zenodo 数据集)",
          "zhang2024llmts (IJCAI 2024)", "pascanu2013difficulty (ICML 2013)"]:
    out.write("  - " + k + "\n")
out.close()
print("ok")
