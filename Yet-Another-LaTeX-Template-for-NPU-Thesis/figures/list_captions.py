# -*- coding: utf-8 -*-
import re
P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = open(P, encoding="utf-8").read()

def caps(env):
    out = []
    for m in re.finditer(r"\\begin\{" + env + r"\*?\}([\s\S]*?)\\end\{" + env + r"\*?\}", s):
        c = re.search(r"\\caption\{([^}]*)\}", m.group(1))
        lab = re.search(r"\\label\{([^}]*)\}", m.group(1))
        pos = s[:m.start()].count("\n") + 1
        out.append((pos, c.group(1) if c else "(无)", lab.group(1) if lab else ""))
    return out

print("=== 表 %d 张 ===" % len(caps("table")))
for p, c, l in caps("table"):
    print(f"L{p:<6} {l:<26} {c}")
print()
print("=== 图 %d 张 ===" % len(caps("figure")))
for p, c, l in caps("figure"):
    print(f"L{p:<6} {l:<26} {c}")
