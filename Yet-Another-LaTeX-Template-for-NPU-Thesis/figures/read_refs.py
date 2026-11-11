# -*- coding: utf-8 -*-
"""读取实践单位参考文件（docx），输出纯文本以便核对机型/平台命名。"""
import os
import sys

BASE = r"D:\Development\Projects\Local\燃机数据平台\参考文件"
FILES = [
    "基于数据和模型的燃机人工智能（AI）数据分析系统开发——任务书.docx",
    "数据分析报告.docx",
    "燃气轮机启动过程.docx",
    "数据预处理技术应用报告.docx",
]

try:
    import docx
except ImportError:
    print("python-docx 未安装")
    sys.exit(1)


def dump(path):
    d = docx.Document(path)
    lines = []
    for p in d.paragraphs:
        t = p.text.strip()
        if t:
            lines.append(t)
    for tb in d.tables:
        for row in tb.rows:
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            if any(cells):
                lines.append(" | ".join(cells))
    return lines


for fn in FILES:
    p = os.path.join(BASE, fn)
    print("=" * 30, fn, "exists:", os.path.exists(p))
    if not os.path.exists(p):
        continue
    try:
        lines = dump(p)
    except Exception as e:
        print("  FAILED:", e)
        continue
    print("  段落/表格行数:", len(lines))
    for ln in lines[:400]:
        print("  ", ln[:600])
