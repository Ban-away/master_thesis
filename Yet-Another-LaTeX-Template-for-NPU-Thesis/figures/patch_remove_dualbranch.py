# -*- coding: utf-8 -*-
# 撤回"突变异常的双分支检测扩展"小节(含测试泄漏结果,正确口径下不成立)。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_remove_dualbranch"
START = "\\subsection{突变异常的双分支检测扩展}"
END = "\\subsection{三类适用条件}"
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(START) != 1 or s.count(END) != 1:
    print("锚点异常:", s.count(START), s.count(END)); sys.exit(1)
i = s.find(START); j = s.find(END)
if j < i:
    print("顺序异常"); sys.exit(1)
shutil.copyfile(TEX, BAK)
s = s[:i] + s[j:]
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：撤回双分支小节")
