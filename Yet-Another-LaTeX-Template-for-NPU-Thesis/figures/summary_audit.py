import io, re, sys

p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
lines = io.open(p, encoding="utf-8").read().splitlines()

rows = []
cur_ch = None
cur_sec = None
cur_sec_line = None
has_sum = False

def flush():
    global cur_sec, has_sum, cur_sec_line
    if cur_sec is not None:
        rows.append((cur_ch, cur_sec, "YES" if has_sum else "NO", cur_sec_line))
    cur_sec = None
    has_sum = False
    cur_sec_line = None

for i, ln in enumerate(lines, 1):
    m = re.match(r"\s*\\chapter\{(.+?)\}", ln)
    if m:
        flush()
        cur_ch = m.group(1)
        continue
    m = re.match(r"\s*\\section\{(.+?)\}", ln)
    if m:
        flush()
        cur_sec = m.group(1)
        cur_sec_line = i
        continue
    if re.match(r"\s*\\subsection\{本节小结\}", ln):
        has_sum = True
flush()

out = []
out.append("chapter\tsection\tjiexiaojie\tline")
for r in rows:
    out.append("\t".join(str(x) for x in r))
io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\summary_audit.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("done", len(rows))
