# -*- coding: utf-8 -*-
"""第三轮：目检发现的遗留表述。"""
import io
import os

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

EDITS = [
    ("5.7.1-弱于界限",
     "该差距不是阈值选取问题，而是早期退化信号本身弱于可检测界限，属于数据层面的固有边界。",
     "该差距不来自阈值选取，而来自早期退化信号与健康波动在分布上的重叠，属于数据层面的固有边界。"),

    ("5.7.3-标题",
     r"\subsection{失效场景画像}",
     r"\subsection{三类适用条件}"),

    ("5.7.3-三类场景",
     "这三类场景与第~2.6~节真实平台适用性分析的结论相互印证，共同界定了框架的部署前提",
     "这三类条件与第~2.6~节真实平台适用性分析的结论相互印证，共同界定了框架的部署前提"),

    ("表5-14-标题",
     r"\caption{六类后处理与结构改进的系统验证结果}",
     r"\caption{判据层六类改进的得分变化}"),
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


if __name__ == "__main__":
    main()
