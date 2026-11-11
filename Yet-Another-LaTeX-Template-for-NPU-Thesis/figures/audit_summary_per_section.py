# -*- coding: utf-8 -*-
"""逐节检查：每个 \\section 内是否含"本节小结"三级子节。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

SEC, CH, SUM = r"\section{", r"\chapter{", r"\subsection{本节小结}"

pos = sorted([i for i in range(len(s)) if s.startswith(SEC, i)] +
             [i for i in range(len(s)) if s.startswith(CH, i)] +
             [len(s)])

cur_ch = ""
for k in range(len(pos) - 1):
    head = s[pos[k]:pos[k] + 60]
    seg = s[pos[k]:pos[k + 1]]
    if head.startswith(CH):
        cur_ch = head[len(CH):head.index("}")]
        print(f"\n== {cur_ch}")
        continue
    if not head.startswith(SEC):
        continue
    title = head[len(SEC):head.index("}", len(SEC))]
    has = SUM in seg
    print(f"  {'OK  ' if has else 'MISS'} {title[:40]}")
