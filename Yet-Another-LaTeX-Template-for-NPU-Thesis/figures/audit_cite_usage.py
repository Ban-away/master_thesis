# -*- coding: utf-8 -*-
"""核验新增 54 个文献键在正文中的引用情况：是否出现、出现次数、所在小节、上下文。"""
import io, re, sys

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

NEW = """jardine2006 khaleghi2013multisensor chandola2009 hodge2004 goldstein2016 ruff2021
killick2012 wadinger2024changepoint alamir2024model krasnikov2026unsupervised
lei2020 fink2020 park2018 munir2019deepant hundman2018 ahmad2017 su2019 audibert2020
zhang2019madgan zhao2020mtadgat chen2022graphstructure jo2024edge ares2026gnnreview
garg2022evaluation paparrizos2026guide saito2015 davis2006 yan2019combustor
han2024helicopter yan2024transfer qu2024mfgan ma2026steam wang2025weld hasanlu2025sensor
liang2024foundation kottapalli2025foundation chen2023longsequence zhang2024llmts
zeng2023dlinear ekambaram2023tsmixer dong2023simmtm lee2023soft angelopoulos2023conformal
pearson2026cocai augusti2024imad wu2018gn sun2016coral tzeng2017adda dietterich1998
hochreiter1997 pascanu2013difficulty zhou2021informer lecun2015 bengio2013""".split()

# 收集每个 cite 命令的位置与所属小节
sec_re = re.compile(r"\\(chapter|section|subsection)\*?\{([^}]*)\}")
cite_re = re.compile(r"\\cite\{([^}]*)\}")

cur_ch = cur_sec = cur_sub = ""
rows = []          # (key, chapter, section, subsection, surrounding_text)
cites = []
for m in sec_re.finditer(s):
    kind, title = m.group(1), m.group(2)
    cites.append((m.start(), kind, title))
for m in cite_re.finditer(s):
    pos = m.start()
    ch = sec = sub = ""
    for (p, kind, title) in cites:
        if p < pos:
            if kind == "chapter": ch, sec, sub = title, "", ""
            elif kind == "section": sec, sub = title, ""
            else: sub = title
        else:
            break
    for k in [x.strip() for x in m.group(1).split(",") if x.strip()]:
        ctx = s[max(0, pos - 90):pos].replace("\n", " ")
        rows.append((k, ch, sec, sub, ctx))

found = {}
for (k, ch, sec, sub, ctx) in rows:
    found.setdefault(k, []).append((ch, sec, sub, ctx))

missing = [k for k in NEW if k not in found]
extra = [k for k in found if k not in NEW]

out = io.open("cite_audit.txt", "w", encoding="utf-8")
out.write("新增键 %d 个；在正文出现的 %d 个；缺失 %d 个\n" % (len(NEW), len([k for k in NEW if k in found]), len(missing)))
if missing: out.write("缺失: " + ", ".join(missing) + "\n")
out.write("正文引用的其他键 %d 个（原有）\n" % len(extra))
out.write("\n===== 逐条：所在小节 + 次数 =====\n")
for k in NEW:
    if k in found:
        hits = found[k]
        locs = sorted(set("%s / %s / %s" % (c, se, su) for (c, se, su, _) in hits))
        out.write("[%s] x%d  %s\n" % (k, len(hits), " | ".join(locs)))
    else:
        out.write("[%s] **未引用**\n" % k)

out.write("\n===== 引用处上下文（前 90 字）=====\n")
for k in NEW:
    for (c, se, su, ctx) in found.get(k, []):
        out.write("[%s] %s > %s\n    ...%s\n" % (k, su or se, c, ctx))
out.close()
print("done")
