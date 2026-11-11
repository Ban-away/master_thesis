# -*- coding: utf-8 -*-
"""放宽 LaTeX 浮动体放置参数，减少“图表被整体挤成纯浮动页、上下留白过大”的情况。
不改动图表位置语义，只调整页面容纳比例门槛。
"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

ANCHOR = r"\usepackage[acronym]{glossaries}							% 缩略表库"

BLOCK = ANCHOR + "\n" + r"""%%-----------------------------------------------------------------------------%
%% 浮动体放置参数：模板默认门槛偏严，图表稍大便被整体推到纯浮动页，
%% 造成单页只有图表、上下大面积留白。此处放宽容纳比例与每页浮动体数量。
%%-----------------------------------------------------------------------------%
\usepackage{float}                                          % 提供 [H] 严格就地放置
\renewcommand{\topfraction}{0.90}                           % 页顶浮动区最多占 90%
\renewcommand{\bottomfraction}{0.70}                        % 页底浮动区最多占 70%
\renewcommand{\textfraction}{0.08}                          % 每页至少保留 8% 正文
\renewcommand{\floatpagefraction}{0.70}                     % 纯浮动页的最低填充比例
\setcounter{topnumber}{3}                                   % 页顶最多 3 个浮动体
\setcounter{bottomnumber}{2}                                % 页底最多 2 个浮动体
\setcounter{totalnumber}{4}                                 % 单页最多 4 个浮动体"""


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()
    if r"\renewcommand{\topfraction}" in src:
        print("浮动参数已存在，跳过")
        return
    n = src.count(ANCHOR)
    if n != 1:
        print("!! 锚点未唯一命中：%d" % n)
        sys.exit(1)
    src = src.replace(ANCHOR, BLOCK)
    with io.open(TEX, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("已插入浮动体放置参数块")


if __name__ == "__main__":
    main()
