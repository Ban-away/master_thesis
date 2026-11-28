# -*- coding: utf-8 -*-
# 删除范式对照表中TS2Vec"未评估/未测"行,表只留已测两类;排除理由保留于散文。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_rm_ts2vec"
PAIRS = [
("三者的差异列于表~\\ref{tab:paradigm-compare}。",
 "预测式与掩码重构两类范式的定量差异列于表~\\ref{tab:paradigm-compare}。"),
("\\caption{三类预训练范式的对比}",
 "\\caption{两类预训练范式的对比}"),
("        对比表征 & TS2Vec & 表示空间的判别性 & 实例间可分 & 未评估 & 未测 \\\\\n",
 ""),
("对比表征未纳入本文对照，接口与任务性质两方面都有障碍。",
 "对比表征范式虽在第 2 章综述中讨论，但未纳入本文定量对照，接口与任务性质两方面都有障碍。"),
]
with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常:", bad); sys.exit(1)
shutil.copyfile(TEX, BAK)
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：%d 处" % len(PAIRS))
