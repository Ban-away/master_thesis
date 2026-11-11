# -*- coding: utf-8 -*-
"""A：从 Crossref 抓 26 条已核验经典文献的全字段生成 BibTeX；B：核验 Zotero 条目 DOI 是否与标题吻合。"""
import urllib.request, urllib.parse, json, io, re, time

OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\extra_refs.bib"
RPT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\extra_refs_report.txt"

# (bibkey, DOI) —— 均已在上一轮 Crossref 核验中返回 OK
CLASSIC = [
    ("chandola2009", "10.1145/1541880.1541882"),
    ("ruff2021", "10.1109/JPROC.2021.3052449"),
    ("goldstein2016", "10.1371/journal.pone.0152173"),
    ("hodge2004", "10.1023/B:AIRE.0000045502.10941.a9"),
    ("killick2012", "10.1080/01621459.2012.737745"),
    ("park2018", "10.1109/LRA.2018.2801475"),
    ("su2019", "10.1145/3292500.3330672"),
    ("audibert2020", "10.1145/3394486.3403392"),
    ("hundman2018", "10.1145/3219819.3219845"),
    ("ahmad2017", "10.1016/j.neucom.2017.04.070"),
    ("zhang2019madgan", "10.1609/aaai.v33i01.33011409"),
    ("zhao2020mtadgat", "10.1109/ICDM50108.2020.00093"),
    ("hochreiter1997", "10.1162/neco.1997.9.8.1735"),
    ("zhou2021informer", "10.1609/aaai.v35i12.17325"),
    ("wu2018gn", "10.1007/978-3-030-01261-8_1"),
    ("jardine2006", "10.1016/j.ymssp.2005.09.012"),
    ("lei2020", "10.1016/j.ymssp.2019.106587"),
    ("fink2020", "10.1016/j.engappai.2020.103678"),
    ("sun2016coral", "10.1007/978-3-319-49409-8_35"),
    ("tzeng2017adda", "10.1109/CVPR.2017.316"),
    ("saito2015", "10.1371/journal.pone.0118432"),
    ("davis2006", "10.1145/1143844.1143874"),
    ("dietterich1998", "10.1162/089976698300017197"),
    ("lecun2015", "10.1038/nature14539"),
    ("bengio2013", "10.1109/TPAMI.2013.50"),
]

# Zotero 候选 (bibkey, itemID, doi, 标题片段)
ZOT = [
    ("liang2024foundation", 3877, "10.1145/3637528.3671451", "foundation models for time series analysis"),
    ("kottapalli2025foundation", 3884, "10.48550/arXiv.2504.04011", "foundation models for time series"),
    ("munir2019deepant", 3984, "10.1109/ACCESS.2018.2886457", "deepant"),
    ("garg2022evaluation", 3988, "10.1109/TNNLS.2021.3105827", "evaluation of anomaly detection"),
    ("yan2019combustor", 3899, "10.48550/arXiv.1908.09238", "gas turbine combustors"),
    ("han2024helicopter", 4040, "10.36001/phmconf.2024.v16i1.4186", "helicopter turbine engine health"),
    ("paparrizos2026guide", 3913, "10.1145/3773966.3777914", "comprehensive guide to time-series anomaly"),
    ("yan2024transfer", 3917, "10.1109/ACCESS.2023.3349132", "deep transfer learning for anomaly detection"),
    ("ares2026gnnreview", 3921, "10.1007/s10462-026-11532-7", "graph neural networks for anomaly detection"),
    ("pascanu2013difficulty", 4028, "", "difficulty of training recurrent"),
    ("wadinger2024changepoint", 3775, "10.48550/arXiv.2407.05976", "change-point detection in industrial"),
    ("alamir2024model", 3779, "10.48550/arXiv.2405.08349", "model-free unsupervised anomaly"),
    ("dong2023simmtm", 3802, "", "simmtm"),
    ("lee2023soft", 3804, "10.48550/arXiv.2312.16424", "soft contrastive learning"),
    ("ekambaram2023tsmixer", 3807, "10.1145/3580305.3599533", "tsmixer"),
    ("ma2026steam", 3852, "10.3390/en19071665", "steam turbine regulating-stage"),
    ("wang2025weld", 3855, "10.1007/s40194-024-01857-8", "weld penetration state"),
    ("hasanlu2025sensor", 3857, "10.21595/marc.2025.24728", "sensor data fusion and cutting tool"),
    ("qu2024mfgan", 3861, "10.3390/s24020637", "mfgan"),
    ("khaleghi2013multisensor", 3876, "10.1016/j.inffus.2011.08.001", "multisensor data fusion"),
    ("chen2022graphstructure", 3789, "10.1109/JIOT.2021.3100509", "learning graph structures with transformer"),
    ("jo2024edge", 3794, "10.1016/j.ins.2024.121062", "edge conditional node update"),
    ("krasnikov2026unsupervised", 3863, "10.48550/arXiv.2604.13928", "process-complex industrial time series"),
    ("augusti2024imad", 3867, "10.5281/zenodo.12665499", "imad-ds"),
    ("pearson2026cocai", 3842, "10.1007/978-3-032-05435-7_17", "cocai"),
    ("angelopoulos2023conformal", 3835, "10.48550/arXiv.2307.16895", "conformal pid control"),
    ("zhang2024llmts", 24, "", "large language models for time series"),
    ("chen2023longsequence", 28, "10.1016/j.inffus.2023.101819", "long sequence time-series forecasting"),
    ("zeng2023dlinear", 111, "10.1609/aaai.v37i9.26317", "are transformers effective"),
]


