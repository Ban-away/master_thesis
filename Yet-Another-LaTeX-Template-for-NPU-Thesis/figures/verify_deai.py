# -*- coding: utf-8 -*-
"""编译验收：err 数、undefined、页数、bibitem 数、PDF 字节。"""
import io, os, re

D = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
log = io.open(os.path.join(D, "yanputhesis-sample.log"), "rb").read().decode("utf-8", "ignore")

errs = re.findall(r"(?m)^! ", log)
undef = len(re.findall("undefined", log, re.I))
pages = re.findall(r"Output written on yanputhesis-sample\.xdv \((\d+) pages", log)
if not pages:
    pages = re.findall(r"Output written on .*?\((\d+) pages", log)

bbl = io.open(os.path.join(D, "yanputhesis-sample.bbl"), "rb").read().decode("utf-8", "ignore")
ncite = len(re.findall(r"\\bibitem", bbl))

pdf = os.path.join(D, "yanputhesis-sample.pdf")
size = os.path.getsize(pdf) if os.path.exists(pdf) else -1

# 去 AI 味残留复核
tex = io.open(os.path.join(D, "yanputhesis-sample.tex"), encoding="utf-8").read()
resid = {w: tex.count(w) for w in ["全面领先", "闭环", "不应被低估", "同样重要", "完整研究链路",
                                   "完整链条", "提供了可参考的技术路径", "路线图", "站不站得住"]}

out = ["err=%d" % len(errs),
       "undefined=%d" % undef,
       "bibitem=%d" % ncite,
       "pages=%s" % (pages[-1] if pages else "?"),
       "pdfbytes=%d" % size,
       "",
       "残留检查：" + "、".join("%s×%d" % (k, v) for k, v in resid.items())]
if errs:
    out.append("")
    out.append("错误明细：")
    for e in errs[:8]:
        i = log.find(e)
        out.append(log[i:i + 160].replace("\n", " | "))

io.open(os.path.join(D, "cfinal_deai.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
