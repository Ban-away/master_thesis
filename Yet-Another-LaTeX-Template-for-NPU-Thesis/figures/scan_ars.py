# -*- coding: utf-8 -*-
"""按 ARS academic-paper 的 writing_quality_check 维度扫描全文。

C 节 throat-clearing / meta-commentary、D 节 binary contrast / rule-of-three、
A 节 flagged terms（英文侧）、术语一致性。
"""
import io
import re
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

with io.open(TEX, "r", encoding="utf-8") as f:
    s = f.read()

# 去掉导言区与注释，只看正文
body_start = s.find(r"\begin{document}")
body = s[body_start:] if body_start > 0 else s
body = re.sub(r"(?m)^\s*%.*$", "", body)

GROUPS = {
    "A. meta-commentary（报幕句）": [
        r"本节将", r"本章将", r"接下来", r"下面(?:将|给出|讨论)", r"本节给出",
        r"本节(?:讨论|处理|分析|说明|考察)", r"本章(?:讨论|处理|分析|说明|给出)",
        r"这一节", r"如前所述", r"综上所(?:述|说)",
    ],
    "B. 二分对比（binary contrast）": [
        r"而非", r"而不是", r"并非[^。]{0,20}而是", r"不是[^。]{0,25}而是",
        r"与其说[^。]{0,20}不如说",
    ],
    "C. 三段式强迫": [
        r"其一，", r"其二，", r"其三，", r"其四，",
        r"第一，", r"第二，", r"第三，", r"第四，",
        r"首先，", r"其次，", r"最后，",
    ],
    "D. 英文 flagged terms": [
        r"\bdelv\w+", r"\bcrucial\b", r"\bpivotal\b", r"\brobust\b",
        r"\bcomprehensive\b", r"\blandscape\b", r"\bleverage\b",
        r"\bfoster\w*", r"\bshowcase\w*", r"\bunderscore\w*", r"\bintricate\b",
        r"\bmultifaceted\b", r"\bnuanced\b", r"\bholistic\b", r"\bparadigm\b",
        r"\bcutting-edge\b", r"\bgroundbreaking\b", r"\btapestry\b",
    ],
    "E. 防御性（对照 anti-defensive）": [
        r"遗憾的是", r"仅", r"只能", r"难以", r"无法", r"局限", r"受限于",
    ],
}

for title, pats in GROUPS.items():
    total = 0
    detail = []
    for p in pats:
        n = len(re.findall(p, body))
        if n:
            total += n
            detail.append("%s=%d" % (p.replace("\\b", "").replace("[^。]{0,20}", "…"), n))
    print("%-32s 合计 %d  |  %s" % (title, total, ", ".join(detail)))
