# 论文 LaTeX 编辑与编译规程

本规程记录本论文（`yanputhesis-sample.tex`）的修改、编辑、编译方式与约束边界，供后续接续修改时照办，避免重复踩坑。格式要求以《西北工业大学研究生学位论文写作指南（2025版）》为准（下称《指南》），本规程第二节给出其在模板中的落地方式。

> 最近一次对齐：2026-11-26。当前成品约 119 页、参考文献 99 条。页数与文献数随内容变化，验收时记录当前值并与上次对比，异常增删须查因。

---

## 一、工程结构与关键文件

| 项 | 路径 |
|---|---|
| 主 tex | `Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex` |
| 输出 PDF | 同目录 `yanputhesis-sample.pdf` |
| 模板 cls | 同目录 `yanputhesis.cls`（含格式补丁，见第二节） |
| 参考文献库 | 同目录 `reference.bib`；bst 用 `nputhesis.bst`（GB/T 7714，含 `//` 与 `/OL`） |
| 编译中间件 | 同目录 `yanputhesis-sample.xdv`（XeTeX 排版中间文件，PDF 由它生成） |
| 辅助脚本目录 | 同目录 `figures\`（所有 patch / 校验 / 取数 / 绘图脚本都放这里） |
| 权威实验数据 | `..\1-中期考核\03_实验数据\`（主结果 json/npz + `supplemental_validation_*.json` + `RCSD_MAPNA\` 等补充结果） |
| 专业绘图（**只读，勿覆盖**） | `..\1-中期考核\04_图表\专业绘图\`（`绘图_专业.py`、`图表说明.md`、p01–p10 十张 PNG） |
| 写作指南 | `..\2027年硕士研究生学位申请工作通知及相关材料\西北工业大学研究生学位论文写作指南（2025版）\` |

编译链是 XeLaTeX → xdv → xdvipdfmx → PDF。因此 **`pdfbytes` 与 `xdv` 字节数不是一回事**，判断 PDF 是否刷新要看 PDF 文件本身的 `LastWriteTime`，不能只看 xdv。

---

## 二、写作指南格式规范（2025版）及其落地

下列格式项已按《指南》修正并固化在模板中。**后续编辑不得破坏这些实现**；确需调整时，改后必须重新核对相应项。

### 2.1 页面与页眉页脚
- A4；页边距上下 25.4mm、左右 25mm；页眉距边界 15mm、页脚 17.5mm（cls `geometry`）。
- 页眉：奇数页=章标题、偶数页="西北工业大学硕士学位论文"；宋体小五、文武线（粗 3.4pt+细 0.6pt）。
- 页码：前置部分（摘要/目录）大写罗马数字，正文起阿拉伯数字连续；页脚 **小五 9pt** Times New Roman 居中（preamble `\fancyfoot[C,C]{\sXiaowu{\thepage}}`）。

### 2.2 章节与标题
- **正文各部分首页为另页奇数页**：preamble `\@openrighttrue`。
- 标题：一级黑体三号 16pt、二级黑体四号 14pt、三级黑体小四 12pt；**固定行距 20pt**；一级段前约 0.5 行+一空行、段后一空行，二/三级段前 0.5 行、段后 0 行（preamble `\titleformat`/`\titlespacing`）。
- 附录编号 **附录A/附录B**：`\setglossarysection{chapter}` + 重定义 `\@glossarysection`/`\@p@glossarysection` 为编号 `\chapter`；符号表 `\thenomenclature` 用编号 `\chapter`。

### 2.3 摘要与关键词
- 中文摘要标题黑体三号居中；正文宋体小四固定 20pt；**"关键词："黑体小四**，关键词 3–6 个、分号分隔、末词无标点、摘要下空一行。
- 英文摘要标题 TNR 三号加粗居中；标签 `Key words:`；目录条目用 `Abstract`。

### 2.4 正文
- 宋体小四固定 20pt（`\sDefault`=12pt/20pt）；西文 TNR；首行缩进 2 字符；主语统一"本文"。
- 术语/符号全文统一；缩略语首次出现注全称；法定计量单位；数字用法符合 GB/T 15835。

### 2.5 表格
- **通栏**：正文表格用 `tabularx{\textwidth}`，表宽与版心平齐。
- **单元格居中**：短列用 `C`（居中 X 列）、长文本列用 `X`（两端对齐）；全局 `\renewcommand{\tabularxcolumn}[1]{m{#1}}` 实现竖向居中。
- 三线表：上下线 1.5pt、中线 1pt（booktabs）；表中文字五号（cls `tabularx` 钩子）。
- **行高**：表内容五号 10.5pt、**行距 14pt**（preamble `\AtBeginEnvironment{tabularx/tabular/longtable}{\fontsize{10.5pt}{14pt}\selectfont}`），`\arraystretch=1.25`。指南只规定五号字号、未规定单倍行距；不得改回单倍（10.5pt）行距或 arraystretch<1.2，否则多行单元格贴行、行界不清。

### 2.6 插图
- 宽度 **≤13.5cm**（`\includegraphics[width=13.5cm]`），同类图尺寸一致；图题在图下居中。
- 结果图用 matplotlib 生成，脚本存 `figures\`，数据取自权威实验数据目录。

### 2.7 图表与正文间距（防大空洞，强制）
- 全部表/图用 `float` 宏包 **`[H]` 就地放置**，并全局 **`\raggedbottom`**；上下隙=`\intextsep`/`\textfloatsep`/`\floatsep`=10pt，表题注 `aboveskip=0/belowskip=0`。
- **大空洞的根因是 `\flushbottom` 垂直拉伸 + 浮动体推页**，仅调间距长度无效；必须 `[H]`+`\raggedbottom` 组合。
- 不得改回 `[htbp]`/`[t]`、不得删除 `\raggedbottom`，否则重现 60–200pt 空洞。新增图表一律 `[H]`。

### 2.7 参考文献
- 按 **GB/T 7714**（`nputhesis.bst`）：电子文献 `[EB/OL]`+发表/引用日期，会议析出 `[C]//`，数据集 `[DS/OL]`。
- 新增引用须核实来源真实可访问；著录项（作者/题名/刊名/年卷期页/DOI）与权威元数据一致。

### 2.8 封面
- 分类号 **TP183**（人工神经网络）；学校代码 10699、密级公开、学号、题目≤25字、导师带职称、培养单位、申请日期。

---

## 三、编辑方式：一律脚本化，不用手工替换

### 3.1 为什么不用直接改
正文体量大（约 125 页），改动成批出现。直接用编辑器或 `Edit` 逐处改有三个问题：
1. `Edit` 在 python 脚本改过文件后会报 **stale**，状态对不上；
2. 手工替换没有"锚点是否唯一"的护栏，短串会在全文多处命中，改出连锁错误；
3. 没有备份，改错无法回退到"某一批之前"。

因此统一走：**写 `patch_xxx.py` → 跑 → 失败即中止**。

### 3.2 脚本模板
每个 patch 脚本必须包含四个要素：锚点成对列表、唯一性断言、先备份再写、指定编码和换行。

```python
# -*- coding: utf-8 -*-
# 一句话说明这批改什么（首行用 # 注释，避免 docstring 双引号嵌套）。
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_xxx"

PAIRS = [
    ("原文整段锚点", "改写后文本"),
    # ...
]

with io.open(TEX, encoding="utf-8", newline="") as f:
    s = f.read()

bad = [(i, s.count(o)) for i, (o, n) in enumerate(PAIRS, 1) if s.count(o) != 1]
if bad:
    print("锚点异常，终止:", bad)
    sys.exit(1)

shutil.copyfile(TEX, BAK)          # 先备份
for o, n in PAIRS:
    s = s.replace(o, n)
with io.open(TEX, "w", encoding="utf-8", newline="") as f:
    f.write(s)                      # newline="" 保留原换行符
print("OK：%d 处完成" % len(PAIRS))
```

### 3.3 锚点规则
- **必须用完整长句或整段**，不用正则，不用短串。短锚点在全文多处命中，`count != 1` 必然 abort。
- 锚点里的 LaTeX 命令**原样保留**（`~`、`\cite{}`、`\ref{}`、`$...$`）；改写文本也原样带上。
- LaTeX 特殊字符在 python 串里转义：`\\cite`、`$\\gamma$`、`96\\%`。
- 一处改动对应一对，不塞两处不相关改动。一批控制 5–12 对。
- 批量结构转换（如 tabular→tabularx）须**逐项校验原结构规格**再替换，防错位。

### 3.4 编码与换行
- 读：`io.open(TEX, encoding="utf-8", newline="")`；写：`io.open(TEX, "w", encoding="utf-8", newline="")`。**`newline=""` 不能省**，否则 Windows 下换行被统一改写、diff 全文件变脏。
- 不要用 `Write` 覆盖已存在的 `.tex`；改 tex 只走脚本。改 cls 同样走脚本并备份。
- `Write` 新建脚本首行用 `#` 注释，不用双引号套双引号的 docstring。

### 3.5 备份链
按批序累加，不覆盖：`.bak_capseed`、`.bak_aigc1…25`、`.bak_supplement_b1…b5`、`.bak_format_b1/b2/b4`、`.bak_tablesfigs`、`.bak_references_b4` 等。
约定：**`.bak_xxx` 保存的是"该批应用之前"的状态**。回退前先看对应批次脚本的 `PAIRS`，确认那批改了什么。`.bak_*` 按 `.gitignore` 不入库。

---

## 四、编译方式

### 4.1 命令
```powershell
Set-Location -LiteralPath "D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
& "d:\Applications\texlive\2026\bin\windows\latexmk.exe" -xelatex -shell-escape -interaction=nonstopmode yanputhesis-sample.tex
```
- `-xelatex`：模板依赖 XeLaTeX（中文、字体）；`-shell-escape`：允许 `\write18`；`-interaction=nonstopmode`：不卡交互。
- 必须 `Set-Location` 到 tex 所在目录再编（模板用相对路径引图/bib）。

### 4.2 后台执行（必须）
全量编译远超前台上限，主动 `run_in_background=true`，再用 `job_output` 阻塞等待。改 cls/bib 会触发多轮重跑，耐心等收敛。

### 4.3 验收指标
```powershell
python figures\verify_deai.py
```
期望：`err=0`、`undefined=0`、`bibitem=<当前值，现99>`、`pages=<当前值，现119>`、`pdfbytes=<当前 PDF 字节>`、九个 AI 味词全 0。

| 指标 | 含义 | 出问题说明什么 |
|---|---|---|
| `err=0` | log 无 `! ` 致命错误 | 语法错、缺包、环境未闭合 |
| `undefined=0` | 无未定义引用 | `\ref`/`\cite` 键名错，或删内容带掉 label |
| `bibitem` | 参考文献条目数 | 变化说明误删/新增 bib 条目，须核对 |
| `pages` | 总页数 | 异常增删要查是否撑开版面或漏内容 |
| `pdfbytes` | PDF 实际字节 | 与上次差异过小要怀疑 PDF 没重新生成 |

**还要单独核对 PDF 的 `LastWriteTime` 确实刷新**（`Output written on ...xdv` 只代表排版完成）。

### 4.4 Overfull 基线
当前 **10 处**，均属模板自身或已知可接受：封面 3 处（13.53278 / 35.99998 / 47.99954pt）、目录/表目录页码若干（1.77748 / 1.31361 / 0.84975pt，三位数页码略超模板页码框）、声明 1 处（10.5092pt）、个别段落 <1pt（0.80869pt）。
**按 pt 值辨认，不按行号辨认**（行号随内容漂移）。**新增 Overfull 即意味着这轮改动撑坏版面**，须回改措辞或调表格列宽。表格通栏转换（tabularx）与插图调宽不应引入新 Overfull。

---

## 五、硬约束

### 5.1 内容层
- **论述润色时**数字、结论、引用、公式一律不动；改的是节奏与句式，不改事实。（若任务本身是更新实验结果，则按真实归档数据改，并同步摘要/正文/总结口径。）
- `\cite{}`、`\ref{}`、`\label{}`、`\begin{}\end{}`、表格结构、公式环境视为不可破坏的骨架。
- 不使用"作者""笔者"，统一"本文"。全文"实践单位"已清零，不得回填。
- 参考文献按 GB/T 7714 著录，新增引用须核实来源。（"不新增中文文献引用"仅是 AIGC 降率批次的历史约束，非通用规则。）

### 5.2 图表层
- **禁止覆盖 `04_图表\专业绘图\` 下任何原图**（p01–p10 原样保留）；**禁止运行 `绘图_专业.py` 主脚本**（会重出覆盖），核对取数逻辑只做 `py_compile`。
- 插图 ≤13.5cm、同类一致；表格通栏居中。入稿图统一在 `figures\`，重出脚本见第八节。
- 跑出图脚本前先查 `DATA`/`OUT` 是否旧目录名（曾踩到 `实验数据` 少 `03_` 前缀）。

### 5.3 数据层
- 论文实验数据**只能来自 `1-中期考核\03_实验数据\`**，不得引入实践单位数据。
- 涉及真实平台实测、AGT-7B 的叙述一律不得出现，也不得再设想"后续补实测"。
- **无故障标签的真实数据只作正常响应/漂移/受控合成异常验证，不得写成真实故障检出率**；`obs–truth` 配对是特权参考上界，不是部署输入。
- 改措辞时若某句依赖已删除的数据，整句删掉，不改成含糊表述硬留。

### 5.4 格式层
- 不得破坏第二节各项格式实现（奇数页起章、附录编号、标题字号行距、关键词黑体、表格通栏居中、图宽、GB/T 7714、分类号 TP183）。改动后重新核对相应项。

### 5.5 人工修改保护与 Gitee 同步（强制）
- **改 tex 前必须先读 `人工逐字修改进度.md`**，确认哪些章节段落是用户手工修改过的（受保护）。受保护段落**不得擅自修改**；确需修改时先向用户报告（改哪段、改什么、为什么），获同意后才动 tex。
- 修改完成并编译验收后，**commit + push 两个仓库**：`master_thesis`（论文 tex/图/脚本）与 `tsfm-acpe`（实验结果/脚本/文档），保持本地与 Gitee 一致。
- 若修改了受保护段落（已获批），在 `人工逐字修改进度.md` 对应行的"最后一次修改提交的 Gitee 编号"更新为新 commit；未触及的受保护行保持原编号。
- 非保护段落的修改也应在修订记录文档中留痕（批次、锚点、依据）。

### 5.6 数据口径与归档
- **最终综合评价指标为 paper5** = (F1 + PR-AUC + AUC_late + Precision + (1−FPR))/5；主结果、方法对比、三态对照均用它。v3 = (AUC_late + AUC_full + F1 + acc + (1−FPR))/5 仅为历史消融口径，不得与 paper5 混比；跨口径比较优先用 AUC(late)（阈值无关）。
- 实验数据归档除 `1-中期考核\03_实验数据\` 外，还包括 `tsfm-acpe/results/json/`（e3、restoreIN_c0、C12、RCSD_injection、3W_transition、C0_threestate 等）与 `方案与实验\实验结果\`。改数字时以这些归档为准。

---

## 六、AIGC 降率的专门口径（如开展该任务）

本节是降率任务的方法，与常规润色不同；**仅在开展 AIGC 降率时适用**。

### 6.1 报告是段落级打标，不是逐句
PaperYY AIGC 报告 HTML 用 CSS class 逐段打标：`<em class='high|medium|low' id='N'>TEXT</em>` 后跟概率弹层。报告首页"句子数"不能当逐句判定——提取出的"句子"平均数百字，实际是段落甚至跨段。一个自然段可能被切成多个相邻块；改一个段落可能同时解决多块，也可能因段内其他句式仍被判高。提取正则：`r"<em class='high' id='\d+'>(.*?)</em>(.{0,900}?)</div>"`。

### 6.2 已改/未改的判据
**不能用"块首前 N 字是否仍在 tex"判定已改**（同段多块时前缀常残留，会误判）。正确做法：按块号取**完整原文**（`python figures\dump_by_no.py 087 088 …`）肉眼核对，或"归一化去标点空白后整段 `in source`"作布尔判据；同一自然段多块只取一次改写机会。

### 6.3 改写手段
判据来自写作质量四条（Rule of Three / Binary Contrast Overuse / Mirror Structure / meta-commentary），**不是换同义词**（换同义词对检测器几乎无效还伤学术性）：
| 被判高句式 | 处理 |
|---|---|
| "其一…其二…"、"第一类…第二类…" | 句号断开，去序数词 |
| 段末"这说明/可概括为两点/据此正确表述是" | 删收束句，结论并入前句 |
| 排比分号句 | 拆短句，或改"前者…后者…" |
| 过密"这一结果/这一选择/这一判断" | 改"…因此…"或删 |
| 破折号插入解释 | 改冒号或分句 |
| "这一点决定了…/值得说明的是" | 删或改"…的决定因素是…" |

守住底线：保留学术正式感，**不为降率改成口语**；fact、数字、引用、结论不动。

### 6.4 效果只能用重跑检测验证
句法改动能把疑似率压到多少**无法从文本侧推断**；唯一验证是把改后 PDF 重新提交检测平台读新汇总。改到一定阶段先测一版再决定是否继续，不盲改到底。**知网/万方/维普结论不可互相推断，文本侧给不出可靠百分比。**

---

## 七、踩过的坑速查

| 现象 | 原因 | 对策 |
|---|---|---|
| `Edit` 报 stale | python 脚本先改过该文件 | 改走脚本 |
| `Write` 报 "File has not been read yet" | 目标文件已存在 | 先读，或换新文件名 |
| `Write` 脚本首行语法错 | docstring 双引号套双引号 | 首行改 `#` 注释 |
| PowerShell 内联 python 的 `\{` `\}` 吞字符 | 引号层数 | 一律写成 `.py` 再跑 |
| shell 内联 python 正则 `\b`/`\e` 被吞 | bash 双引号转义 | 写成脚本文件跑 |
| 页面跳转对不上 | 混淆物理页与印刷页 | PDF 物理页 = 印刷页 + 前置页偏移 |
| `Grep` 回传超大 | 对整个数据目录搜 | 加 `glob` 或指定单文件 |
| 浮点四舍五入错 | `f"{9.85:.1f}"` 得 9.8 | `Decimal(...).quantize(..., ROUND_HALF_UP)` |
| `novae_eval_data.npz` 报 Bad CRC-32 | 整文件遍历触发坏键 | 逐键 try/except |
| PDF 缩小页目检误判 | 红框/图例/小字不可靠 | 回 `figures\` 看原始 PNG |
| `findfont` 警告 | 中文字体回退 | 脚本自带宽度校验，警告无害 |
| 表格末行单字被断 | `p{}` 列宽不含列间距 | 用 tabularx 通栏自适应 |
| 附录前连续空白页 | 多重 `\cleardoublepage` 叠加 | 去掉冗余分页，编号章自带奇数页分页 |
| 缩写表/符号表无编号 | glossary 默认 `chapter*` | `\setglossarysection{chapter}`+重定义 `\@glossarysection` |
| 表格单元格顶对齐 | X 列默认 p | `\tabularxcolumn` 设 `m{#1}` 竖向居中 |
| matplotlib rcParam 报 KeyError | `grid.axis` 非法 | 用 `axes.grid.axis` |
| bundled python 无 matplotlib | 依赖包未含 | 绘图用系统 python（含 matplotlib） |

---

## 八、可复用的脚本清单（`figures\` 下）

**格式/内容编辑类**
| 脚本 | 作用 |
|---|---|
| `patch_format_cls.py` / `patch_format_tex.py` / `patch_format_b4.py` | 分类号 TP183、奇数页起章、附录编号、标题/页码字号、关键词黑体 |
| `patch_tables_figs.py` | 25 表通栏 tabularx+居中、16 图宽≤13.5cm |
| `patch_bib.py` / `patch_references_b4.py` | GB/T 7714 著录修正、数据集 @dataset、Moirai/Chronos 作者更正 |
| `patch_supplement_b1/b2/b5.py` | 5.6 补充实验、GPU 对照、FDI/Aero/GT 汇总图与 RCSD/MAPNA 句 |
| `patch_aigc_b1…b25.py` | AIGC 降率批量改写（历史批次） |

**绘图类**
| 脚本 | 作用 |
|---|---|
| `gen_fdi_aero_gt_fig.py` | FDI/Aero/GT 补充汇总三联板图 |
| `generate_dynamic_response_validation.py` | UCI-MGT/Independent 动态响应四联板图 |
| `gen_fig_n01_evidence.py` / `generate_fig_framework_v7.py` / `generate_ch5_figs_v3.py` / `draw_seed_stability.py` | 主叙事入稿图重出 |

**校验类**
| 脚本 | 作用 |
|---|---|
| `verify_deai.py` | 全局验收：err/undefined/bibitem/pages/pdfbytes + 九个 AI 味词 |
| `check_text_consistency.py` / `pdf_quote_check.py` | 正文数值与表图一致性、PDF 引文核对 |
| `recheck_latency.py` / `probe_corr2.py` / `audit_seeds.py` / `audit_ablation.py` | 各指标复算 |

**AIGC 报告解析类**（仅降率任务用）：`extract_aigc.py`、`locate_aigc.py`、`dump_aigc_blocks.py`、`dump_by_no.py`、`count_aigc.py` 等。

---

## 九、一次完整改动的标准流程

1. **先读 `人工逐字修改进度.md`**，标出受保护段落；明确改动范围，列"要碰的/不碰的"，对照任务原话核边界。涉及受保护段落先报告获批。
2. 只读取料，确认锚点原文与当前 tex 完全一致（**按内容找，不按行号找**）。
3. 写 `patch_xxx.py`，成对锚点，`count != 1` 中止；结构转换逐项校验原规格。
4. 跑脚本，看返回是否 `OK`。
5. 编译（后台 + `job_output` 等待收敛）。
6. 看 log：`^!` 必须 0，Overfull 不得超出 7 处基线。
7. `python figures\verify_deai.py`，各项符合；核对 PDF `LastWriteTime` 刷新。
8. 涉及格式项的，按第二节重新核对相应项（奇数页/附录编号/表通栏/图宽等）。
9. 抽检一两页 PDF 实际渲染，确认改动落到成品、排版没坏。
10. **commit + push 两仓库**（master_thesis / tsfm-acpe）；如改了受保护段落，更新 `人工逐字修改进度.md` 对应行 Gitee 编号；写修订记录留痕。
11. 交付说明：改了什么、边界在哪、哪些结论无法从文本侧推断、下一步验证什么。
