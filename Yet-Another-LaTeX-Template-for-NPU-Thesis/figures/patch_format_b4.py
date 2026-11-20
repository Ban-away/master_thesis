# -*- coding: utf-8 -*-
# 版式修正第4批：缩写表/符号表改为编号附录章（附录A/B），消除附录前叠加空白页。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
CLS = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis.cls"

TEX_PAIRS = [
    ("\\setglossarysection{chapter}\n\\renewcommand{\\glossarymark}[1]{}",
     "\\setglossarysection{chapter}\n\\renewcommand{\\glossarymark}[1]{}\n"
     "\\renewcommand*{\\@glossarysection}[2]{\\chapter{#2}}\n"
     "\\renewcommand*{\\@p@glossarysection}[2]{\\phantomsection\\chapter{#2}}"),
]
CLS_PAIRS = [
    ("\\sDefault \\old@bibliography{#1} \\cleardoublepage        % 参考文献 bib 文件",
     "\\sDefault \\old@bibliography{#1}                             % 参考文献 bib 文件"),
]

for path, pairs, bak in [(TEX, TEX_PAIRS, ".bak_format_b4"), (CLS, CLS_PAIRS, ".bak_format_b4")]:
    with io.open(path, encoding="utf-8", newline="") as f:
        s = f.read()
    bad = [(i, s.count(o)) for i, (o, n) in enumerate(pairs, 1) if s.count(o) != 1]
    if bad:
        print("锚点异常，终止:", path, bad)
        sys.exit(1)
    shutil.copyfile(path, path + bak)
    for o, n in pairs:
        s = s.replace(o, n)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK:", path.split("\\")[-1], len(pairs), "处")
