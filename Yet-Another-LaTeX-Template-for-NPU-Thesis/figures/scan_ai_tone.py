# -*- coding: utf-8 -*-
"""诊断 tex 正文的 AI 味模式：连接词密度、大词堆叠、机械句式、强行收束。"""
import io, re

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
s = io.open(P, encoding="utf-8").read()

# 逐行保留行号，便于定位
lines = s.split("\n")

CONN = ["此外", "同时", "然而", "因此", "从而", "值得注意的是", "不可否认", "综上所述",
        "不难看出", "由此可见", "进一步地", "另一方面", "总的来说", "换言之", "具体而言",
        "在此基础上", "总而言之", "需要指出的是", "事实上"]
BIG = ["赋能", "闭环", "抓手", "生态", "深度融合", "有力支撑", "奠定基础", "具有重要意义",
       "重要价值", "新范式", "新思路", "全方位", "多维度", "深层次", "系统性", "全面性",
       "显著提升", "有效提升", "极大", "充分体现", "高度契合", "核心竞争力", "底层逻辑"]
MECH = ["不是", "而是", "不仅", "更", "既", "又"]
TAIL = ["上述分析表明", "上述结果表明", "这为", "提供了新", "指明了方向", "具有参考价值",
        "有待进一步", "仍需进一步"]

def scan(words, label):
    rows = []
    for i, ln in enumerate(lines, 1):
        if ln.startswith("%") or "\\" in ln[:2]:
            continue
        hit = [w for w in words if w in ln]
        if hit:
            rows.append((i, len(hit), "/".join(hit), ln.strip()[:60]))
    rows.sort(key=lambda r: -r[1])
    out = ["## %s  命中行数=%d" % (label, len(rows))]
    for r in rows[:40]:
        out.append("L%-5d n=%d [%s] %s" % (r[0], r[1], r[2], r[3]))
    return out

res = []
res += scan(CONN, "连接词")
res += [""]
res += scan(BIG, "大词/空话")
res += [""]
# 句式：不是A而是B
pat = re.compile("不是[^，。；]{2,20}(而是|，是)")
found = [(i, m.group(0)) for i, ln in enumerate(lines, 1) for m in pat.finditer(ln) if not ln.startswith("%")]
res += ["## 「不是A（而）是B」句式 命中=%d" % len(found)]
for i, t in found[:30]:
    res += ["L%-5d %s" % (i, t)]
res += [""]
res += scan(TAIL, "段尾收束/升华")

io.open(P.replace("yanputhesis-sample.tex", r"figures\ai_scan.txt"), "w", encoding="utf-8").write("\n".join(res) + "\n")
print("done")
