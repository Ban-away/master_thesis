# -*- coding: utf-8 -*-
"""读取「最终维度.docx」与机组名相关证据。"""
import re
import zipfile

FILES = [
    r"D:\Development\Projects\Local\燃机数据平台\最终维度.docx",
    r"D:\Development\Projects\Local\燃机数据平台\任务书方法的局限性.docx",
]

KEYS = ["路", "通道", "测点", "东方", "陆丰", "陵水", "文昌", "百灵", "近百", "维度"]


def text_of(path):
    with zipfile.ZipFile(path) as z:
        raw = z.read("word/document.xml").decode("utf-8", "ignore")
    # 段落分隔
    raw = raw.replace("</w:p>", "\n")
    return re.sub(r"<[^>]+>", "", raw)


for p in FILES:
    print("=" * 70)
    print(p.split("\\")[-1])
    try:
        t = text_of(p)
    except Exception as e:
        print("  读取失败:", e)
        continue
    lines = [ln.strip() for ln in t.split("\n") if ln.strip()]
    print("  段落数:", len(lines))
    for i, ln in enumerate(lines[:60]):
        print("  %3d| %s" % (i, ln[:110]))
    print("  --- 关键词命中 ---")
    for k in KEYS:
        n = t.count(k)
        if n:
            print("  %s = %d" % (k, n))
