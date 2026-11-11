# -*- coding: utf-8 -*-
"""核验《AI味检查报告.md》各项统计是否属实。"""
import io, re, collections

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()
lines = s.split("\n")
body = [(i, l) for i, l in enumerate(lines, 1) if l.strip() and not l.lstrip().startswith("%")]

out = []
out.append("总行数=%d  非空非注释行=%d" % (len(lines), len(body)))

# 1. ASCII 直引号
q_lines = [(i, l.count('"'), l) for i, l in body if '"' in l]
tot = sum(n for _, n, _ in q_lines)
odd = [i for i, n, _ in q_lines if n % 2 == 1]
out.append("")
out.append("【1】ASCII 直引号：%d 个，分布 %d 行；含奇数个的行 %d 行" % (tot, len(q_lines), len(odd)))
for i, n, l in q_lines[:12]:
    p = l.find('"')
    out.append("  L%-5d n=%d …%s…" % (i, n, l[max(0, p - 24):p + 30]))

# 2. 这一
zhe = re.findall("这一[^，。；、\\s\\\"]{1,4}", s)
uniq = len(set(zhe))
out.append("")
out.append("【2】「这一X」=%d 处，唯一搭配=%d" % (len(zhe), uniq))

# 3. 而非
out.append("【3】「而非」=%d 处" % s.count("而非"))

# 4. 隐喻词
for w in ["抹除", "天花板", "盲区", "装配", "淹没", "致命"]:
    out.append("  %s = %d" % (w, s.count(w)))

# 5. 指标叫法
out.append("")
for w in ["晚段", "后期", "后段", "AUC(late)", "晚段曲线下面积", "晚段 AUC"]:
    out.append("【5】%s = %d" % (w, s.count(w)))

# 6. 小结节
sub = re.findall(r"\\subsection\{(本节小结|.*?小结)\}", s)
sec = re.findall(r"\\section\{(本章小结|.*?小结)\}", s)
out.append("")
out.append("【6】小结：subsection 命中 %d 个（其中「本节小结」%d）；section 命中 %d 个（「本章小结」%d）"
           % (len(sub), sub.count("本节小结"), len(sec), sec.count("本章小结")))
# 子节小结相关正文行数
sum_lines = [i for i, l in body if "本节小结" in l or "本章小结" in l]
out.append("     含「小结」字样的正文行=%d" % len(sum_lines))

# 7. 生造词
out.append("")
out.append("【7】可指认 = %d；非基座 = %d" % (s.count("可指认"), s.count("非基座")))

# 8. 破折号
dash_lines = [(i, l.count("——"), l) for i, l in body if l.count("——") >= 2]
out.append("")
out.append("【8】「——」总=%d；同一行出现≥2 次（成对插入语）=%d 行" % (s.count("——"), len(dash_lines)))
for i, n, l in dash_lines[:5]:
    out.append("  L%-5d 成对=%d" % (i, n // 2))

# 9. 绝对化
out.append("")
for w in ["完全", "必然", "彻底", "几乎", "直接决定"]:
    out.append("【9】%s = %d" % (w, s.count(w)))

# 10. 自指
out.append("")
for w in ["本文", "本节", "本章", "需要说明", "值得注意"]:
    out.append("【10】%s = %d" % (w, s.count(w)))

io.open(P.replace("yanputhesis-sample.tex", r"figures\report_check.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
