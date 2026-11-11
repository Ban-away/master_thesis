# -*- coding: utf-8 -*-
# 核查 aigc2_segments 未定位的块：取原文前 40 字回查 tex，判断是否已改
import io, re, os

FIG = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures"
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

IDS = ["002", "005", "006", "014", "022", "033", "034", "036",
       "038", "039", "040", "041", "042", "049", "051", "072", "076", "123"]

txt = io.open(os.path.join(FIG, "aigc2_blocks.txt"), encoding="utf-8").read()
head_re = re.compile(r"### (\d{3}) \[(\w) (\d+(?:\.\d+)?)%\]")
heads = list(head_re.finditer(txt))

src_norm = re.sub(r"\s+", "", io.open(TEX, encoding="utf-8").read())

for i, m in enumerate(heads):
    if m.group(1) not in IDS:
        continue
    start = m.end()
    end = heads[i + 1].start() if i + 1 < len(heads) else len(txt)
    body = re.sub(r"\s+", "", txt[start:end])
    frag = body[:40]
    hit = frag in src_norm
    print("%s [%s %s%%] 原段前40字命中tex=%s" % (m.group(1), m.group(2), m.group(3), "是" if hit else "否（已改）"))
