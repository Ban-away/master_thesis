# -*- coding: utf-8 -*-
"""估算 tex 中各 p{} 列单元格的折行，定位"末行只剩一两个字"的格子。
表格正文按小四号 12 pt 计（与模板一致），中文 1 em、西文 0.55 em，禁则不处理。
输出附带源文件行号，便于定位。
"""
import io
import re
import os
import sys
import unicodedata

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

CM_PT = 28.4527
TABCOLSEP = 6.0
FONT_PT = 12.0


def strip_tex(s):
    s = re.sub(r"\\textbf\{(.*?)\}", r"\1", s)
    s = re.sub(r"\\texttt\{(.*?)\}", r"\1", s)
    s = re.sub(r"\\emph\{(.*?)\}", r"\1", s)
    s = re.sub(r"\\cite\{(.*?)\}", "", s)
    s = re.sub(r"\\ref\{(.*?)\}", "X", s)
    s = re.sub(r"\\label\{(.*?)\}", "", s)
    s = re.sub(r"\\multirow\{[^}]*\}\{[^}]*\}\{[^}]*\}", "", s)
    s = re.sub(r"\\\\(\[[^\]]*\])?", " ", s)
    s = s.replace(r"\%", "%").replace(r"\&", "&").replace("~", " ")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "")
    return s.strip()


def ch_em(ch):
    if ord(ch) < 128:
        return 0.55
    return 1.0 if unicodedata.east_asian_width(ch) in ("W", "F") else 0.6


def em_width(s):
    return sum(ch_em(c) for c in s)


def greedy_wrap(text, cap):
    lines, cur = [], 0.0
    for ch in text:
        w = ch_em(ch)
        if cur + w > cap and cur > 1.0:
            lines.append(cur)
            cur = w
        else:
            cur += w
    if cur > 0:
        lines.append(cur)
    return lines


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()

    suspects = []
    for m in re.finditer(r"\\begin\{tabular\}\{([^}]*)\}(.*?)\\end\{tabular\}", src, flags=re.S):
        fmt, body = m.group(1), m.group(2)
        widths = re.findall(r"p\{([\d.]+)cm\}", fmt)
        if not widths:
            continue
        ncol = len(widths)
        line_no = src[:m.start()].count("\n") + 1
        body = re.sub(r"\\(top|mid|bottom)rule", "", body)
        body = re.sub(r"\\cmidrule(\([^)]*\))?\{[^}]*\}", "", body)
        for row in body.split(r"\\"):
            cells = row.split("&")
            if len(cells) != ncol:
                continue
            for col, (wcm, raw) in enumerate(zip(widths, cells)):
                txt = strip_tex(raw)
                if em_width(txt) <= 0.8:
                    continue
                cap = (float(wcm) * CM_PT - 2 * TABCOLSEP) / FONT_PT
                lines = greedy_wrap(txt, cap)
                if len(lines) >= 2 and lines[-1] <= 2.4:
                    suspects.append((line_no, wcm, col + 1, round(cap, 1),
                                     len(lines), round(lines[-1], 1), txt))

    if not suspects:
        print("未发现末行只剩一至两字的单元格")
        return
    print("可疑单元格 %d 处（末行宽度 <= 2.4 em）：\n" % len(suspects))
    for s in suspects:
        print("L%d 列宽%s 第%d列 容量%.1fem 行数%d 末行%.1fem「%s」" %
              (s[0], s[1], s[2], s[3], s[4], s[5], s[6]))


if __name__ == "__main__":
    main()
