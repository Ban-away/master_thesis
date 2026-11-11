# -*- coding: utf-8 -*-
"""在平台资料中核查 DBSCAN / 已部署算法的事实依据。"""
import os
import re
import zipfile

ROOT = r"D:\Development\Projects\Local\燃机数据平台"
SKIP_DIRS = {"数据", "异常", "异常检测代码"}
KEYS = ["DBSCAN", "dbscan", "聚类", "四分位", "Hampel", "分位数回归", "贝叶斯", "Weibull", "孤立森林"]


def text_of(path):
    low = path.lower()
    try:
        if low.endswith((".docx", ".xlsx", ".pptx")):
            with zipfile.ZipFile(path) as z:
                parts = []
                for n in z.namelist():
                    if n.endswith(".xml") and ("document" in n or "sharedStrings" in n
                                               or "sheet" in n or "slide" in n):
                        parts.append(z.read(n).decode("utf-8", "ignore"))
                raw = "".join(parts)
                return re.sub(r"<[^>]+>", "", raw)
        if low.endswith((".txt", ".md", ".py", ".csv")):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
    except Exception:
        return ""
    return ""


hits = {}
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in filenames:
        p = os.path.join(dirpath, fn)
        if os.path.getsize(p) > 30 * 1024 * 1024:
            continue
        t = text_of(p)
        if not t:
            continue
        for k in KEYS:
            n = len(re.findall(re.escape(k), t, re.IGNORECASE))
            if n:
                hits.setdefault(k, []).append((os.path.relpath(p, ROOT), n))

for k in KEYS:
    print("=" * 50)
    print("【%s】" % k)
    if k not in hits:
        print("  未出现")
        continue
    for name, n in hits[k]:
        print("  %-50s %d" % (name, n))
