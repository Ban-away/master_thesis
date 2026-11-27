# 学位论文问题图重绘（2026-11-27）

## 修改范围

- 图 4-1 `fig-film-structure`：删除设计理由、编号说明和长段文字，合并次级步骤，保留隐变量支路与工况支路、FiLM 公式及连续箭头。
- 图 5-3 `fig-threshold-tradeoff`：删除操作点说明框、长标题和趋势解释，仅保留曲线、P99 标记、等 F1 线与阈值分位色条。
- 图 5-4 `fig-c12-arch`：改为两面板均值±标准差点线图，消除横轴方法说明重叠。
- 图 5-5 `fig-film-gain`：删除图内标题、解释行、参考线及显著性长串，仅保留数据集、配对均值±标准差和均值数值。
- 图 5-6 `fig-dynamic-response-validation`：重排四面板，修复双纵轴标题、刻度和相邻面板覆盖。
- 图 5-1 与表 5-5：在图 5-1 后设置 `\FloatBarrier`，使 5.1.6 小节标题与正文位于二者之间。

图 4-1、图 5-3、图 5-4、图 5-5 的图注同步精简。所有图按论文实际插入宽度 13.5 cm 设计，论文引用矢量 PDF；SVG 和可复现脚本保留为编辑源，PNG 仅用于预览。

## 数据来源

- 图 5-3：`1-中期考核/03_实验数据/sq_analysis_data.npz`，现场复算 24 个阈值分位的 F1、召回率和误报率；计算结果见 `threshold_tradeoff_data.csv`。
- 图 5-4：论文表 5-9 的四种架构均值与标准差，未改变数值。
- 图 5-5：论文表 5-12 的 D−A 配对增益及标准差，未改变统计口径。
- 图 5-6：本机 UCI-MGT、Independent 原始轨迹及 `mgt_model_comparison`、`independent_dynamic` 指标汇总。

## 复现

```powershell
& 'D:\Development\Environment\Python\Python310\python.exe' 'redraw_thesis_figures.py'
```

依赖：NumPy、Matplotlib、pandas、openpyxl。脚本仅重绘本目录五个图件，不修改原始实验数据。

## 验收

`validation.json` 记录 PDF 页数、实际尺寸、字体嵌入和栅格对象检查。五张 PDF 均为单页、宽 135 mm，字体全部内嵌。论文使用 XeLaTeX/latexmk 重新编译，并逐页目检图 4-1、图 5-1、表 5-5、图 5-3 至图 5-6。
