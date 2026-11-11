import io
p = r"yanputhesis-sample.tex"
with io.open(p, "r", encoding="utf-8") as f:
    t = f.read()
old = r"\includegraphics[width=0.86\textwidth]{figures/fig-n01-evidence.png}"
new = r"\includegraphics[width=0.96\textwidth]{figures/fig-n01-evidence.png}"
assert t.count(old) == 1, t.count(old)
with io.open(p, "w", encoding="utf-8", newline="") as f:
    f.write(t.replace(old, new))
print("ok")
