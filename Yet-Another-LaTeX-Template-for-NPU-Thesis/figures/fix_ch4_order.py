import io, re, shutil

p = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
shutil.copyfile(p, p + ".bak_ch4")
text = io.open(p, encoding="utf-8").read()

a = text.find(r"\chapter{多工况条件下的重构基准建模方法研究}")
b = text.find(r"\chapter{燃机运行异常检测方法的实验验证与分析}")
assert a > 0 and b > a

seg = text[a:b]
sec_start = seg.find(r"\section{本章小结}")
assert sec_start > 0
sub_start = seg.find(r"\subsection{本节小结}", sec_start)
assert sub_start > sec_start

pre = seg[:sec_start]
block = seg[sub_start:].rstrip() + "\n"
zhang = seg[sec_start:sub_start].rstrip() + "\n"

block = block.replace("本章验证侧重条件化组件本身", "本节验证侧重条件化组件本身")

closing = ("上述三项设计共同构成随工况连续变化的重构基准：条件表示给出工况的向量形式，"
           "特征线性调制把该向量转为隐空间上的缩放与平移，联合优化与零初始化保证其稳定成形。"
           "该基准的有效性由第~4.5~节的多工况验证给出，系统级对比、跨数据集泛化与能力边界分析在第~5~章展开。")
old_tail = "调制网络以零初始化启动，训练初期退化为恒等变换，保证联合训练稳定。"
assert old_tail in zhang
zhang = zhang.replace(old_tail, old_tail + "\n\n" + closing)

seg_new = pre + block + "\n" + zhang + "\n"
text = text[:a] + seg_new + text[b:]
io.open(p, "w", encoding="utf-8", newline="\n").write(text)

seg2 = text[text.find(r"\chapter{多工况条件下的重构基准建模方法研究}"):text.find(r"\chapter{燃机运行异常检测方法的实验验证与分析}")]
order = [m.group(1) for m in re.finditer(r"\\(section|subsection)\{(.+?)\}", seg2)]
print(" | ".join(order))
