# -*- coding: utf-8 -*-
"""删图后语序修正：把「表 5-6 三项指标排序」一段移到「本节对比的结论可概括为两点」之前。
原顺序：…深度差距 → 结论两点 → 三项指标排序 → 阈值依赖
改为：  …深度差距 → 三项指标排序 → 结论两点 → 阈值依赖"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_paraorder"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

CONC = "本节对比的结论可概括为两点。"
SORT = "表~\\ref{tab:method-compare} 中三项指标的排序在各方法间基本一致"

assert s.count(CONC) == 1 and s.count(SORT) == 1, (s.count(CONC), s.count(SORT))


def para_span(text, marker):
    i = text.index(marker)
    st = text.rfind("\n\n", 0, i) + 2
    en = text.find("\n\n", i)
    if en < 0:
        en = len(text)
    return st, en


cs, ce = para_span(s, CONC)
ss, se = para_span(s, SORT)
assert cs < ss, "两段顺序与预期不符"

head, mid, tail = s[:cs], s[ce:ss], s[se:]
c_block, s_block = s[cs:ce], s[ss:se]

mid_txt = mid.strip("\n")
new = head + s_block + "\n\n" + mid_txt + "\n\n" + c_block + tail

assert new.count(SORT) == 1 and new.count(CONC) == 1
assert new.index(SORT) < new.index(CONC)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(new)

print("已把「三项指标排序」段移到「结论两点」之前")
print("排序段在结论段之前:", new.index(SORT) < new.index(CONC))
