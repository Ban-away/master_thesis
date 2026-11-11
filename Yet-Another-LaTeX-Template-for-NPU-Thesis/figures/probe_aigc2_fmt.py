# -*- coding: utf-8 -*-
"""探第二份报告 popover 的实际格式。"""
import io, re

HTML = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告-2\AIGC检测报告.html"
with io.open(HTML, encoding="utf-8", errors="ignore") as f:
    s = f.read()

i = s.find("<em class='high'")
print("=== 首个 high 块及其后 1400 字符 ===")
print(repr(s[i:i+1400]))
