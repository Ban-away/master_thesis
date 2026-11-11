# -*- coding: utf-8 -*-
"""图 2-2 重绘后同步正文交叉引用措辞与入稿宽度。
新图只表达物理类型构成，不再承载"截面位置"（该信息由图 2-1 承担）。
"""
import io
import os
import sys

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

RULES = [
    (r"其类型构成与各通道的截面位置见图~\ref{fig:sensor-channels}。",
     r"其类型构成见图~\ref{fig:sensor-channels}。"),
    (r"\includegraphics[width=0.86\textwidth]{figures/fig-sensor-channels.png}",
     r"\includegraphics[width=0.96\textwidth]{figures/fig-sensor-channels.png}"),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        src = f.read()
    fails = []
    for old, new in RULES:
        n = src.count(old)
        if n != 1:
            fails.append((n, old[:60]))
            continue
        src = src.replace(old, new)
    if fails:
        print("!! 未唯一命中：")
        for n, s in fails:
            print("   count=%d  %s" % (n, s))
        sys.exit(1)
    with io.open(TEX, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("已写入 %d 处" % len(RULES))


if __name__ == "__main__":
    main()
