# -*- coding: utf-8 -*-
"""筛出含典型模板标记的疑似块，附 tex 行号，供逐条改写。"""
import io, re

BLK = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_targets.txt"

with io.open(BLK, encoding="utf-8") as f:
    s = f.read()

chunks = re.split(r"\n#", "\n" + s)
items = []
for c in chunks:
    m = re.match(r"(\d{3})\s+\[(\w+)\s+([\d.]+)%\]\s+tex行=(\d+)\n(.+)", c.strip(), re.S)
    if not m:
        continue
    items.append({
        "no": m.group(1), "lv": m.group(2), "prob": float(m.group(3)),
        "line": m.group(4), "txt": m.group(5).strip(),
    })

RX = re.compile(
    r"其一是|其二是|其一，|其二，|原因在于|可概括为|可归纳为|可逐项|"
    r"这一结果|这一选择|这一判断|这一差异|这一组织|这一机制|这一变化|"
    r"由此得到|由此|据此|需要说明|值得注意的是|本质上是|从根本上"
)

hits = [it for it in items if RX.search(it["txt"])]

print("命中块数:", len(hits), " 其中高:", sum(1 for h in hits if h["lv"] == "high"))
print()

with io.open(OUT, "w", encoding="utf-8") as f:
    for it in hits:
        marks = sorted(set(m.group(0) for m in RX.finditer(it["txt"])))
        f.write("#%s [%s %.1f%%] L%s  标记=%s\n%s\n\n" % (
            it["no"], it["lv"], it["prob"], it["line"], ",".join(marks), it["txt"]))
print("写出:", OUT)
