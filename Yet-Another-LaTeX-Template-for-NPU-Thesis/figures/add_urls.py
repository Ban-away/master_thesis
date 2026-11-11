# -*- coding: utf-8 -*-
"""给所有带 arXiv 编号的 @misc 条目补 url 字段（已补过的跳过）。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
s = io.open(P, encoding="utf-8").read()

entries = list(re.finditer(r"@misc\{([^,]+),((?:.|\n)*?)\n\}", s))
print("misc 条目数 =", len(entries))

items = []
for m in entries:
    key, body = m.group(1), m.group(2)
    if "url" in body:
        continue
    am = re.search(r"note\s*=\s*\{arXiv:([^}]+)\}", body)
    if not am:
        print("  skip(no arxiv note)", key)
        continue
    items.append((m.start(2), m.end(2), body, am.group(1), key))

new = s
for st, en, body, aid, key in reversed(items):
    b = body.rstrip()
    if not b.endswith(","):
        b += ","
    ins = b + "\n  url        = {https://arxiv.org/abs/" + aid + "}"
    new = new[:st] + ins + new[en:]
    print("  add url", key, aid)

io.open(P, "w", encoding="utf-8").write(new)
print("完成")
