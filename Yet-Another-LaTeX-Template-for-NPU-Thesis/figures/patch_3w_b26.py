# -*- coding: utf-8 -*-
# 第二十六批：§5.6 加入 3W 跨领域过渡态旁证（含图）。
import io, shutil, sys
TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
ANCHOR = "该结果属于真实正常数据上的合成异常验证，不含真实故障标签，不构成真实故障检出率证据。"
NEW = ANCHOR + "\n\n" + r"""作为跨领域过渡态旁证，在 Petrobras 3W 油气井多相流数据（非燃机）上以正常包络带基线按真实相位标签分层评估：过渡态故障的包络偏离 AUC 为 0.787，稳态故障仅 0.585（图~\ref{fig:3w-transition}）。这表明真实工业过程的过渡阶段比稳态携带更多可检测的动态偏离，但简单包络对稳态故障分辨力有限。该结果仅作跨领域旁证，不构成燃机验证。

\begin{figure}[htbp]
  \centering
  \includegraphics[width=13.5cm]{figures/fig-3w-transition.png}
  \caption{3W 跨领域过渡态旁证（正常包络带基线，非燃机）。（a）按真实相位分层的包络偏离 AUC：过渡态 0.787 高于稳态 0.585；（b）超包络通道比例均值：过渡态显著高于正常与稳态}
  \label{fig:3w-transition}
\end{figure}"""
with io.open(TEX, encoding="utf-8") as f:
    s = f.read()
if s.count(ANCHOR) != 1:
    print("锚点异常:", s.count(ANCHOR)); sys.exit(1)
shutil.copyfile(TEX, TEX + ".bak_3w_b26")
s = s.replace(ANCHOR, NEW)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：§5.6 加入 3W 跨领域旁证")