# -*- coding: utf-8 -*-
"""抽 AIGC 报告 HTML 的标记片段，弄清 class 语义。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告\AIGC检测报告.html"
with io.open(P, encoding="utf-8", errors="ignore") as f:
    s = f.read()

print("=== 1. 所有 class 名及出现次数 ===")
cls = re.findall(r'class="([^"]+)"', s)
from collections import Counter
for k, v in Counter(cls).most_common(30):
    print(f"{v:6d}  {k}")

print()
print("=== 2. 前 3 处 'high' 的上下文 ===")
for m in list(re.finditer(r"high", s))[:3]:
    a, b = max(0, m.start() - 300), m.start() + 300
    print("---- at", m.start())
    print(s[a:b].replace("\n", " ")[:600])
    print()

print("=== 3. 前 2 处 '疑似' 的上下文 ===")
for m in list(re.finditer("疑似", s))[:2]:
    a, b = max(0, m.start() - 400), m.start() + 300
    print("---- at", m.start())
    print(s[a:b].replace("\n", " ")[:700])
    print()