def esc(s):
    if not s:
        return ""
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("\\", "")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$")]:
        s = s.replace(a, b)
    return s


def get(doi):
    u = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
    req = urllib.request.Request(u, headers={"User-Agent": "thesis-ref-check/1.0 (mailto:weixw@example.com)"})
    return json.load(urllib.request.urlopen(req, timeout=30))["message"]


def authors_of(m):
    out = []
    for a in m.get("author", [])[:12]:
        fam = a.get("family") or a.get("name") or ""
        giv = a.get("given") or ""
        if fam and giv:
            out.append(f"{esc(fam)}, {esc(giv)}")
        elif fam:
            out.append(esc(fam))
        elif "name" in a:
            out.append(esc(a["name"]))
    return " and ".join(out)


rpt = io.open(RPT, "w", encoding="utf-8")
bib = []

for key, doi in CLASSIC:
    try:
        m = get(doi)
    except Exception as e:
        rpt.write(f"ERR  {key} {doi} {e}\n")
        continue
    title = esc((m.get("title") or [""])[0])
    cont = (m.get("container-title") or [""])[0]
    typ = m.get("type", "")
    year = (m.get("issued", {}).get("date-parts", [[None]])[0] or [None])[0]
    vol, pg = m.get("volume", ""), m.get("page", "").replace("-", "--")
    num = m.get("issue", "") or m.get("article-number", "")
    rpt.write(f"OK   {key} | {year} | {title[:70]} | {cont[:40]} | v{vol} p{pg}\n")

    if typ in ("proceedings-article",) or "Proceedings" in cont or "Conference" in cont:
        f = [("author", authors_of(m)), ("title", title), ("booktitle", esc(cont)), ("year", year),
             ("pages", pg), ("doi", doi)]
        kind = "inproceedings"
    elif typ == "book-chapter":
        f = [("author", authors_of(m)), ("title", title), ("booktitle", esc(cont)), ("year", year),
             ("pages", pg), ("doi", doi)]
        kind = "incollection"
    else:
        f = [("author", authors_of(m)), ("title", title), ("journal", esc(cont)), ("year", year),
             ("volume", vol), ("number", num), ("pages", pg), ("doi", doi)]
        kind = "article"
    body = []
    for k, v in f:
        if v:
            body.append(f"  {k:<9s} = {{{v}}},")
    if body:
        body[-1] = body[-1][:-1]
    bib.append(f"@{kind}{{{key},\n" + "\n".join(body) + "\n}")
    time.sleep(0.25)

# Zotero 条目：仅核验，元数据取自 user library
rpt.write("\n===== Zotero 候选 DOI 核验 =====\n")
for key, iid, doi, frag in ZOT:
    if not doi or not doi.startswith("10.") or "arXiv" in doi or "zenodo" in doi:
        rpt.write(f"SKIP {key} (no crossref DOI) item={iid}\n")
        continue
    try:
        m = get(doi)
        t = ((m.get("title") or [""])[0]).lower()
        ok = any(w in t for w in frag.split()[:3])
        rpt.write(f"{'OK ' if ok else 'CHK'}  {key} | {(m.get('issued',{}).get('date-parts',[[None]])[0] or [None])[0]} | {t[:70]}\n")
    except Exception as e:
        rpt.write(f"ERR  {key} {doi} {e}\n")
    time.sleep(0.25)

io.open(OUT, "w", encoding="utf-8").write("\n\n".join(bib) + "\n")
rpt.close()
print("classic bib entries:", len(bib))
