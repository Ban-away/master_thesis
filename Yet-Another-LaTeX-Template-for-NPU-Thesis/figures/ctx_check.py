# -*- coding: utf-8 -*-
"""查看报告中争议项的真实上下文：隐喻词、元话语行、指标混用。"""
import io

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
lines = io.open(P, encoding="utf-8").read().split("\n")

def ctx(word, n=38):
    out = []
    for i, l in enumerate(lines, 1):
        if not l.strip() or l.lstrip().startswith(("%", "\\")):
            continue
        st = 0
        while True:
            p = l.find(word, st)
            if p < 0:
                break
            out.append("L%-5d …%s…" % (i, l[max(0, p - n):p + len(word) + n]))
            st = p + len(word)
    return out

res = []
for w in ["盲区", "天花板", "装配"]:
    res.append("===== %s =====" % w)
    res += ctx(w)
    res.append("")

res.append("===== 后期 / 后段 =====")
res += ctx("后期", 30)
res += ctx("后段", 30)
res.append("")

res.append("===== 报告指的元话语行 =====")
for i in (905, 933, 951, 955, 994):
    if i - 1 < len(lines):
        res.append("L%d: %s" % (i, lines[i - 1][:400]))

io.open(P.replace("yanputhesis-sample.tex", r"figures\ctx_check.txt"), "w", encoding="utf-8").write("\n".join(res) + "\n")
print("ok", len(res))
