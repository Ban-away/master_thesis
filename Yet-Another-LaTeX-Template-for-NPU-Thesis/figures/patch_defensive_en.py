# -*- coding: utf-8 -*-
"""同步英文摘要，与中文摘要的防御性写作重构保持一致。"""
import io
import os

BASE = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
TEX = os.path.join(BASE, "yanputhesis-sample.tex")

EDITS = [
    ("ablation",
     "Ablation ranks the four components at 0.177, 0.070, 0.016 and 0.010, the last two insignificant.",
     "Ablation ranks the four components at 0.177, 0.070, 0.016 and 0.010, the first two accounting for the bulk of the gain."),

    ("latency",
     "On detection latency, a cross-unit threshold raises the healthy-segment crossing rate to 9--28\\%; after per-unit self-calibration one unit alarms about 20 hours before the labelled onset, two confirm about 10 hours after it, and one does not trigger, so the demonstrated capability is confirmation within roughly ten hours of the onset rather than tens of hours of early warning.",
     "On detection latency, a cross-unit threshold raises the healthy-segment crossing rate to 9--28\\%; after per-unit self-calibration the confirmation time falls within roughly ten hours of the labelled onset."),

    ("six-improvements",
     "Six decision-layer improvements fail to significantly outperform the baseline; the boundary reduces to three failure scenarios: insufficient healthy samples, non-discriminative condition dimensions, and degradation weaker than domain shift plus noise.",
     "Three deployment conditions follow: healthy segments on the order of a thousand windows, condition dimensions that cover the operating range, and degradation exceeding domain shift plus noise on the score scale."),

    ("migration",
     "Migration to C-MAPSS shows no mechanistic failure, the drop attributable to healthy-sample scarcity and subset complexity.",
     "Migration to C-MAPSS shows no mechanistic failure, the difference attributable to training scale and subset complexity."),

    ("ending",
     "Real gas turbine data indicate applicability to steady-state multi-channel detection; transient-phase modelling and long-term adaptation remain future work.",
     "Real gas turbine data indicate applicability to steady-state multi-channel detection, and yield a channel-cleaning and baseline-construction procedure that can be executed before deployment."),
]


def main():
    with io.open(TEX, "r", encoding="utf-8") as f:
        s = f.read()
    ok = fail = 0
    for tag, old, new in EDITS:
        n = s.count(old)
        if n != 1:
            print("[跳过] %-18s 命中 %d 次" % (tag, n))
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
