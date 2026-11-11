# -*- coding: utf-8 -*-
"""探 AIGC 报告 HTML 的结构：是否有内嵌 JSON、段落标签长什么样。"""
import io, os, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告\AIGC检测报告.html"

with io.open(P, encoding="utf-8", errors="ignore") as f:
    s = f.read()

print("总长度:", len(s))
print()

# 找疑似数据块
for kw in ["var ", "JSON", "json", "sentence", "paragraph", "aigc", "疑似", "high", "class="]:
    idxs = [m.start() for m in re.finditer(re.escape(kw), s)][:3]
    print(kw, "出现次数:", s.count(kw), " 前3位置:", idxs)
print()

# 找最大的 JS 变量赋值
for m in list(re.finditer(r"var\s+(\w+)\s*=\s*", s))[:40]:
    print("var", m.group(1), "at", m.start())
