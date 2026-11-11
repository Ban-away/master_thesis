# -*- coding: utf-8 -*-
"""对比第一份（17.9%）与第二份（12.5%）报告，按文本前 30 字匹配同一段，看概率升降。"""
import io, re, collections

OLD = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_blocks.txt"
NEW = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc2_blocks.txt"
OUT = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\aigc_delta.txt"

def norm(t):
    return re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]", "", t)

# 旧格式： #123 [lv P%] tex行=NNN  + 正文
def parse_old(path):
    with io.open(path, encoding="utf-8") as f:
        s = f.read()
    out = []
    for m in re.finditer(r"#(\d+)\s+\[(\w+)\s+([0-9.]+)%\]\s+tex行=(\d+)\n(.*?)(?=\n#\d+\s+\[|\Z)", s, re.S):
        no, lv, p, ln, body = m.groups()
        out.append((int(no), lv, float(p), int(ln), body.strip()))
    return out

# 新格式： ### 001 [H 96.9%]  + 正文
def parse_new(path):
    with io.open(path, encoding="utf-8") as f:
        s = f.read()
    out = []
    for m in re.finditer(r"### (\d+) \[([HM]) ([0-9.]+)%\]\n(.*?)(?=\n### |\Z)", s, re.S):
        no, lv, p, body = m.groups()
        out.append((int(no), lv, float(p), body.strip()))
    return out

old = parse_old(OLD)
new = parse_new(NEW)
print("旧块 %d / 新块 %d" % (len(old), len(new)))

# 旧块建索引：前 30 字
oi = {}
for no, lv, p, ln, body in old:
    k = norm(body)[:30]
    if len(k) >= 20 and k not in oi:
        oi[k] = (no, lv, p, ln)

# 新块匹配
res = []
for no, lv, p, body in new:
    k = norm(body)[:30]
    if len(k) >= 20 and k in oi:
        ono, olv, op, oln = oi[k]
        res.append((no, p, ono, op, p - op, oln, len(body)))

print("能按前 30 字对上的：%d 块" % len(res))
if res:
    up = [r for r in res if r[4] > 1.0]
    dn = [r for r in res if r[4] < -1.0]
    eq = [r for r in res if -1.0 <= r[4] <= 1.0]
    print("  升高(>1pt) %d 块，下降(>1pt) %d 块，基本持平 %d 块" % (len(up), len(dn), len(eq)))
    print("  平均变化 %+.1f pt" % (sum(r[4] for r in res) / len(res)))

    print("\n=== 升幅最大的 12 块 ===")
    for r in sorted(res, key=lambda x: -x[4])[:12]:
        print("  新%03d %.1f%%  ←  旧%03d %.1f%%    %+0.1fpt  行=%d 字=%d" % (
            r[0], r[1], r[2], r[3], r[4], r[5], r[6]))

    print("\n=== 降幅最大的 12 块 ===")
    for r in sorted(res, key=lambda x: x[4])[:12]:
        print("  新%03d %.1f%%  ←  旧%03d %.1f%%    %+0.1fpt  行=%d 字=%d" % (
            r[0], r[1], r[2], r[3], r[4], r[5], r[6]))

with io.open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("# 两次检测同段对比（按归一化前 30 字匹配）\n")
    f.write("# 新块号 新概率 ← 旧块号 旧概率 变化 旧tex行 字数\n\n")
    for r in sorted(res, key=lambda x: -x[4]):
        f.write("新%03d %.1f%% ← 旧%03d %.1f%% %+0.1fpt 行=%d 字=%d\n" % (
            r[0], r[1], r[2], r[3], r[4], r[5], r[6]))
print("\n已写出:", OUT)
