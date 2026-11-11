# -*- coding: utf-8 -*-
"""核验：①正文引用的文献 key 与上下文；②术语与数字格式一致性扫描。"""
import io, re, collections, os

base = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
tex = io.open(os.path.join(base, "yanputhesis-sample.tex"), encoding="utf-8").read()

print("===== 1. 引用 key 使用情况 =====")
cites = collections.Counter(re.findall(r"\\cite\{([^}]+)\}", tex))
total = 0
for k, n in sorted(cites.items(), key=lambda x: -x[1]):
    total += n
    print(f"  {k:34s} ×{n}")
print("不同 key 数:", len(cites), "| 引用次数:", total)

print("\n===== 2. 各引用所在句子（抽查前 20 处） =====")
lines = tex.splitlines()
shown = 0
for i, l in enumerate(lines, 1):
    if "\\cite{" in l and shown < 20:
        ctx = l.strip()[:190]
        print(f"  L{i}: {ctx}")
        shown += 1

print("\n===== 3. 术语频次 =====")
for term in ["条件向量", "工况向量", "工况条件", "条件化", "隐变量", "潜变量", "潜空间", "隐空间", "检测延迟", "提前量"]:
    print(f"  {term}: {tex.count(term)}")

print("\n===== 4. 数字格式抽查（半角连字符负号 vs 数学负号） =====")
odd = re.findall(r"(?<![\$\w])-[0-9]+\.[0-9]+", tex)
print("  非数学模式负号数量:", len(odd), "示例:", odd[:8])
