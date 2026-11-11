# 论文 LaTeX 编辑与编译规程

本文记录本论文（`yanputhesis-sample.tex`）实际采用的修改、编辑、编译方式及其约束边界，供后续接续修改时照办，避免重复踩坑。

---

## 一、工程结构与关键文件

| 项 | 路径 |
|---|---|
| 主 tex | `Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex` |
| 输出 PDF | 同目录 `yanputhesis-sample.pdf` |
| 模板 cls | 同目录 `yanputhesis.cls` |
| 编译中间件 | 同目录 `yanputhesis-sample.xdv`（XeTeX 排版中间文件，PDF 由它生成） |
| 辅助脚本目录 | 同目录 `figures\`（所有 patch / 校验 / 取数脚本都放这里） |
| 权威实验数据 | `..\1-中期考核\03_实验数据\`（11 个 json + 3 个 npz） |
| 专业绘图（**只读，勿覆盖**） | `..\1-中期考核\04_图表\专业绘图\`（`绘图_专业.py`、`图表说明.md`、p01–p10 十张 PNG） |

编译链是 XeLaTeX → xdv → xdvipdfmx → PDF。因此 **`pdfbytes` 与 `xdv` 字节数不是一回事**，判断 PDF 是否刷新要看 PDF 文件本身的 `LastWriteTime`，不能只看 xdv。

---

## 二、编辑方式：一律脚本化，不用手工替换

### 2.1 为什么不用直接改

正文体量大（117 页、约 11 万字），改动成批出现（一次十几到上百处）。直接用编辑器或 `Edit` 逐处改有三个问题：

1. `Edit` 在 python 脚本改过文件后会报 **stale**，状态对不上；
2. 手工替换没有"锚点是否唯一"的护栏，短串会在全文多处命中，改出连锁错误；
3. 没有备份，改错无法回退到"某一批之前"。

因此统一走：**写 `patch_xxx.py` → 跑 → 失败即中止**。

### 2.2 脚本模板

每个 patch 脚本必须包含四个要素：锚点成对列表、唯一性断言、先备份再写、指定编码和换行。

```python
# -*- coding: utf-8 -*-
"""一句话说明这批改什么。"""
import io, shutil, sys

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_xxx"

PAIRS = [
    ("原文整段锚点", "改写后文本"),
    # ...
]

with io.open(TEX, encoding="utf-8") as f:
    s = f.read()

# 锚点计数必须为 1，否则中止，不写文件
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

### 2.3 锚点规则

- **必须用完整长句或整段**，不用正则，不用短串。短锚点（如单独一个"由此"）在全文几十处命中，`count != 1` 必然 abort。
- 锚点里的 LaTeX 命令要**原样保留**，包括 `~` 不换行空格、`\cite{}`、`\ref{}`、`$...$` 的写法。改写文本里也要原样带上。
- LaTeX 特殊字符在 python 字符串里要转义：`\\cite`、`$\\gamma$`、`96\\%`。
- 一处改动对应一对，**不要在一对里塞两处不相关的改动**，否则失败时分不清是哪条不对。
- 一批控制在 5–12 对。批量太大时，一处锚点失配就得整批重来。

### 2.4 编码与换行

- 读：`io.open(TEX, encoding="utf-8")`。
- 写：`io.open(TEX, "w", encoding="utf-8", newline="")`。**`newline=""` 不能省**，否则 Windows 下会把所有换行统一改写，diff 全文件变脏。
- 不要用 `Write` 工具覆盖一个已存在的 `.tex`（会报 "File has not been read yet"）。改 tex 只走脚本。
- `Write` 新建脚本时，**首行 docstring 里不能再用双引号嵌双引号**，用 `#` 注释代替。

### 2.5 备份链

按批序累加，不覆盖：

```
yanputhesis-sample.tex.bak_capseed   ← 版面压缩前的状态
yanputhesis-sample.tex.bak_aigc1     ← 第 1 批应用前
yanputhesis-sample.tex.bak_aigc2     ← 第 2 批应用前
...
yanputhesis-sample.tex.bak_aigc19    ← 第 19 批应用前（20261108 首轮，已改 143/183 块）
yanputhesis-sample.tex.bak_aigc20    ← 第 20 批应用前（20261108 次轮起点）
yanputhesis-sample.tex.bak_aigc21
yanputhesis-sample.tex.bak_aigc22
yanputhesis-sample.tex.bak_aigc23
yanputhesis-sample.tex.bak_aigc24
yanputhesis-sample.tex.bak_aigc25    ← 第 25 批应用前（= 当前最新备份）
```

