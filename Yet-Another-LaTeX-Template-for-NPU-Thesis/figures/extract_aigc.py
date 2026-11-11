# -*- coding: utf-8 -*-
"""从 AIGC 报告 HTML 提取每句的判定等级与 AI 概率，导出清单。"""
import io, re, json, html

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\3-查重\20261108\AIGC检测报告\AIGC检测报告.html"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_high_list.txt"

with io.open(P, encoding="utf-8", errors="ignore") as f:
    s = f.read()

# 每个句子： <em class='high' id='N'>TEXT</em> 后面紧跟 popover，内含百分比
pat = re.compile(
    r"<em\s+class='(?P<lv>high|medium|low)'\s+id='(?P<id>\d+)'>(?P<txt>.*?)</em>"
    r"(?P<post>.{0,800}?)</div>",
    re.S,
)

rows = []
for m in pat.finditer(s):
    txt = m.group("txt")
    txt = re.sub(r"<[^>]+>", "", txt)
    txt = html.unescape(txt).strip()
    txt = re.sub(r"\s+", " ", txt)
    post = m.group("post")
    probs = re.findall(r"(\d+(?:\.\d+)?)%", post)
    rows.append({
        "id": int(m.group("id")),
        "lv": m.group("lv"),
        "txt": txt,
        "prob": float(probs[0]) if probs else None,
    })

print("提取句子数:", len(rows))
lv_cnt = {"high": 0, "medium": 0, "low": 0}
for r in rows:
    lv_cnt[r["lv"]] = lv_cnt.get(r["lv"], 0) + 1
print("分级:", lv_cnt)

# 去重（同一句可能重复出现）
seen = {}
for r in rows:
    k = r["txt"]
    if k not in seen or (r["prob"] or 0) > (seen[k]["prob"] or 0):
        seen[k] = r

hi = [r for r in seen.values() if r["lv"] == "high"]
hi.sort(key=lambda x: (-(x["prob"] or 0), -len(x["txt"])))

with io.open(OUT, "w", encoding="utf-8") as f:
    f.write("高度疑似 AIGC 句清单（去重后 %d 条，按 AI 概率降序）\n\n" % len(hi))
    for i, r in enumerate(hi, 1):
        f.write("%3d. [%s%%] %s\n" % (i, r["prob"], r["txt"]))
print("写出:", OUT)
print()
print("=== 概率 >= 80% 的句子数:", sum(1 for r in hi if (r["prob"] or 0) >= 80))
print("=== 概率 60-80%:", sum(1 for r in hi if 60 <= (r["prob"] or 0) < 80))
print("=== 概率 < 60%:", sum(1 for r in hi if (r["prob"] or 0) < 60))

# 按长度分布，看长句是否更容易被判
import statistics
print()
print("高度疑似句平均字数:", round(statistics.mean(len(r["txt"]) for r in hi), 1))
print("最长:", max(len(r["txt"]) for r in hi))
