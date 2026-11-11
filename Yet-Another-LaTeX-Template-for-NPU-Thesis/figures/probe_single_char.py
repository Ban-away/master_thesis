# -*- coding: utf-8 -*-
"""从已编译 PDF 中找出表格区域内"孤立单字"——即某个中文单字独占一个 word 且
左侧同列无更长内容的情况，用于定位末行只剩一两个字的问题。
"""
import os
import pdfplumber

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
PDF = os.path.join(BASE, "yanputhesis-sample.pdf")


def is_cjk(ch):
    return "\u4e00" <= ch <= "\u9fff"


def main():
    hits = []
    with pdfplumber.open(PDF) as pdf:
        for pno, page in enumerate(pdf.pages, start=1):
            words = page.extract_words(use_text_flow=False, keep_blank_chars=False)
            cjk_single = [w for w in words
                          if len(w["text"]) == 1 and is_cjk(w["text"])]
            for w in cjk_single:
                hits.append((pno, round(w["x0"]), round(w["top"]), w["text"]))
    print("单字中文 word 总数：", len(hits))
    bypage = {}
    for p, x, y, t in hits:
        bypage.setdefault(p, []).append((x, y, t))
    for p in sorted(bypage):
        items = bypage[p]
        if len(items) < 1:
            continue
        print("p%d（%d 个）：" % (p, len(items)),
              " ".join("%s@(%d,%d)" % (t, x, y) for x, y, t in items[:12]))


if __name__ == "__main__":
    main()
