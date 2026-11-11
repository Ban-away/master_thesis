# -*- coding: utf-8 -*-
"""在平台文档中检索「XX 路 / XX 个通道 / 有效测点」等数量表述。"""
import os
import re
import zipfile

ROOT = r"D:\Development\Projects\Local\燃机数据平台"
TARGETS = [
    "多源异构数据清洗技术.docx",
    "燃机数据处理-1.docx",
    "汇报.docx",
    "专家评审_多源异构数据清洗.docx",
    "任务书方法的局限性.docx",
]

PAT = re.compile(r"(\d+\s*[–\-~至]?\s*\d*\s*(?:路|个通道|个测点|条通道|维|个维度))"
                 r"|(近百|近一百|一百余|百余)")


def text_of(path):
    with zipfile.ZipFile(path) as z:
        raw = z.read("word/document.xml").decode("utf-8", "ignore")
    raw = raw.replace("</w:p>", "\n")
    return re.sub(r"<[^>]+>", "", raw)


for name in TARGETS:
    p = os.path.join(ROOT, name)
    print("=" * 70)
    print(name)
    if not os.path.exists(p):
        print("  不存在")
        continue
    try:
        t = text_of(p)
    except Exception as e:
        print("  读取失败:", e)
        continue
    ms = list(PAT.finditer(t))
    if not ms:
        print("  无数量表述")
        continue
    for m in ms[:14]:
        a = max(0, m.start() - 55)
        b = min(len(t), m.end() + 55)
        ctx = t[a:b].replace("\n", " ")
        print("  ·%s·  …%s…" % (m.group(0).strip(), ctx.strip()))
