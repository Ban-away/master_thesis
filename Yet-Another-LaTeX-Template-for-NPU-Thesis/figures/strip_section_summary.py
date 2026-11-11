# -*- coding: utf-8 -*-
"""删除 \\subsection{本节小结}：
   - 本节正文充分（>= 2x 小结字数）→ 标题与正文整段删除
   - 本节正文薄弱          → 仅删标题，小结文字并入本节正文，内容不丢
用法: python strip_section_summary.py [--apply]
"""
import re, sys, io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
apply = "--apply" in sys.argv

lines = open(P, encoding="utf-8").read().split("\n")

def cn(t):
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", "", t)
    return len(re.findall(r"[\u4e00-\u9fa5]", t))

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

targets = [h for h in heads if h[2] == "本节小结"]

plan = []
for (li, kind, title) in targets:
    e = stop_line(li)
    body_cn = cn("\n".join(lines[li + 1:e]))
    # 本节起点
    owner = None
    for h in heads:
        if h[0] < li and h[1] in ("section", "subsection", "subsubsection"):
            owner = h
    sec_cn = cn("\n".join(lines[owner[0] + 1:li])) if owner else 0
    sec_paras = len([x for x in lines[owner[0] + 1:li] if x.strip() and not x.strip().startswith("\\")]) if owner else 0
    mode = "drop" if (sec_cn >= 2 * body_cn and sec_paras >= 2) else "merge"
    plan.append((li, e, owner[2] if owner else "?", body_cn, sec_cn, sec_paras, mode))

print(f"{'行号':>6} {'所属节':<30} {'本节字':>6} {'段':>3} {'小结字':>6} {'处理':>6}")
print("-" * 64)
for p in plan:
    print(f"{p[0]+1:>6} {p[2]:<30} {p[4]:>6} {p[5]:>3} {p[3]:>6} {p[6]:>6}")
drop_n = sum(1 for p in plan if p[6] == "drop")
merge_n = sum(1 for p in plan if p[6] == "merge")
print("-" * 64)
print(f"整段删除 {drop_n} 处（{sum(p[3] for p in plan if p[6]=='drop')} 字）；"
      f"仅删标题、内容并入 {merge_n} 处（{sum(p[3] for p in plan if p[6]=='merge')} 字）")

if not apply:
    print("\n[dry-run] 加 --apply 执行")
    sys.exit(0)

# 执行：删除标题行；drop 模式再删正文
drop_lines = set()
for (li, e, name, body_cn, sec_cn, paras, mode) in plan:
    drop_lines.add(li)
    if mode == "drop":
        for i in range(li + 1, e):
            drop_lines.add(i)

out = []
for i, ln in enumerate(lines):
    if i in drop_lines:
        continue
    out.append(ln)

# 连续空行压成一个
res = []
for ln in out:
    if ln.strip() == "" and res and res[-1].strip() == "":
        continue
    res.append(ln)

new = "\n".join(res)
open(P, "w", encoding="utf-8").write(new)
print(f"\n已写回：{len(lines)} 行 -> {len(res)} 行；本节小结剩余 {len(re.findall(chr(92)+'subsection{本节小结}', new))} 处")
