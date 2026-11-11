# -*- coding: utf-8 -*-
"""统计 \\subsection{本节小结} 的分布、字数与重复度，为删除决策提供依据。"""
import re, sys

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
raw = open(P, encoding="utf-8").read()
lines = raw.split("\n")

def clean(t):
    t = re.sub(r"\\cite[a-z]*\{[^}]*\}", "", t)
    t = re.sub(r"\\ref\{[^}]*\}", "", t)
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", "", t)
    t = re.sub(r"\\[a-zA-Z]", "", t)
    t = t.replace("$", "").replace("~", "").replace("{", "").replace("}", "")
    return t

def cn_len(t):
    return len(re.findall(r"[\u4e00-\u9fa5]", t))

# 所有结构标题位置
heads = []
for i, ln in enumerate(lines):
    m = re.match(r"\s*\\(section|subsection|subsubsection)\*?\{([^}]*)\}", ln)
    if m:
        heads.append((i, m.group(1), m.group(2)))

# 找 本节小结
sum_idx = [h for h in heads if h[2] == "本节小结"]
chap_idx = [h for h in heads if h[2] == "本章小结"]

print(f"本节小结: {len(sum_idx)} 处 | 本章小结: {len(chap_idx)} 处\n")

def section_body(start_line, end_line):
    return "\n".join(lines[start_line:end_line])

rows = []
for k, (li, kind, title) in enumerate(sum_idx):
    # 小结正文：从标题后到下一个同级或更高级标题
    nxt = None
    for h in heads:
        if h[0] > li:
            nxt = h[0]
            break
    end = nxt if nxt is not None else len(lines)
    body = section_body(li + 1, end)
    body_cn = cn_len(clean(body))

    # 所属节的起点：向上找最近的 section/subsection
    owner = None
    for h in heads:
        if h[0] < li and h[1] in ("section", "subsection"):
            owner = h
    # 本节正文范围：owner 到 li
    sec_body = section_body(owner[0] + 1, li) if owner else ""
    sec_cn = cn_len(clean(sec_body))

    # 重复度：小结句子在所属节正文中的出现情况
    sents = [s for s in re.split(r"[。；]", clean(body)) if cn_len(s) >= 8]
    hit = 0
    for s in sents:
        probe = re.sub(r"[^\u4e00-\u9fa5]", "", s)[:10]
        if probe and probe in re.sub(r"[^\u4e00-\u9fa5]", "", clean(sec_body)):
            hit += 1
    ratio = (hit / len(sents)) if sents else 0
    rows.append((li + 1, owner[2] if owner else "?", body_cn, sec_cn,
                 round(ratio * 100), len(sents)))

print(f"{'行号':>6} {'所属节':<34} {'小结字数':>8} {'本节字数':>8} {'重复率':>7}")
print("-" * 72)
for r in rows:
    print(f"{r[0]:>6} {r[1]:<34} {r[2]:>8} {r[3]:>8} {r[4]:>6}%")

total = sum(r[2] for r in rows)
print("-" * 72)
print(f"合计小结字数 {total}，本节正文合计 {sum(r[3] for r in rows)}")
print(f"重复率>=60% 的：{sum(1 for r in rows if r[4]>=60)} 处")
print(f"重复率>=40% 的：{sum(1 for r in rows if r[4]>=40)} 处")