20261108 次轮（b20–b25，共 42 处）针对 PaperYY 报告 17.9% 的残留：b20–b24 逐块改写剩余
40 个未改块，b25 回调 b20–b24 引入的 5 处口语化表述。改后 183 块原文全部消失，
页面数、bibitem 数不变。

约定：**`.bak_aigcN` 保存的是"第 N 批应用之前"的状态**。要回退到第 N 批之后的效果，就把 `.bak_aigcN+1` 拷回去。回退前先看一眼对应批次脚本的 `PAIRS`，确认那批到底改了什么。

---

## 三、编译方式

### 3.1 命令

```powershell
Set-Location -LiteralPath "D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis"
& "d:\Applications\texlive\2026\bin\windows\latexmk.exe" -xelatex -shell-escape -interaction=nonstopmode yanputhesis-sample.tex
```

- `-xelatex`：模板依赖 XeLaTeX（中文、字体）。
- `-shell-escape`：允许 `\write18`，供模板或包调用外部命令。
- `-interaction=nonstopmode`：不卡在交互提示上，否则会永久挂起。
- 必须 `Set-Location` 到 tex 所在目录再编，模板用相对路径引图和 bib。

### 3.2 后台执行（必须）

全量编译远超前台 15 秒阈值，会被自动转后台。规范做法是**主动** `run_in_background=true`，再用 `TaskOutput` 阻塞等待：

```powershell
& "...\latexmk.exe" -xelatex -shell-escape -interaction=nonstopmode yanputhesis-sample.tex 2>&1 `
  | Select-String -Pattern "^!|Overfull|Output written" | Select-Object -Last 10
