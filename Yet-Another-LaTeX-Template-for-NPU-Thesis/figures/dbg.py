import io, re
p = r"yanputhesis-sample.tex"
text = io.open(p, encoding="utf-8").read()
a = text.find(r"\chapter{多工况条件下的重构基准建模方法研究}")
b = text.find(r"\chapter{燃机运行异常检测方法的实验验证与分析}")
seg = text[a:b]
print("len", len(seg), "a", a, "b", b)
for m in re.finditer(r"\\section\{(.+?)\}", seg):
    print("SEC:", m.start(), m.group(1))
for m in re.finditer(r"\\subsection\{(.+?)\}", seg):
    print("SUB:", m.start(), m.group(1))