# -*- coding: utf-8 -*-
"""核验两条标题被截断的条目真实全称。"""
import json, urllib.request, io

DOIS = {
    "10.1145/3394486.3403392": "audibert2020",
    "10.1145/1541880.1541882": "chandola2009",
}

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\title_check.txt", "w", encoding="utf-8")
for doi, key in DOIS.items():
    try:
        req = urllib.request.Request("https://api.crossref.org/works/" + doi, headers={"User-Agent": "biblio-check/1.0"})
        d = json.load(urllib.request.urlopen(req, timeout=30))["message"]
        out.write(f"{key} | DOI={doi}\n  title={d.get('title')}\n  container={d.get('container-title')}\n  year={d.get('published', {}).get('date-parts')}\n  page={d.get('page')}\n  vol={d.get('volume')}\n\n")
    except Exception as e:
        out.write(f"{key} | DOI={doi} ERROR {e}\n\n")
out.close()
print("done")
