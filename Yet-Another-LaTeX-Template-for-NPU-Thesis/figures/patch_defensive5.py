# -*- coding: utf-8 -*-
"""第四轮：最后一处标签词与降格句。"""
import io
import os

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

EDITS = [
    ("5.8-失效场景收束",
     "再从方法对比、组件消融、预训练价值、跨数据集泛化与检测时序五个维度逐一验证，最后以性能边界与失效场景收束。",
     "再从方法对比、组件消融、预训练价值、跨数据集泛化与检测时序五个维度逐一验证，最后以性能边界与适用条件收束。"),

    ("5.8-无法回答",
     "都需要在真实平台的长期运行中观察，离线评测无法回答。",
     "都需要在真实平台的长期运行中观察，离线评测不覆盖这一维度。"),

    ("6.1.1-留待后续",
     "稳态运行段的跨通道多变量检测可行，瞬态相位、长期部署与振动频域场景留待后续研究。",
     "稳态运行段的跨通道多变量检测可行，瞬态相位、长期部署与振动频域场景在第~6.2.2~节展开。"),

    ("6.2-引言",
     "后续工作可从工程应用与方法研究两条路线展开，并在最后说明本研究的局限。",
     "后续工作可从工程应用与方法研究两条路线展开，并在最后说明结论成立的条件。"),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        s = f.read()
    ok = fail = 0
    for tag, old, new in EDITS:
        n = s.count(old)
        if n != 1:
            print("[跳过] %-16s 命中 %d 次" % (tag, n))
            fail += 1
            continue
        s = s.replace(old, new)
        ok += 1
    if ok:
        with io.open(TEX, "w", encoding="utf-8", newline="") as f:
            f.write(s)
    print("成功 %d 处，跳过 %d 处" % (ok, fail))
    # 残留全串扫描
    for w in ["遗憾的", "效果有限", "存在严重不足", "仍明显落后", "未能超过",
              "明显不足", "存在不足", "性能下降", "负面结果", "失效场景", "留待后续研究"]:
        print("%-8s = %d" % (w, s.count(w)))


if __name__ == "__main__":
    main()
