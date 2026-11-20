# -*- coding: utf-8 -*-
# D类修正：正文表格通栏(tabularx{\textwidth})+单元格居中；插图宽度<=13.5cm且同类一致。
import io
import re
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

# (原列规格校验, 新列规格) 按文档中 tabular 出现顺序（不含已是 tabularx 的 T2/T7）
QUEUE = [
    ("p{2.2cm}p{4.0cm}p{3.0cm}p{4.2cm}", "CXXX"),                 # T1 方法类别
    ("p{2.0cm}p{2.4cm}p{3.2cm}p{2.4cm}p{1.6cm}p{1.6cm}", "CCXXCC"),# T3 预训练范式
    ("p{2.4cm}p{3.6cm}p{2.2cm}p{1.8cm}p{3.4cm}", "CXCCX"),        # T4 条件化形式
    ("ccccc", "CCCCC"),                                            # T5 C-MAPSS子集
    ("p{2.8cm}p{3.2cm}p{3.4cm}p{4.8cm}", "CXXX"),                 # T6 划分方式
    ("p{3.2cm}p{3.2cm}p{3.2cm}p{3.0cm}", "CXXX"),                 # T8 失效模式
    ("p{3.2cm}p{2.6cm}p{4.2cm}p{2.4cm}", "CCXC"),                 # T9 设计需求
    ("lll", "CCX"),                                                # T10 张量形状
    ("p{3.3cm}p{4.5cm}p{2.2cm}p{4.2cm}", "CXCX"),                 # T11 归一化方案
    ("p{2.4cm}p{3.4cm}p{3.6cm}p{4.0cm}", "CXCX"),                 # T12 重构损失
    ("lc", "CC"),                                                  # T13 整体性能
    ("p{2.8cm}p{3.0cm}p{2.1cm}p{2.8cm}p{3.1cm}", "CXCXX"),        # T14 三条路线
    ("llll", "CCCC"),                                              # T15 实验配置
    ("lll", "CCX"),                                                # T16 资源开销
    ("cccc", "CCCX"),                                              # T17 训练轮数
    ("cccc", "CCCX"),                                              # T18 预热
    ("lcccl", "CCCCX"),                                            # T19 超参数
    ("lccc", "CCCC"),                                              # T20 方法对比
    ("lcccc", "CCCCC"),                                            # T21 基线差距
    ("lccc", "XCCX"),                                              # T22 消融
    ("llcc", "CCCC"),                                              # T23 范式对比
    ("llccc", "CCCCC"),                                            # T24 跨数据集
    ("cccccc", "CCCCCC"),                                          # T25 告警时刻
    ("cccccc", "CCCCCC"),                                          # T26 自标定
    ("lp{4.2cm}cp{4.4cm}", "CXCX"),                                # T27 六类改进
]

FIG_WIDTH = {
    "fig-engine-stations.png": "9cm",
    "fig-sensor-channels.png": "13.5cm",
    "fig-nc-redundancy.png": "13.5cm",
    "fig-nc-conditioning.png": "13.5cm",
    "fig-degradation-chain.png": "13.5cm",
    "fig-nc-envelope.png": "13.5cm",
    "fig-nc-degradation.png": "13.5cm",
    "fig-framework-arch.png": "13.5cm",
    "fig-seed-stability.png": "13.5cm",
    "fig-film-structure.png": "13.5cm",
    "fig-training.png": "13.5cm",
    "fig-threshold-joint.png": "13.5cm",
    "fig-threshold-tradeoff.png": "13.5cm",
    "fig-dynamic-response-validation.png": "13.5cm",
    "fig-sensor-onset.png": "13.5cm",
    "fig-n01-evidence.png": "13.5cm",
}

with io.open(TEX, encoding="utf-8", newline="") as f:
    text = f.read()

# 1. 全局 X 列竖向居中（m 列），实现单元格上下居中
anchor = "\\fancyfoot[C,C]{\\sXiaowu{\\thepage}}               % 页脚页码：Times New Roman 小五居中（指南3.2）"
if text.count(anchor) != 1:
    print("页脚锚点异常:", text.count(anchor)); sys.exit(1)
text = text.replace(anchor, anchor + "\n\\renewcommand{\\tabularxcolumn}[1]{m{#1}}             % 表格X列竖向居中（指南3.5.3单元格居中）")

# 2. 顺序转换 tabular -> tabularx
lines = text.split("\n")
qi = 0
converted = 0
begin_re = re.compile(r"^(\s*)\\begin\{tabular\}\{(.+)\}\s*$")
end_re = re.compile(r"^(\s*)\\end\{tabular\}\s*$")
for idx, ln in enumerate(lines):
    mb = begin_re.match(ln)
    if mb:
        if qi >= len(QUEUE):
            print("tabular 数量超出预期"); sys.exit(1)
        orig_expect, new_spec = QUEUE[qi]
        orig_actual = mb.group(2).replace(" ", "")
        if orig_actual != orig_expect.replace(" ", ""):
            print(f"列规格不匹配 @line{idx+1}: 期望[{orig_expect}] 实际[{mb.group(2)}]"); sys.exit(1)
        lines[idx] = f"{mb.group(1)}\\begin{{tabularx}}{{\\textwidth}}{{{new_spec}}}"
        print(f"T{qi+1}: {orig_actual} -> {new_spec}")
        qi += 1
        converted += 1
        continue
    me = end_re.match(ln)
    if me:
        lines[idx] = f"{me.group(1)}\\end{{tabularx}}"
if qi != len(QUEUE):
    print(f"转换数量不符: {qi}/{len(QUEUE)}"); sys.exit(1)
text = "\n".join(lines)

# 3. 插图宽度
for name, w in FIG_WIDTH.items():
    pat = re.compile(r"(\\includegraphics\[width=)[^\]]*(\]\{figures/" + re.escape(name) + r"\})")
    text, n = pat.subn(lambda m: m.group(1) + w + m.group(2), text)
    if n != 1:
        print(f"插图替换异常 {name}: {n}"); sys.exit(1)

shutil.copyfile(TEX, TEX + ".bak_tablesfigs")
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print(f"OK：表格转换 {converted} 个，插图 {len(FIG_WIDTH)} 张，X列竖向居中已设")
