# -*- coding: utf-8 -*-
"""从 Zotero JSON 生成 BibTeX（修正：字段逗号、空字段补全、类型归位）。"""
import io, json, re

JS = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\zotero_all.json"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\new_refs.bib"

SEL = [
    (3877, "liang2024foundation"),
    (3884, "kottapalli2025foundation"),
    (3984, "munir2019deepant"),
    (3988, "garg2022evaluation"),
    (3899, "yan2019combustor"),
    (4040, "han2024helicopter"),
    (3913, "paparrizos2026guide"),
    (3917, "yan2024transfer"),
    (3921, "ares2026gnnreview"),
    (4028, "pascanu2013difficulty"),
    (3775, "wadinger2024changepoint"),
    (3779, "alamir2024model"),
    (3802, "dong2023simmtm"),
    (3804, "lee2023soft"),
    (3807, "ekambaram2023tsmixer"),
    (3852, "ma2026steam"),
    (3855, "wang2025weld"),
    (3857, "hasanlu2025sensor"),
    (3861, "qu2024mfgan"),
    (3876, "khaleghi2013multisensor"),
    (3789, "chen2022graphstructure"),
    (3794, "jo2024edge"),
    (3863, "krasnikov2026unsupervised"),
    (3867, "augusti2024imad"),
    (3842, "pearson2026cocai"),
    (3835, "angelopoulos2023conformal"),
    (24, "zhang2024llmts"),
    (28, "chen2023longsequence"),
    (111, "zeng2023dlinear"),
]

# 人工补正（依据 Crossref 官方元数据）
OVR = {
    3877: {"booktitle": "Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining"},
    4028: {"booktitle": "Proceedings of the 30th International Conference on Machine Learning"},
    3842: {"booktitle": "Lecture Notes in Computer Science"},
    3802: {"_type": "inproceedings", "booktitle": "Advances in Neural Information Processing Systems 36", "year": "2023"},
    3867: {"_type": "misc", "howpublished": "Zenodo, DOI:10.5281/zenodo.12665499"},
    4040: {"_type": "inproceedings", "booktitle": "Proceedings of the Annual Conference of the PHM Society"},
    3913: {"booktitle": "Proceedings of the ACM International Conference on Web Search and Data Mining"},
    24: {"booktitle": "Proceedings of the 33rd International Joint Conference on Artificial Intelligence"},
    3804: {"howpublished": "arXiv:2312.16424"},
}

d = {int(r["itemID"]): r for r in json.load(io.open(JS, encoding="utf-8"))}


def esc(s):
    if not s:
        return ""
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")]:
        s = s.replace(a, b)
    return s


def fmt_authors(authors):
    out = []
    for a in authors:
        p = a.split()
        out.append(esc(p[-1]) + ", " + " ".join(esc(x) for x in p[:-1]) if len(p) > 1 else esc(p[0]))
    return " and ".join(out)


def pages(p):
    if not p:
        return ""
    p = p.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"(\d+)-(\d+)", r"\1--\2", p, count=1)


def emit(kind, fields):
    body = []
    for k, v in fields:
        if v:
            body.append(f"  {k:<9s} = {{{v}}},")
    if body:
        body[-1] = body[-1][:-1]
    return body


lines, keys = [], []
for iid, key in SEL:
    r = d.get(iid)
    if not r:
        print("MISS", iid)
        continue
    o = OVR.get(iid, {})
    t = o.get("_type", r["type"])
    year = o.get("year") or (r.get("date") or "")[:4]
    title = esc(r.get("title", ""))
    doi = r.get("DOI", "")
    vol = r.get("volume", "")
    num = r.get("issue") or r.get("number") or ""
    pg = pages(r.get("pages", ""))
    au = fmt_authors(r.get("authors", []))
    bt = o.get("booktitle") or r.get("conferenceName") or r.get("publicationTitle") or r.get("bookTitle") or ""

    if t == "journalArticle":
        kind = "article"
        f = [("author", au), ("title", title), ("journal", esc(o.get("journal") or r.get("publicationTitle", ""))),
             ("year", year), ("volume", vol), ("number", num), ("pages", pg), ("doi", doi)]
    elif t == "conferencePaper":
        kind = "inproceedings"
        f = [("author", au), ("title", title), ("booktitle", esc(bt)), ("year", year), ("pages", pg), ("doi", doi)]
    elif t == "inproceedings":
        kind = "inproceedings"
        f = [("author", au), ("title", title), ("booktitle", esc(bt)), ("year", year), ("pages", pg), ("doi", doi)]
    elif t == "preprint":
        kind = "misc"
        m = re.search(r"arXiv\.([0-9]{4}\.[0-9]{4,5})", doi)
        hp = o.get("howpublished") or (f"arXiv:{m.group(1)}" if m else esc(doi))
        f = [("author", au), ("title", title), ("howpublished", hp), ("year", year)]
    elif t == "bookSection":
        kind = "incollection"
        f = [("author", au), ("title", title), ("booktitle", esc(bt)), ("year", year),
             ("publisher", esc(r.get("publisher", ""))), ("pages", pg), ("doi", doi)]
    else:
        kind = "misc"
        f = [("author", au), ("title", title), ("howpublished", o.get("howpublished") or esc(r.get("publisher", ""))),
             ("year", year), ("doi", doi)]

    lines.append(f"@{kind}{{{key},\n" + "\n".join(emit(kind, f)) + "\n}\n")
    keys.append((key, year, title[:66]))

io.open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("生成条目:", len(lines))
for k in keys:
    print("  ", k[0], "|", k[1], "|", k[2])
