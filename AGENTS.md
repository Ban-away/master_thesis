# 硕士毕业论文项目指南（给 AI agent）

> 本文件是**寻址与操作流程指南**，不包含论文具体内容、方法细节或实验数据。
> 所有技术细节请按需读取 `materials/` 下对应文件。

---

## 一、项目结构（去哪找什么）

```
2-论文过程/
├── AGENTS.md                              # 本文件
├── 第1章-绪论.md                          # 绪论草稿（markdown，已写好）
├── materials/                             # 参考素材（豆包产出，opencode直接读）
│   ├── ref-gaoxiaolong-structure.md      # 高小龙论文结构参考 + 我们论文的章节对应
│   ├── our-method-and-results.md         # 方法描述、实验数据、消融设计、数据冲突说明（已按 V5 口径重写）
│   ├── 论文框架-v1.md                    # 全文六章层级与递进逻辑（章节标题以此为准）
│   ├── ch1-refs.bib                      # 第1章 57 条文献条目，键名与 第1章-绪论.md 中的 \cite{} 一一对应
│   ├── fig-organization.tikz             # 图1-1 论文组织结构图的唯一权威版本（已编译验证）
│   └── lit-*.md / fig-*.md / data-*.md   # 后续豆包按需补充的文献摘要、图描述、数据提取
└── Yet-Another-LaTeX-Template-for-NPU-Thesis/   # LaTeX 工程（西工大官方模板）
    ├── yanputhesis-sample.tex            # 主文件（所有正文从这里写）
    ├── reference.bib                       # 参考文献（GB/T 7714-2015）
    ├── yanputhesis.cls                     # 文档类（不要改）
    └── figures/                            # 图片目录（没有就建）
```

### 其他绝对路径（不在本项目内，需要时读）

| 内容 | 路径 |
|---|---|
| Zotero 文献数据库 | `D:\weixw\Documents\Zotero\zotero.sqlite` |
| Zotero PDF 存储 | `D:\weixw\Documents\Zotero\storage\<key>\` |
| Zotero 全文缓存 | 每个 storage 文件夹下的 `.zotero-ft-cache` |
| 中期报告（V5 方案） | `C:\Users\weixw\Doubao\chats\2026-10-29\new-chat-2\midterm-report_work\v3_filled_d0.md` |

### 模板原始压缩包（不确定样式时参考）

- 文件：`Yet-Another-LaTeX-Template-for-NPU-Thesis-master.zip`（在当前目录下）
- 用途：当你不确定 yanputhesis 文档类支持哪些命令、封面怎么写、章节格式对不对时，**不用解压**，直接用 Python `zipfile` 模块读里面的示例文件参考：
  ```python
  import zipfile
  with zipfile.ZipFile("Yet-Another-LaTeX-Template-for-NPU-Thesis-master.zip") as z:
      # 列出所有文件
      print(z.namelist())
      # 读示例主文件
      with z.open("Yet-Another-LaTeX-Template-for-NPU-Thesis-master/yanputhesis-sample.tex") as f:
          print(f.read().decode("utf-8"))
  ```
- 重点参考：`yanputhesis-sample.tex`（完整示例）、`yanputhesis.dtx`（文档类命令定义）、`reference.bib`（参考文献格式示例）

---

## 二、操作流程

### 写新章节前
1. 先 `ls materials/` 看有哪些素材
2. 读 `materials/ref-gaoxiaolong-structure.md` 了解章节结构对标
3. 读 `materials/our-method-and-results.md` 了解方法和数据
4. 写第N章前，先确认 materials/ 里有没有对应素材；没有就留占位

### 写正文时
1. 主文件是 `Yet-Another-LaTeX-Template-for-NPU-Thesis/yanputhesis-sample.tex`
2. 封面信息（题目/作者/学号/导师）在主文件开头的 `\title{}` `\author{}` 等命令里
3. 章节用 `\chapter{}` `\section{}` `\subsection{}`
4. 引用用 `\cite{}`，文献条目加到 `reference.bib`
5. 图放 `figures/`，表用 `booktabs` 风格

### 编译（不需要opencode自己跑命令）
- VS Code + LaTeX Workshop 已配置好**保存即自动编译**（XeLaTeX）
- 你写完 `.tex` 文件保存后，VS Code 会自动跑 latexmk -xelatex 并在右侧面板刷新 PDF
- **不要自己在终端跑 `latexmk` / `xelatex` / `bibtex` 命令**，会和 VS Code 的自动编译冲突
- 如果需要确认编译是否成功：看 VS Code 底部状态栏是否有错误提示，或看 OUTPUT 面板选 "LaTeX Workshop"
- 首次写完或改了参考文献后，VS Code 可能需要跑多遍编译，等它自动完成即可

---

## 三、工作分工

### 内容写作（豆包负责）
- 所有正文章节由豆包写成完整的 markdown 草稿，命名为 `第N章-xxx.md`，放在 `2-论文过程/` 根目录
- 素材类文件（文献摘要、图描述、数据提取）由豆包读 PDF/看图后产出到 `materials/`
- opencode 不负责组织正文内容，不负责编造或扩写

### 格式搬运（opencode 负责）
- opencode 的当前任务：把 `第N章-*.md` 的内容搬进 `yanputhesis-sample.tex` 对应章节
- 遵循 yanputhesis 文档类的命令风格（`\chapter{}` `\section{}` `\cite{}` 等）
- 处理参考文献引用、图表插入、公式 LaTeX 化
- 跑编译命令验证 PDF 输出
- 后续如需调整格式、补图、统一排版，再由用户指派

### 缺素材时
- 如果豆包写章节 md 时需要某篇 PDF 的具体内容，由用户告知后再读
- opencode 遇到需要素材但 `materials/` 里没有时，告诉用户，由用户找豆包补充，不要自己编

---

## 四、写作规范

1. 格式遵循 `yanputhesis.cls`，不要自己加 `\usepackage{ctex}` 或自设字号页边距
2. **不确定 yanputhesis 命令用法时**，用 zipfile 读上面那个压缩包里的 `yanputhesis-sample.tex` 示例对照，不要自己猜命令
3. 数学：行内 `$...$`，行间用 `equation` 环境，不要用 `$$...$$`
4. 语言：中文学术风格，用"本文"不用"我们"
5. 实验数据必须来自 `materials/our-method-and-results.md`，不要自己算或编
6. 参考文献格式用 `\bibliographystyle{nputhesis}`（已在主文件设好）
7. 第1章的书目条目在 `materials/ch1-refs.bib`，需合并进 `reference.bib`；键名已在正文中以 `\cite{key}` 写明，按原样保留，不要重命名
8. 图1-1 的做法是**复制** `materials/fig-organization.tikz` 到 `figures/`，不要重绘内容或改写其中的章节名（它与第1章 1.4 节的章节标题一一对应）
9. TikZ 节点文本不要依赖自动折行：pgf 与 xeCJK 的自动断行会报 Undefined control sequence，超长句请手动 `\\` 分行；半角竖线 `|` 紧跟在控制命令之后也会被误读，改用顿号或 `\textbar`

---

## 五、待办清单

- [ ] 把 `第1章-绪论.md`（已按新框架与 V5 口径重写）迁移到主 tex 文件，同目录 `figures/` 下的组织图需换成 `materials/fig-organization.tikz`
- [ ] 合并 `materials/ch1-refs.bib` 到 `reference.bib`
- [ ] 录入封面信息
- [ ] 第2-6章逐章撰写（每章开始前先检查 materials/ 有无对应素材，章节标题以 `materials/论文框架-v1.md` 为准）