```

然后用返回的 `task_id` 调 `TaskOutput(block=true, timeout=300000)`。

**task_id 一次性**：任务结束后再查同一 id 会报 `TASK_NOT_FOUND`，不能凭记忆复用。

### 3.3 验收指标

编译完只看五件事，缺一不可：

```powershell
python figures\verify_deai.py
```

期望输出：

```
err=0
undefined=0
bibitem=96
pages=117
pdfbytes=<当前 PDF 字节数>
残留检查：九个 AI 味词全 0
```

| 指标 | 含义 | 出问题说明什么 |
|---|---|---|
| `err=0` | log 里无 `! ` 开头致命错误 | 语法错误、缺包、环境未闭合 |
| `undefined=0` | 无未定义引用 | `\ref`/`\cite` 键名错，或删除内容时带掉了 label |
| `bibitem=96` | 参考文献条目数 | 数量变化说明误删了 `\bibitem` 或 bib 条目 |
| `pages=117` | 总页数 | 增页说明改动撑开了版面；减页要查是否漏内容 |
| `pdfbytes` | PDF 实际字节 | 与上次差异过小要怀疑 PDF 没重新生成 |

**还要单独核对 PDF 的时间戳**：

```powershell
Get-Item -LiteralPath "yanputhesis-sample.pdf" | Select-Object Length, LastWriteTime
```

`Output written on ...xdv` 只代表排版完成；PDF 要由 `xdvipdfmx` 转换，一般随 latexmk 自动完成，但要确认 `LastWriteTime` 确实变了。

### 3.4 Overfull 基线

恒定 **4 处**，均属模板自身或已知可接受：

| 位置 | 值 |
|---|---|
| 模板 L193 | `13.53278pt` |
| 模板 L207 | `35.99998pt` |
| 模板 L207 | `47.99954pt` |
| 正文 | `10.5092pt` |

**按 pt 值辨认，不按行号辨认**——改一段正文，后面所有行号都会漂移。新增 Overfull 就意味着这轮改动撑坏了版面，要回去改措辞或调整表格列宽。

---

## 四、硬约束

### 4.1 内容层

- **数字、结论、引用、公式一律不动。** 改的是论述节奏和句式，不改事实。
- `\cite{}`、`\ref{}`、`\label{}`、`\begin{}\end{}`、表格 tabular 结构、公式环境，全部视为不可破坏的骨架。改写文本必须原样带上这些片段。
- 不使用"作者""笔者"，统一"本文"。全文"实践单位"已清零，不得回填。
- 不新增中文文献引用。不引用 `gaoxiaolong2026`。

### 4.2 图表层

- **禁止覆盖 `04_图表\专业绘图\` 下任何原图**（p01–p10 必须原样保留）。
- **禁止运行 `绘图_专业.py` 主脚本**——它会重出并覆盖那 10 张 PNG。要核对它的取数逻辑，只做 `py_compile`。
- 图 5-3 与表 5-6 曾被判定"重复"，实际不重复（表是 13 基线方法对比，图是 80–99.9 分位共 24 点的权衡曲线），**未删，勿再删**。
- 入稿图统一在 `figures\` 下，重出脚本：图 5-7 `gen_fig_n01_evidence.py`、图 3-1 `generate_fig_framework_v7.py`、图 5-4 `generate_ch5_figs_v3.py`、图 3-2 `draw_seed_stability.py`。
- 跑 ch3/ch5 其余出图脚本前，**先查脚本里的 `DATA` / `OUT` 是否还是旧目录名**（曾两度踩到 `实验数据` 少了 `03_` 前缀）。

### 4.3 数据层

- 论文实验数据**只能来自 `1-中期考核\03_实验数据\`**，不得引入实践单位数据。
- 涉及真实平台实测、AGT-7B 的叙述一律不得出现，也**不得再设想"后续补实测"**。
- 改措辞时若某句依赖已删除的数据，整句删掉，不要改成含糊表述硬留。

---

## 五、AIGC 降率的专门口径

这一节是本轮降率工作的核心方法，与常规润色不同，单独说明。

### 5.1 报告是段落级打标，不是逐句

PaperYY AIGC 报告的 HTML 用 CSS class 逐段打标：

```html
<em class='high|medium|low' id='N'>TEXT</em>
<!-- 紧跟 aigc-detection-chance-popover 弹层，内含"AI生成的可能性为：X%" -->
```

报告首页写的"句子 11,842"不能当逐句判定看——提取出的"句子"平均 **339.4 字**，最长 **24,213 字**，实际是段落甚至跨段。因此：

- 一个自然段可能被切成多个相邻标记块（id 相邻、概率相近、前缀相同）；
- 改动一个段落，可能同时"解决"好几个块；
- 也可能改了半天，块仍然被判高，因为段落里还有别的句式命中。

提取正则必须是这个形状才能同时抓到等级和百分比：

```python
r"<em class='high' id='\d+'>(.*?)</em>(.{0,900}?)</div>"
```

### 5.2 已改／未改的判据（这里栽过跟头）

**不能用"块首前 N 字是否仍在 tex 中"来判定已改。** 同一段被切成多块时，改成后前缀往往还留着，于是已改块被误判为"未改"，导出清单里混进大量已完成项；照清单逐块改，会反复改动同一段，把已经改顺的句子越改越糟。

正确做法：

1. 按块号取出**完整原文**（`python figures\dump_by_no.py 087 088 ...`），肉眼确认措辞是否还是原样；
2. 或以"归一化去标点空白后整段 `in source`"作布尔判据；
3. 同一自然段的多个块**只取一次改写机会**。

本轮实测：前缀法报"未改 96 块"，实际核对后发现其中相当一部分早已改过。最终以整段核对为准，183 块中 **90 块**原文确已消失。

### 5.3 改写手段

判据来自 `writing_quality_check.md` 四条（Rule of Three / Binary Contrast Overuse / Mirror Structure / meta-commentary），**不是换同义词**——换同义词对检测器几乎无效，还会伤学术性。

| 被判高的句式 | 处理 |
|---|---|
| "其一是…其二是…"、"第一类…第二类…" | 句号断开，去掉序数词 |
| 段末"这说明/可概括为两点/据此，正确表述是" | 删掉收束句，结论并进前句 |
| 排比分号句"出力下降、热耗上升、排放超标" | 拆短句，或改"前者…后者…" |
| 过密的"这一结果/这一选择/这一判断" | 改"…因此…"，或直接删 |
| 破折号插入解释 | 改冒号，或直接分句 |
| "这一点决定了…"、"值得说明的是" | 删，或改"…的决定因素是…" |

同时守住底线：保留学术体裁的正式感，**不为降率把论文改成口语**。fact、数字、引用、结论不动。

### 5.4 效果只能用重跑检测验证

句法改动能把疑似率压到多少，**无法从文本侧推断**。段落级标记意味着任何残留的原句式都可能继续触发判定。唯一验证方式是把改后的 PDF 重新提交 PaperYY 跑一次 AIGC 检测，读新的汇总页。

建议做法：改到一定阶段就先测一版再决定是否继续，不要盲改到底——可能早过线，白伤文字。

---

## 六、踩过的坑速查

| 现象 | 原因 | 对策 |
|---|---|---|
| `Edit` 报 stale | python 脚本先改过该文件 | 改走脚本，或 `[IO.File]::WriteAllText` |
| `Write` 报 "File has not been read yet" | 目标文件已存在 | 先 `Read`，或换新文件名 |
| `Write` 脚本首行报语法错 | docstring 里双引号套双引号 | 首行改 `#` 注释 |
| PowerShell 内联 python 的 `\{` `\}` 正则会吞字符 | 引号层数问题 | 一律 `Write` 成 `.py` 再 `python figures\x.py` |
| `Read` 的 `pages` 报 Invalid | 传了 `"30,42"` 这种逗号分隔 | 只接受单页 `"5"` 或页段 `"84-87"` |
| 页面跳转对不上 | 混淆物理页与印刷页 | **PDF 物理页 = 印刷页 + 17** |
| `Grep` 回传 1 MB+ | 对整个 `03_实验数据` 目录搜 | 一律加 `glob` 或指定单文件 |
| `rg` 报 regex parse error | 模式里 `{` 与 `_` 组合 | 换写法或改用 python |
| 浮点四舍五入错 | `f"{9.85:.1f}"` 得 `"9.8"` | 用 `Decimal(...).quantize(..., ROUND_HALF_UP)` |
| `novae_eval_data.npz` 报 `Bad CRC-32` | 整文件遍历触发坏键 | 逐键 try/except |
| PDF 缩小页目检误判 | 红框位置、图例条数、小字数值都不可靠 | 回 `figures\` 看原始 PNG |
| 图内小字/子图数看不清 | 同上 | 同上，不要靠 PDF 渲染页下结论 |
| `findfont` 警告 | 中文字体回退 | `generate_fig_framework_v7.py` 自带宽度校验，警告无害 |
| 表格末行单字或词被断 | `p{}` 列宽不含列间距 | 四列 ≤14.2cm、五列 ≤13.8cm |

---

## 七、可复用的脚本清单（`figures\` 下）

**编辑类**

| 脚本 | 作用 |
|---|---|
| `patch_aigc_b1.py` … `patch_aigc_b19.py` | AIGC 降率批量改写，每批独立、锚点唯一性断言、先备份 |
| `patch_aigc_b20.py` … `patch_aigc_b25.py` | 20261108 次轮（针对 17.9% 报告）：b20 高疑似5块+四重镜像开头、b21–b24 其余块、b25 语体回调 |
| `patch_noagt_batch1.py` … `batch14.py` | AGT 相关内容移除的批量改写 |

**AIGC 报告解析类**

| 脚本 | 作用 |
|---|---|
| `extract_aigc.py` | 从 HTML 提取标记块 + 百分比，去重后写出清单 |
| `locate_aigc.py` | 归一化回查 tex，定位行号与所属章节 |
| `dump_aigc_blocks.py` | 导出 high+medium 全块（概率 / tex 行号 / 完整原文） |
| `pick_aigc_targets.py` | 筛含典型模板标记的块 |
| `stat_aigc_pat.py` | 模板句式频次统计 |
| `dump_by_no.py` | **按块号导 tex 原文**（最常用） |
| `dump_left_1108.py` / `locate_left_1108.py` | 20261108 次轮：列出整段比对后仍未改的块 / 定位其 tex 行号并回显上下文 |
| `dump_lines.py` | 按行号导 tex 原文，支持多行号 |
| `count_aigc.py` | 统计已改／未改（注意前缀法的误判，见 5.2） |
| `list_left.py` | 列出未改块紧凑清单 |

**校验类**

| 脚本 | 作用 |
|---|---|
| `verify_deai.py` | 全局验收：err / undefined / bibitem / pages / pdfbytes + 九个 AI 味词 |
| `check_text_consistency.py` | 正文数值与表图一致性 |
| `pdf_quote_check.py` | PDF 引文核对 |
| `recheck_latency.py`、`probe_corr2.py`、`audit_seeds.py`、`audit_ablation.py` | 各指标复算 |

---

## 八、一次完整改动的标准流程

1. 明确改动范围，列出"要碰的"和"不碰的"，对照任务原话核一遍边界。
2. 只读取料，确认锚点原文与当前 tex 完全一致（行号会漂，**按内容找，不按行号找**）。
3. 写 `patch_xxx.py`，成对锚点，`count != 1` 中止。
4. 跑脚本，看返回是否 `OK`。
5. 编译（后台 + `TaskOutput`）。
6. 看 log：`^!` 必须为 0，Overfull 不得超出 4 处基线。
7. `python figures\verify_deai.py`，五项指标全部符合。
8. 核对 PDF 的 `LastWriteTime` 确实刷新。
9. 抽检一两页 PDF 实际渲染，确认改动落到成品、排版没坏。
10. 交付时说明：改了什么、边界在哪、哪些结论无法从文本侧推断、下一步该验证什么。
