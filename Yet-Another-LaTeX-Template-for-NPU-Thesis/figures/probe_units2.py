# -*- coding: utf-8 -*-
"""核查「百灵」等机组名在平台资料中的出现情况。"""
import os
import re
import zipfile

ROOT = r"D:\Development\Projects\Local\燃机数据平台"
KEYS = ["百灵", "文昌", "陆丰", "陵水", "东方终端", "BOP"]
SKIP = {"数据", "异常", "异常检测代码"}


def text_of(p):
    low = p.lower()
    try:
        if low.endswith((".docx", ".xlsx", ".pptx")):
            with zipfile.ZipFile(p) as z:
                parts = []
                for n in z.namelist():
                    if n.endswith(".xml"):
                        parts.append(z.read(n).decode("utf-8", "ignore"))
                return re.sub(r"<[^>]+>", "", "".join(parts))
        if low.endswith((".txt", ".md")):
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
    except Exception:
        return ""
    return ""


res = {}
for dp, dn, fns in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP]
    for fn in fns:
        p = os.path.join(dp, fn)
        try:
            if os.path.getsize(p) > 30 * 1024 * 1024:
                continue
        except Exception:
            continue
        t = text_of(p)
        if not t:
            continue
        for k in KEYS:
            n = t.count(k)
            if n:
                res.setdefault(k, []).append((os.path.relpath(p, ROOT), n))

for k in KEYS:
    print("【%s】" % k)
    if k not in res:
        print("   未出现")
        continue
    for n_, c in res[k]:
        print("   %-46s %d" % (n_, c))
