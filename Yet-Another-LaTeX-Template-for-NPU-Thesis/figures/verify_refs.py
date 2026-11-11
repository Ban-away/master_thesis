# -*- coding: utf-8 -*-
"""用 Crossref + arXiv 官方接口核验待补文献的真实性（标题/年份/卷/页）。"""
import json, urllib.request, urllib.parse, io, time

CAND = [
    # (key, doi, 期望标题关键词)
    ("chandola2009", "10.1145/1541880.1541882", "anomaly detection: a survey"),
    ("ruff2021", "10.1109/JPROC.2021.3052449", "unifying review of deep and shallow anomaly detection"),
    ("goldstein2016", "10.1371/journal.pone.0152173", "comparative evaluation of unsupervised anomaly detection"),
    ("hodge2004", "10.1023/B:AIRE.0000045502.10941.a9", "survey of outlier detection methodologies"),
    ("roberts1959", "10.1080/00401706.1959.10489852", "control chart tests based on geometric moving averages"),
    ("killick2012", "10.1080/01621459.2012.737745", "optimal detection of changepoints"),
    ("park2018", "10.1109/LRA.2018.2801475", "multimodal anomaly detector"),
    ("su2019", "10.1145/3292500.3330672", "robust anomaly detection for multivariate time series"),
    ("audibert2020", "10.1145/3394486.3403392", "USAD"),
    ("hundman2018", "10.1145/3219819.3219845", "detecting spacecraft anomalies"),
    ("ren2019", "10.1145/3292500.3330779", "time-series anomaly detection service at microsoft"),
    ("ahmad2017", "10.1016/j.neucom.2017.04.070", "unsupervised real-time anomaly detection for streaming data"),
    ("zhang2019madgan", "10.1609/aaai.v33i01.33011409", "deep neural network for unsupervised anomaly detection"),
    ("zhao2020mtadgat", "10.1109/ICDM50108.2020.00093", "multivariate time-series anomaly detection via graph attention"),
    ("hochreiter1997", "10.1162/neco.1997.9.8.1735", "long short-term memory"),
    ("zhou2021informer", "10.1609/aaai.v35i12.17325", "informer"),
    ("zeng2023dlinear", "10.1609/aaai.v37i9.26317", "are transformers effective for time series forecasting"),
    ("challu2023nhits", "10.1609/aaai.v37i9.26366", "NHITS"),
    ("ioffe2015bn", "10.5555/3045118.3045160", "batch normalization"),
    ("wu2018gn", "10.1007/978-3-030-01261-8_1", "group normalization"),
    ("huang2017adain", "10.1109/ICCV.2017.335", "arbitrary style transfer"),
    ("volponi2014", "10.1115/1.4026375", "gas turbine engine health management"),
    ("jardine2006", "10.1016/j.ymssp.2005.09.012", "review on machinery diagnostics and prognostics"),
    ("lei2020", "10.1016/j.ymssp.2019.106587", "applications of machine learning to machine fault diagnosis"),
    ("fink2020", "10.1016/j.engappai.2020.103678", "potential, challenges and future directions for deep learning"),
    ("doel1994", "10.1115/1.2906801", "TEMPER"),
    ("sun2016coral", "10.1007/978-3-319-49409-8_35", "coral"),
    ("tzeng2017adda", "10.1109/CVPR.2017.316", "adversarial discriminative domain adaptation"),
    ("saito2015", "10.1371/journal.pone.0118432", "precision-recall plot"),
    ("davis2006", "10.1145/1143844.1143874", "relationship between precision-recall and ROC"),
    ("dietterich1998", "10.1162/089976698300017197", "approximate statistical tests"),
    ("lecun2015", "10.1038/nature14539", "deep learning"),
    ("bengio2013", "10.1109/TPAMI.2013.50", "representation learning"),
    ("zhou2022fedformer", "10.48550/arXiv.2201.12740", "fedformer"),
    ("liu2024timer", "10.48550/arXiv.2402.02368", "timer"),
]

ARXIV = [
    ("garza2023timegpt", "2310.03589"),
    ("ekambaram2023lagllama", "2310.08278"),
    ("shi2024timemoe", "2409.16040"),
    ("li2017adabn", "1603.04779"),
    ("ba2016layernorm", "1607.06450"),
    ("adams2007bocpd", "0710.3742"),
    ("oreshkin2020nbeats", "1905.11946"),
    ("higgins2017betavae", "1709.00550"),
]

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\verify_refs.txt", "w", encoding="utf-8")

for key, doi, kw in CAND:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "thesis-check/1.0 (mailto:student@example.com)"})
        d = json.load(urllib.request.urlopen(req, timeout=25))["message"]
        title = (d.get("title") or [""])[0]
        y = d.get("issued", {}).get("date-parts", [[None]])[0][0]
        vol, page = d.get("volume", ""), d.get("page", "")
        cont = (d.get("container-title") or [""])[0]
        ok = kw.split()[0].lower() in title.lower()
        line = f"{'OK ' if ok else 'CHK'} {key} | {y} | {title[:78]} | {cont[:34]} | v{vol} p{page}"
    except Exception as e:
        line = f"ERR {key} | {e}"
    print(line)
    out.write(line + "\n")
    time.sleep(0.3)

for key, aid in ARXIV:
    url = f"http://export.arxiv.org/api/query?id_list={aid}"
    try:
        xml = urllib.request.urlopen(url, timeout=25).read().decode("utf-8", "replace")
        import re
        t = re.search(r"<title>(.*?)</title>", xml[xml.find("<entry>"):xml.find("</entry>")], re.S)
        title = t.group(1).strip().replace("\n", " ") if t else "?"
        line = f"OK  {key} | arXiv:{aid} | {title[:88]}"
    except Exception as e:
        line = f"ERR {key} | {e}"
    print(line)
    out.write(line + "\n")
    time.sleep(0.3)

out.close()
print("done")
