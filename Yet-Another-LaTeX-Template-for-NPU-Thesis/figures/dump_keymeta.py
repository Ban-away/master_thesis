# -*- coding: utf-8 -*-
import io, re
s = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib", encoding="utf-8").read()
KEYS = ["zhang2019madgan", "chen2022graphstructure", "jo2024edge", "chen2023longsequence",
        "ares2026gnnreview", "ma2026steam", "wang2025weld", "augusti2024imad",
        "krasnikov2026unsupervised", "kottapalli2025foundation", "wadinger2024changepoint",
        "yan2019combustor", "paparrizos2026guide", "han2024helicopter", "hasanlu2025sensor",
        "garg2022evaluation", "pearson2026cocai", "qu2024mfgan", "ruff2021", "chen2022graphstructure"]
out = []
for e in s.split("\n@"):
    m = re.match(r"\w+\{([^,]+),", e)
    if not m:
        continue
    k = m.group(1).strip()
    if k not in KEYS:
        continue
    t = re.search(r"title\s*=\s*(.+)", e)
    a = re.search(r"author\s*=\s*(.+)", e)
    out.append("%-26s | T: %s\n%-26s | A: %s" % (
        k, (t.group(1)[:190] if t else "NA"), "", (a.group(1)[:110] if a else "NA")))
io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\keymeta.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(out))
