# -*- coding: utf-8 -*-
"""补回被误删的正面优势：u20 提前约 20 小时是本文最强结果，不应随失败细节一起删掉。"""
import io
import os

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

EDITS = [
    ("摘要-补回20h",
     "改以机组内自标定阈值后，检测确认时点集中在退化标记点前后十小时量级。",
     "改以机组内自标定阈值后，一台机组在退化标记点前约 20 小时给出告警，其余确认时点落在标记点前后十小时量级。"),

    ("5小结-补回20h",
     "改以机组内自标定阈值后，检测确认时点集中在退化起点前后十小时量级。",
     "改以机组内自标定阈值后，一台机组在退化起点前约 20 小时给出告警，其余确认时点落在起点前后十小时量级。"),

    ("6章-补回20h",
     "检测延迟的评测显示跨机组共用阈值不成立，机组内自标定后检测确认时点集中在退化起点前后十小时量级。",
     "检测延迟的评测显示跨机组共用阈值不成立，机组内自标定后一台机组在退化起点前约 20 小时给出告警，其余确认时点落在起点前后十小时量级。"),

    ("en-补回20h",
     "after per-unit self-calibration the confirmation time falls within roughly ten hours of the labelled onset.",
     "after per-unit self-calibration one unit alarms about 20 hours before the labelled onset, while the remaining ones confirm within roughly ten hours of it."),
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
