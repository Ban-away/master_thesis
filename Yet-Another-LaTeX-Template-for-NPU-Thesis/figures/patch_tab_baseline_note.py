# -*- coding: utf-8 -*-
"""给表 5-9（tab:method-compare）加表注，说明 DBSCAN 未列入的原因。"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_tabnote"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

OLD = ("        MLP-AE & 0.533 & 0.260 & 0.485 & -0.368 \\\\\n"
       "        \\bottomrule\n"
       "    \\end{tabular}\n"
       "\\end{table}")

NOTE = ("        MLP-AE & 0.533 & 0.260 & 0.485 & -0.368 \\\\\n"
        "        \\bottomrule\n"
        "    \\end{tabular}\n"
        "    \\par\\smallskip\n"
        "    {\\footnotesize 注：对比方法共实现 13 个。DBSCAN 的 AUC(full) 分量在实验期未落盘，"
        "只能按五项反解得到，本文仅报可完整复算的 10 个。}\n"
        "\\end{table}")

if s.count(OLD) != 1:
    print("锚点匹配数 =", s.count(OLD)); sys.exit(1)

s = s.replace(OLD, NOTE, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("表注已加")
print("DBSCAN 提及次数:", s.count("DBSCAN"))
