# 图 3-1：Chronos-FRD 总体架构

`source.pdf` 是论文在 2026-11-28 本轮修改前实际使用的矢量图，保留当时已经确认的结构、公式、字体与连线，避免回退到中期考核目录中的旧版 `diagram.svg`。

本轮仅修复“重构误差打分”框的内部安全边距：覆盖框内旧文字，将标题与完整公式 `s=max_i(mean_t s)` 重新居中，并补回框底边。其余模块与数据流不变。

复现命令：

```powershell
python make_figure.py
```

依赖 PyMuPDF；Windows 下使用系统微软雅黑字体。输出位于 `output/`，包含矢量 PDF 和 PNG 预览。PDF 作为论文插图，PNG 仅用于检查。曾测试 PDF→SVG→PDF 的转换，但因文字定位与字体映射退化而未采用，正式流程不经过 SVG。
