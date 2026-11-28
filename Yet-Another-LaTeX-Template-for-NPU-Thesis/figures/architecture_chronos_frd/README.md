# 图 3-1：Chronos-FRD 总体架构

`source.pdf` 是论文在 2026-11-28 本轮修改前实际使用的矢量图，保留当时已经确认的结构、公式、字体与连线，避免回退到中期考核目录中的旧版 `diagram.svg`。

本轮修复“重构误差打分”框的内部安全边距，并删除早期修补留下的白色矢量补丁。标题与完整公式 `s=max_i(mean_t s)` 重新居中，框底边保持完整。其余模块与数据流不变。

复现命令：

```powershell
python make_figure.py
```

依赖 PyMuPDF；Windows 下使用系统微软雅黑字体。默认直接输出到 `figures/` 正式图件位置，包含矢量 PDF 和 PNG 预览；也可通过 `FIGURE_OUTPUT_DIR` 环境变量把候选输出写到独立检查目录。PDF 作为论文插图，PNG 仅用于检查。曾测试 PDF→SVG→PDF 的转换，但因文字定位与字体映射退化而未采用，正式流程不经过 SVG。
