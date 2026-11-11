# -*- coding: utf-8 -*-
# 第25批：语体回调。上一轮为拆模板引入了少量口语化表述，此处改回学术语体。
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_aigc25"

PAIRS = [
    ("其卷积结构对通道间局部模式的刻画仍不够用", "其卷积结构对通道间局部模式的刻画仍显不足"),
    ("推理逐窗独立，不依赖未来数据；训练只要健康段与工况变量，不需要异常标注。",
     "推理逐窗独立，不依赖未来数据；训练仅需健康段与工况变量，不需要异常标注。"),
    ("又能以很小的参数代价把工况条件注入检测基准的做法，目前仍缺。",
     "又能以很小的参数代价把工况条件注入检测基准的做法，目前仍不多见。"),
    ("条件化无从发挥作用，结构越简越稳。", "条件化无从发挥作用，结构越简单越稳健。"),
    ("瞬态建模与频域分支管的是适用范围，漂移自适应与早期检测管的是长期可用性",
     "瞬态建模与频域分支对应适用范围，漂移自适应与早期检测对应长期可用性"),
]

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)

shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处完成，备份 %s" % (len(PAIRS), BAK))
