# -*- coding: utf-8 -*-
"""图表清单核验（改进版）：按 table/figure 环境块解析 caption 与 label，统计正文引用次数与首次引用行。"""
import io, re, collections

P = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
text = io.open(P, encoding="utf-8").read()
lines = text.splitlines()

refs = collections.Counter(re.findall(r"\\ref\{([^}]+)\}", text))
eqrefs = collections.Counter(re.findall(r"\\eqref\{([^}]+)\}", text))

# 找环境块
envs = []
for m in re.finditer(r"\\begin\{(table|figure)\}(.*?)\\end\{\1\}", text, re.S):
    kind = m.group(1)
    body = m.group(2)
    start_line = text[: m.start()].count("\n") + 1
    cap = re.search(r"\\caption\{(.*?)\}", body, re.S)
    lb = re.search(r"\\label\{([^}]+)\}", body)
    envs.append((start_line, kind, lb.group(1) if lb else "?", re.sub(r"\s+", " ", cap.group(1)) if cap else "(no caption)"))

print(f"共 {len(envs)} 个 table/figure 环境\n")
unref = []
for ln, kind, lb, cap in envs:
    n = refs.get(lb, 0)
    first = next((i + 1 for i, l in enumerate(lines) if f"\\ref{{{lb}}}" in l), None)
    flag = "" if n else "  <== 未被正文引用"
    print(f"{kind:6s} line {ln:5d}  {lb:26s} refs={n} first@{first}  {cap[:70]}{flag}")
    if not n:
        unref.append(lb)

print("\n未被引用的图表:", unref)

# 全篇 label 重复检查
all_lb = collections.Counter(re.findall(r"\\label\{([^}]+)\}", text))
dup = [k for k, v in all_lb.items() if v > 1]
print("重复 label:", dup)
print("label 总数:", len(all_lb))

# 引用但无 label 的
missing = [k for k in list(refs) if k not in all_lb]
print("被引用但无 label:", missing)
