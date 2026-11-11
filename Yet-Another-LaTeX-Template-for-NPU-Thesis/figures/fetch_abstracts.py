# -*- coding: utf-8 -*-
"""抓取新增文献的摘要，用于核对正文引用描述是否与原文一致。"""
import io, json, re, time, urllib.request, os, sys

BIB = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
NEW = """jardine2006 khaleghi2013multisensor chandola2009 hodge2004 goldstein2016 ruff2021
killick2012 wadinger2024changepoint alamir2024model krasnikov2026unsupervised
lei2020 fink2020 park2018 munir2019deepant hundman2018 ahmad2017 su2019 audibert2020
zhang2019madgan zhao2020mtadgat chen2022graphstructure jo2024edge ares2026gnnreview
garg2022evaluation paparrizos2026guide saito2015 davis2006 yan2019combustor
han2024helicopter yan2024transfer qu2024mfgan ma2026steam wang2025weld hasanlu2025sensor
liang2024foundation kottapalli2025foundation chen2023longsequence zhang2024llmts
zeng2023dlinear ekambaram2023tsmixer dong2023simmtm lee2023soft angelopoulos2023conformal
pearson2026cocai augusti2024imad wu2018gn sun2016coral tzeng2017adda dietterich1998
hochreiter1997 pascanu2013difficulty zhou2021informer lecun2015 bengio2013""".split()

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) reference-check/1.0"}


def get(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception as e:
        return None


def parse_entries(s):
    out = []
    for e in re.split(r"\n@", s):
        m = re.search(r"\{([^,]+),", e)
        if not m:
            continue
        k = m.group(1).strip()
        if k not in NEW:
            continue
        doi = re.search(r"doi\s*=\s*\{([^}]*)\}", e, re.I)
        url = re.search(r"url\s*=\s*\{([^}]*)\}", e, re.I)
        out.append((k, doi.group(1).strip() if doi else "", url.group(1).strip() if url else ""))
    return out


def arxiv_id(u):
    m = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{3,5})", u)
    return m.group(1) if m else ""


def arxiv_abstract(aid):
    html = get("https://arxiv.org/abs/" + aid)
    if not html:
        return ""
    m = re.search(r'<meta name="citation_abstract" content="([^"]+)"', html)
    if m:
        return m.group(1)
    m = re.search(r'<blockquote class="abstract[^>]*>(.*?)</blockquote>', html, re.S)
    if m:
        t = re.sub(r"<[^>]+>", " ", m.group(1))
        t = re.sub(r"Abstract:\s*", "", t)
        return " ".join(t.split())
    return ""


def s2_abstract(doi):
    j = get("https://api.semanticscholar.org/graph/v1/paper/DOI:%s?fields=title,abstract" % doi)
    if not j:
        return ""
    try:
        d = json.loads(j)
        return (d.get("abstract") or "").strip()
    except Exception:
        return ""


def crossref_abstract(doi):
    j = get("https://api.crossref.org/works/%s" % doi)
    if not j:
        return ""
    try:
        d = json.loads(j)["message"]
        a = d.get("abstract") or ""
        return " ".join(re.sub(r"<[^>]+>", " ", a).split())
    except Exception:
        return ""


ents = parse_entries(io.open(BIB, encoding="utf-8").read())
print("条目数", len(ents))
res = {}
only = sys.argv[1:] if len(sys.argv) > 1 else None
for (k, doi, url) in ents:
    if only and k not in only:
        continue
    aid = arxiv_id(url)
    ab = ""
    src = ""
    if aid:
        ab = arxiv_abstract(aid)
        src = "arxiv:" + aid
    if not ab and doi:
        ab = s2_abstract(doi)
        src = "s2:" + doi
    if not ab and doi:
        ab = crossref_abstract(doi)
        src = "crossref:" + doi
    res[k] = {"src": src, "abs": ab}
    print(k, "|", src or "NONE", "|", (ab[:60].replace("\n", " ")))

old = {}
p = "abstracts.json"
if os.path.exists(p):
    try:
        old = json.load(io.open(p, encoding="utf-8"))
    except Exception:
        old = {}
old.update(res)
io.open(p, "w", encoding="utf-8").write(json.dumps(old, ensure_ascii=False, indent=1))
print("written abstracts.json")
