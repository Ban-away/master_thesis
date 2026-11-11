# -*- coding: utf-8 -*-
"""补充扫描：段落收束处的套话与自评句。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
lines = io.open(P, encoding="utf-8").read().split("\n")

WORDS = ["提供了", "奠定了", "标志着", "体现了", "彰显", "凸显", "助力", "有力支撑",
         "新范式", "新思路", "可参考", "可借鉴", "完整链路", "完整链条", "路线图", "闭环",
         "全面领先", "不应被低估", "同样重要", "意义所在", "关键所在", "核心在于",
         "本质上是", "深刻", "极大地", "进一步地", "众所周知", "毋庸置疑", "显而易见"]

rows = []
for i, l in enumerate(lines, 1):
    if not l.strip() or l.lstrip().startswith(("\\", "%")):
        continue
    hit = [w for w in WORDS if w in l]
    if hit:
        # 取命中词前后各 30 字
        w = hit[0]
        p = l.find(w)
        ctx = l[max(0, p - 32):p + 34]
        rows.append("L%-5d [%s] …%s…" % (i, "/".join(hit), ctx))

io.open(P.replace("yanputhesis-sample.tex", r"figures\ai_tail.txt"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
print(len(rows))
