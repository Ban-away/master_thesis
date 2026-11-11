# -*- coding: utf-8 -*-
"""检查 25 处 \\subsection{本节小结} 段落内的 \\cite，识别仅在小结中被引用的文献。"""
import re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
raw = open(P, encoding="utf-8").read()
lines = raw.split("\n")

heads = []
for i, ln in enumerate(lines):
    m = re.match(r"\s*\\(section|subsection|subsubsection)\*?\{([^}]*)\}", ln)
    if m:
        heads.append((i, m.group(1), m.group(2)))

def stop_line(li):
    for h in heads:
        if h[0] > li:
            return h[0]
    for i in range(li + 1, len(lines)):
        if re.match(r"\s*\\begin\{", lines[i]):
            return i
    return len(lines)

def keys_in(text):
    out = []
    for m in re.finditer(r"\\cite[a-z]*\{([^}]*)\}", text):
        out += [k.strip() for k in m.group(1).split(",")]
    return out

sum_idx = [h for h in heads if h[2] == "本节小结"]
blocks = []
for (li, kind, title) in sum_idx:
    e = stop_line(li)
    blocks.append((li, e, "\n".join(lines[li:e])))

# 全文引用（含小结）
all_keys = set(keys_in(raw))
# 小结内引用
sum_keys = set()
for _, _, b in blocks:
    sum_keys |= set(keys_in(b))
# 去掉小结核后的引用
rest = raw
for li, e, _ in blocks:
    pass
rest_lines = list(lines)
for li, e, _ in blocks:
    for i in range(li, e):
        rest_lines[i] = ""
rest_keys = set(keys_in("\n".join(rest_lines)))

print(f"小节占位字数合计: {sum(len(re.findall(chr(0x4e00)+'-'+chr(0x9fa5), b[2])) for b in blocks)}")
print(f"全文引用键 {len(all_keys)}，小结内出现 {len(sum_keys)}")
only_in_sum = sorted(sum_keys - rest_keys)
print(f"仅在小结中被引用（删除后会掉 citation）: {len(only_in_sum)}")
for k in only_in_sum:
    where = [i + 1 for i, ln in enumerate(lines) if k in ln]
    print(f"  {k}  行号 {where}")
print()
for li, e, b in blocks:
    ks = keys_in(b)
    if ks:
        print(f"L{li+1:>6}  引用 {sorted(ks)}")
