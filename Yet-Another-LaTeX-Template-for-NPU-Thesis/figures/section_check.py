# -*- coding: utf-8 -*-
"""扫描 tex：找出标题后立即跟另一个标题的空节（无正文），并列出各节小结位置。"""
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\section_check.txt"

with open(TEX, encoding="utf-8") as f:
    lines = f.readlines()

head_re = re.compile(r"\\(chapter|section|subsection)(\[[^\]]*\])?\{")
items = []
for i, ln in enumerate(lines):
    m = head_re.search(ln)
    if m and not ln.lstrip().startswith("%"):
        items.append((i + 1, m.group(1), ln.strip()))

# 对每个标题，检查到下一个标题之间是否有非空、非注释、非命令型正文
def body_len(start_idx, end_idx):
    n = 0
    for j in range(start_idx, end_idx):
        s = lines[j].strip()
        if not s or s.startswith("%"):
            continue
        if re.match(r"\\(label|index|nomenclature|addcontentsline|chaptermark|vspace|setlength|renewcommand|phantomsection)", s):
            continue
        if s.startswith("\\begin{") or s.startswith("\\end{"):
            continue
        n += len(s)
    return n

report = []
for k, (lineno, kind, title) in enumerate(items):
    end = items[k + 1][0] - 1 if k + 1 < len(items) else len(lines)
    b = body_len(lineno, end)
    if b < 40:
        report.append(f"EMPTY-ish [{kind}] line {lineno}: {title}   body_chars={b}")

report.append("")
report.append("=== subsection 小结 清单 ===")
for lineno, kind, title in items:
    if "本节小结" in title or "本章小结" in title:
        report.append(f"line {lineno} [{kind}] {title}")

report.append("")
report.append(f"总标题数={len(items)}")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(report))
