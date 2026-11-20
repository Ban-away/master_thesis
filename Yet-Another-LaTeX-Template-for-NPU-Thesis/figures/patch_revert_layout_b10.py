# -*- coding: utf-8 -*-
# 第十批：按备份恢复章节小结、独立AI说明与表格间隔；摘要保留关键词。
import io
import shutil
import sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BACK = TEX + ".bak_layout_b8"
with io.open(TEX, encoding="utf-8") as f:
    current = f.read()
with io.open(BACK, encoding="utf-8") as f:
    backup = f.read()
shutil.copyfile(TEX, TEX + ".bak_revert_layout_b10")
current = current.replace("\\chapter{燃机运行异常检测方法的实验验证与分析}\\chapter{燃机运行异常检测方法的实验验证与分析}", "\\chapter{燃机运行异常检测方法的实验验证与分析}")
current = current.replace("\\chapter{总结与展望}\\chapter{总结与展望}", "\\chapter{总结与展望}")


def between(text, start, end, label):
    if text.count(start) != 1 or text.count(end) != 1:
        print("锚点异常", label, text.count(start), text.count(end))
        sys.exit(1)
    i = text.index(start)
    j = text.index(end, i)
    return i, j


def replace_between(text, start, end, replacement, label):
    i, j = between(text, start, end, label)
    return text[:i] + replacement + text[j:]


# 恢复第一章小结。
i, j = between(current, "本章围绕燃机运行异常检测", "\\chapter{时序大模型检测理论基础与燃机运行数据特性}", "第一章小结")
bi, bj = between(backup, "本章围绕燃机运行异常状态检测这一问题", "\\chapter{时序大模型检测理论基础与燃机运行数据特性}", "备份第一章小结")
current = current[:i] + backup[bi:bj] + current[j:]

# 恢复第四章小结。
i, j = between(current, "本章处理多工况下重构基准漂移的问题", "\\chapter{燃机运行异常检测方法的实验验证与分析}", "第四章小结")
bi, bj = between(backup, "本章处理多工况条件下重构基准的漂移问题", "\\chapter{燃机运行异常检测方法的实验验证与分析}", "备份第四章小结")
current = current[:i] + backup[bi:bj] + current[j:]

# 恢复第五章小结。
i, j = between(current, "本章在统一评测协议下完成方法对比", "\\chapter{总结与展望}", "第五章小结")
bi, bj = between(backup, "本章在统一评测协议下对 Chronos-FRD 框架做了系统验证", "\\chapter{总结与展望}", "备份第五章小结")
current = current[:i] + backup[bi:bj] + current[j:]

# 恢复表2-5与表2-6之间的原文和间隔。
i, j = between(current, "随机划分在本文场景下不可用", "N-CMAPSS 与 C-MAPSS 两类数据的用途见表~\\ref{tab:datasets}。", "表格间隔")
bi, bj = between(backup, "随机划分在本文场景下不可用", "两类数据的用途汇总于表~\\ref{tab:datasets}。", "备份表格间隔")
current = current[:i] + backup[bi:bj] + current[j:]

# 恢复独立的人工智能生成合成内容说明小节。
i, j = between(current, "此外，本文研究过程中使用人工智能工具辅助完成部分实验脚本编写、图表生成和文字修订。", "\\bibliographystyle{nputhesis}", "AI说明独立小节")
bi, bj = between(backup, "\\section{人工智能生成合成内容说明}", "\\bibliographystyle{nputhesis}", "备份AI说明独立小节")
current = current[:i] + backup[bi:bj] + current[j:]

# 仅删去摘要中的次要数据集名称，保留方法、主结果和关键词。
current = current.replace("；C-MAPSS 得分随工况数与故障类型数增加而下降，而非随机型变化；SKAB 与 UCI525 分别为 0.791 与 0.887", "")
current = current.replace("C-MAPSS scores decrease as operating conditions and fault types become more complex, while SKAB and UCI525 reach 0.791 and 0.887. ", "")

with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(current)
print("OK：已恢复小结、AI独立说明、表格间隔和关键词")
