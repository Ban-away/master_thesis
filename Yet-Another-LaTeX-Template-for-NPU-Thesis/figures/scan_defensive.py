# -*- coding: utf-8 -*-
"""按 anti-defensive-writing 规则扫描 tex 全文，定位防御性写作候选点。"""
import io
import os
import re

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

# 一、自我 weakening 词（skill 明令禁用或慎用）
WEAK = [
    "遗憾的是", "可惜", "仅", "仍明显落后", "效果有限", "存在严重不足",
    "弱于", "未能超过", "性能下降", "本文弱", "尚不", "有待", "欠缺",
    "不够", "偏低", "较差", "不如", "差距明显", "明显不足", "存在不足",
    "局限", "不足之处", "受限于", "只能", "难以", "无法", "并非",
]
# 二、过程汇报式（skill 规则 2）
PROC = ["首先", "其次", "最后", "第一步", "第二步", "接着", "随后", "此后", "最终"]
# 三、AI 味抽象大词
AIWORD = ["赋能", "闭环", "全面领先", "深度融合", "多维", "全方位", "系统性", "整体而言", "综上所述", "值得注意的是", "不难发现", "显而易见"]


def scan(words, label):
    with io.open(TEX, "r", encoding="utf-8") as f:
        lines = f.readlines()
    hits = []
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("%") or s.startswith(r"\caption") is False and s.startswith("\\") and len(s) < 12:
            continue
        for w in words:
            if w in s:
                hits.append((i + 1, w, s))
                break
    print("\n==== %s （%d 行命中）====" % (label, len(hits)))
    return hits


def main():
    w = scan(WEAK, "自我削弱词")
    # 按词统计
    from collections import Counter
    c = Counter(h[1] for h in w)
    print("词频：" + "、".join("%s×%d" % (k, v) for k, v in c.most_common()))

    with io.open(TEX, "r", encoding="utf-8") as f:
        allt = f.read()
    for wd in ["遗憾的是", "效果有限", "存在严重不足", "仍明显落后", "弱于", "未能超过", "性能下降", "明显不足", "存在不足"]:
        n = allt.count(wd)
        print("  %s = %d" % (wd, n))


if __name__ == "__main__":
    main()
