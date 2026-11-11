# -*- coding: utf-8 -*-
# 标记 seg85.txt 中哪些段已在 b20~b33 被改过（按 new 文本比对）
import io, re, glob, os

SEG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\seg85.txt"
FIG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures"
OUT = os.path.join(FIG, "seg85_status.txt")

# 收集 b20~b33 的 new 文本
news = []
for p in sorted(glob.glob(os.path.join(FIG, "patch_aigc_b*.py"))):
    txt = io.open(p, encoding="utf-8").read()
    for m in re.finditer(r'\(\s*r"""(.+?)"""\s*,\s*r"""(.+?)"""\s*\)', txt, re.S):
        news.append((os.path.basename(p), m.group(2).strip()))

# 解析 seg85
lines = io.open(SEG, encoding="utf-8").read().split("\n")
blocks = []
cur = None
for ln in lines:
    if ln.startswith("=== L"):
        cur = {"h": ln, "t": []}
        blocks.append(cur)
    elif cur is not None:
        cur["t"].append(ln)

out = []
done = 0
pending = 0
for b in blocks:
    body = "\n".join(b["t"]).strip()
    tag = ""
    for name, nv in news:
        if body == nv:
            tag = "已改 " + name
            break
    if tag:
        done += 1
    else:
        pending += 1
    out.append("%s  [%s]" % (b["h"], tag if tag else "待改"))

io.open(OUT, "w", encoding="utf-8", newline="").write("\n".join(out))
print("news 收集 %d 条；seg85 共 %d 段，已改 %d / 待改 %d" % (len(news), len(blocks), done, pending))
print("已写出:", OUT)
