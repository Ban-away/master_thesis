# -*- coding: utf-8 -*-
"""1) 修正移图后的失效引用：6 分位集合的出处改为第 3.5.2 节 + 图 5-2
2) 全文一致性扫描"""
import io, os, re, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_textchk"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = ("阈值分位的选择同样受这一机制约束。第~5.1~节在 \\{85, 90, 93, 95, 97, 99\\} "
       "六个分位上联合选择，最终落在 99 分位；")
NEW = ("阈值分位的选择同样受这一机制约束。六档分位取自第~3.5.2~节的候选集合 "
       "$\\{85, 90, 93, 95, 97, 99\\}$，图~\\ref{fig:threshold-joint} 表明其中 $P_{99}$ "
       "与窗口最大值聚合的组合在综合得分上最高；")

if s.count(OLD) != 1:
    print("锚点匹配 =", s.count(OLD)); sys.exit(1)
s = s.replace(OLD, NEW, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("已修正失效引用\n")

# ---------- 全文扫描 ----------
def count(p):
    return len(re.findall(p, s))

CHECKS = [
    ("旧九种子均值 0.872（应为 0.879）", r"0\.872"),
    ("旧九种子区间 0.836 / 0.892", r"0\.836|最高种子 0\.892"),
    ("八项口径字样", r"八项|8 项指标|八项指标"),
    ("'本节小结'残留", r"本节小结"),
    ("'实践单位'残留", r"实践单位"),
    ("'作者'/'笔者'自指", r"作者认为|笔者认为|作者在|笔者"),
    ("硬编码图号 图 5-x", r"图~?5-[0-9]|图 5-[0-9]"),
    ("'全面领先'等 AI 味词", r"全面领先|闭环|不应被低估|站不站得住"),
    ("'综上所述'", r"综上所述"),
    ("'首先.*其次.*最后'三连", r"首先.{0,40}其次.{0,40}最后"),
    ("'值得注意'", r"值得注意的是"),
    ("'不仅.*更是'", r"不仅.{0,30}更是"),
]
for name, pat in CHECKS:
    n = count(pat)
    print("%-34s %d" % (name, n))
    if n:
        for m in re.finditer(pat, s):
            line = s[:m.start()].count("\n") + 1
            print("     L%d: %s" % (line, s[max(0, m.start()-30):m.end()+30].replace("\n", " ")))
