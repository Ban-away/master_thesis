# -*- coding: utf-8 -*-
# 补充第5批：5.6 插入 FDI/Aero/GT 汇总图与 RCSD/MAPNA 慢时标补充句。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"

OLD = "而不能先验地认定为有效。\n\n本节补充结果与主实验形成互补。"
NEW = (
    "而不能先验地认定为有效。\n\n"
    "图~\\ref{fig:fdi-aero-gt-supplement} 汇总了上述三组结果：FDI 的配对 AUC 与定位准确率、AeroEngine 配对残差随噪声与跨个体的变化、GT-SysID 分目标的动态历史增益。\n\n"
    "\\begin{figure}[htbp]\n"
    "  \\centering\n"
    "  \\includegraphics[width=13.5cm]{figures/fig-fdi-aero-gt-supplement.png}\n"
    "  \\caption{配对一致性、噪声鲁棒性与动态增益补充汇总。（a）FDI DS03/DS04 的 obs--truth 配对 AUC 与 Top-1/Top-3 定位准确率（特权参考上界）；（b）AeroEngine 原 E3 配对残差的窗口级与航班级 AUC 随噪声及跨个体的变化；（c）GT-SysID 其余 30 条轨迹分目标的动态历史平均 NRMSE 增益（相对无驱动输入）}\n"
    "  \\label{fig:fdi-aero-gt-supplement}\n"
    "\\end{figure}\n\n"
    "此外，RCSD 与 MAPNA 两个慢时标数据集用作长期条件响应补充：RCSD 温度与转速的多变量条件响应测试 $R^2$ 分别为 0.931 与 0.874，MAPNA 单变量 LPT 排温自回归测试 $R^2$ 为 0.955。二者仅佐证正常条件响应与长期漂移的建模可行性，不含故障标签，不构成故障检测证据。\n\n"
    "本节补充结果与主实验形成互补。"
)

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()
if s.count(OLD) != 1:
    print("锚点异常，终止:", s.count(OLD)); sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_supplement_b5")
s = s.replace(OLD, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：5.6 插入汇总图与 RCSD/MAPNA 句")
