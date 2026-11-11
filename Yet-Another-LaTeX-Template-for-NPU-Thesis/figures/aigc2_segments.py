# -*- coding: utf-8 -*-
"""把第二份报告的高/中块定位到 tex 的完整自然段，导出可改写的段落清单。
报告块常被截断（首尾是半句），故用 40 字滑窗检索段落。"""
import io, re, bisect, collections

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_blocks.txt"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_segments.txt"

def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)

with io.open(TEX, encoding="utf-8") as f:
    raw = f.read()

# 按空行切段落，记录行号范围
paras = []
pos = 0
lines = raw.split("\n")
cur_start, cur_buf = None, []
for i, ln in enumerate(lines, 1):
    if ln.strip() == "":
        if cur_buf:
            paras.append((cur_start, i - 1, "\n".join(cur_buf)))
            cur_start, cur_buf = None, []
    else:
        if cur_start is None:
            cur_start = i
        cur_buf.append(ln)
if cur_buf:
    paras.append((cur_start, len(lines), "\n".join(cur_buf)))

# 只保留正文段：排除纯命令块（表格、图、公式、章节命令）
def is_prose(t):
    s = t.strip()
    if not s:
        return False
    if s.startswith("\\begin{") or s.startswith("\\end{"):
        return False
    if re.match(r"\\(sub)*section|\\chapter|\\caption|\\label|\\includegraphics|\\item", s):
        return False
    cn = len(re.findall(r"[\u4e00-\u9fa5]", s))
    return cn >= 40

prose = [(a, b, t) for a, b, t in paras if is_prose(t)]
nidx = [norm(t) for _, _, t in prose]
print("总段落 %d，正文段 %d" % (len(paras), len(prose)))

# 读块
with io.open(BLK, encoding="utf-8") as f:
    s = f.read()
blocks = []
for m in re.finditer(r"### (\d+) \[([HM]) ([0-9.]+)%\]\n(.*?)(?=\n### |\Z)", s, re.S):
    no, lv, p, body = m.groups()
    blocks.append((int(no), lv, float(p), body.strip()))

hit = {}
miss = []
for no, lv, p, body in blocks:
    n = norm(body)
    if len(n) < 20:
        continue
    found = None
    # 滑窗 40 字，步长 20
    for i in range(0, max(1, len(n) - 40 + 1), 20):
        w = n[i:i+40]
        if len(w) < 20:
            break
        for pi, nt in enumerate(nidx):
            if w in nt:
                found = pi
                break
        if found is not None:
            break
    if found is None:
        miss.append((no, lv, p))
        continue
    a, b, t = prose[found]
    hit.setdefault(found, []).append((no, lv, p))

print("定位成功 %d 段（覆盖 %d 块），未定位 %d 块" % (
    len(hit), sum(len(v) for v in hit.values()), len(miss)))
print("未定位块:", ", ".join("%03d[%s %.1f]" % (a, b, c) for a, b, c in miss[:20]))

rows = []
for pi, v in hit.items():
    a, b, t = prose[pi]
    mx = max(x[2] for x in v)
    rows.append((a, b, mx, t, v))
rows.sort(key=lambda x: -x[2])

wsum = sum(len(re.findall(r"[\u4e00-\u9fa5]", r[3])) for r in rows)
print("命中段落 %d 段，合计 %d 汉字；其中 >=80%% 的段 %d 段" % (
    len(rows), wsum, sum(1 for r in rows if r[2] >= 80)))

with io.open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("# 第二份报告高/中块 → tex 完整段落（按概率降序）\n")
    f.write("# 共 %d 段 / %d 汉字\n\n" % (len(rows), wsum))
    for a, b, mx, t, v in rows:
        blocks_s = " ".join("%03d[%s%.0f]" % (x[0], x[1], x[2]) for x in v)
        f.write("=== L%d-L%d  max=%.1f  块:%s\n%s\n\n" % (a, b, mx, blocks_s, t))

print("\n已写出:", OUT)
