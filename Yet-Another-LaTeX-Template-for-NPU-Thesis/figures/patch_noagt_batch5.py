# -*- coding: utf-8 -*-
"""批次5：修正因删除「工程应用路线」导致的小节编号失效引用"""
import io, os, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_noagt5"

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

R = []

# 原 6.2.3「研究局限」→ 现 6.2.2，三处指向条件/未完成项
R.append((
"""这一局限在第~6.2.3~节的条件清单中作为数据前提说明""",
"""这一局限在第~6.2.2~节的条件清单中作为数据前提说明"""
))
R.append((
"""这是第~6.2.3~节所列的条件之一""",
"""这是第~6.2.2~节所列的条件之一"""
))
R.append((
"""第~6.2.3~节已把阈值自适应列为未完成项""",
"""第~6.2.2~节已把阈值自适应列为未完成项"""
))

# 原 6.2.2「方法研究路线」→ 现 6.2.1
R.append((
"""三类场景的条件在第~6.2.2~节展开""",
"""三类场景的推进方向在第~6.2.1~节展开"""
))

for old, new in R:
    if s.count(old) != 1:
        print("[ABORT] 锚点计数 = %d : %s" % (s.count(old), old[:50]))
        sys.exit(1)
    s = s.replace(old, new, 1)

if not os.path.exists(BAK):
    shutil.copyfile(TEX, BAK)

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)

print("批次5 完成，修正 %d 处失效引用" % len(R))
print("6.2.3 残留:", s.count("6.2.3"))
