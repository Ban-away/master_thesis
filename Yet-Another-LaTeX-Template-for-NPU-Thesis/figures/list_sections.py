# -*- coding: utf-8 -*-
import io, re

p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(p, encoding="utf-8").read()
lines = s.split("\n")
out = io.open(p.replace("yanputhesis-sample.tex", "lines.txt"), "w", encoding="utf-8")
for i, l in enumerate(lines, 1):
    st = l.strip()
    if re.match(r"\\(chapter|section|subsection)", st) or st.startswith("\\begin{thebibliography}") or st.startswith("\\bibliography"):
        out.write(f"{i:5d} {st[:78]}\n")
out.close()
print("done")
