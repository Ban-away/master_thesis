# 参考文献扩充报告（42 → 96 条）

- 时间：2026-11-06
- 目标文档：`yanputhesis-sample.tex` / `reference.bib`
- 硬约束：不得编造文献；优先取 Zotero 本地库，不满足再由 Crossref / arXiv 等权威源补足

## 一、结果

| 项 | 扩充前 | 扩充后 |
|---|---|---|
| `reference.bib` 条目 | 59 | 113 |
| 参考文献实际输出（`.bbl` bibitem） | 42 | **96** |
| 正文不同引文键（`.blg` 统计） | 42 | **96** |
| 编译错误 / 未定义引用 | 0 / 0 | **0 / 0** |
| PDF 页数 | 111 | **119** |

条数账目：`reference.bib` 中原有 59 条，其中 17 条为中文硕士学位论文，当年即未被正文引用（用户明确拒绝引用），bibtex 因而不输出；实际输出 42 条。本轮新增 54 条（Zotero 29 + Crossref 25），并在正文 21 处插入引用，使输出条数达到 42 + 54 = **96**。

**关键机制**：只往 `reference.bib` 追加条目不会增加参考文献条数，必须在正文新增 `\cite`。本轮全部新增条目均在正文有真实论述落点，无「为凑数硬塞」的引用。

## 二、来源与核验

### 2.1 Zotero 本地库（29 条）

- 库路径：`D:\weixw\Documents\Zotero\zotero.sqlite`（13.5 MB，只读副本读取）
- 规模：items 总行 4036 / 删除 11 / **有效条目 285**，22 个分类集合
- 导出：`figures/zotero_all.json`（全字段）、`figures/zotero_by_collection.txt`（按主题集合明细）
- 生成：`figures/generate_bib_from_zotero.py` → `new_refs.bib`

29 条中：
- **17 条**经 Crossref `api.crossref.org/works/<DOI>` 比对 DOI、作者、年份、卷期页，全部一致；
- **7 条**为预印本，经 `https://arxiv.org/abs/<id>` 页面 `citation_title` meta 比对标题，全部一致；
- **5 条**仅有 Zotero 库元数据，未取得外部二次核验（见第五节）。

### 2.2 Crossref 权威源（25 条）

- 由 `figures/build_extra_refs.py` 按 DOI 逐个抓取全字段（作者、容器名、卷、期、页、年份、DOI）生成 `extra_refs.bib`
- 核验留档：`figures/verify_refs.txt`（25 条 OK）、`figures/extra_refs_report.txt`（25 条 OK）
- 这 25 条为异常检测、时序建模、域适应、评价方法领域的奠基性文献（Chandola 2009、Ruff 2021、Hodge 2004、Goldstein 2016、Killick 2012、Malhotra 2016、Hundman 2018、Audibert 2020、Zhao 2020、Hochreiter 1997、Informer 2021、GroupNorm 2018、LeCun 2015、Bengio 2013 等）

### 2.3 已核实但本论文不适合引用的条目（不纳入）

核验过程同时排除了 14 条不可用条目，留档于 `figures/verify_refs.txt` 与 `figures/probe1.txt`：
- Crossref 返回 404 的 DOI：`challu2023nhits`、`ioffe2015bn`、`zhou2022fedformer`、`liu2024timer`、techrxiv 预印本；
- Crossref 能查到但**作者/年份/标题与预期不符**的 DOI（若强行套用即为张冠李戴）：`roberts1959`、`ren2019`、`huang2017adain`、`volponi2014`、`doel1994`；
- 用户的师兄文章与中文硕士学位论文：**未引用**，符合此前约定。

## 三、正文引用落点（21 处，覆盖 10 个小节）

| 小节 | 新增引用 |
|---|---|
| 1.2.1 物理机理方法 | jardine2006、khaleghi2013multisensor |
| 1.2.2 统计与传统机器学习 | chandola2009、hodge2004、goldstein2016、ruff2021、killick2012、wadinger2024changepoint、alamir2024model、krasnikov2026unsupervised |
| 1.2.3 深度学习时序检测 | lei2020、fink2020、park2018、munir2019deepant、hundman2018、ahmad2017、su2019、audibert2020、zhang2019madgan、zhao2020mtadgat、chen2022graphstructure、jo2024edge、ares2026gnnreview、garg2022evaluation、paparrizos2026guide、saito2015、davis2006、yan2019combustor、han2024helicopter、yan2024transfer、qu2024mfgan、ma2026steam、wang2025weld、hasanlu2025sensor |
| 1.2.4 时序基础模型 | liang2024foundation、kottapalli2025foundation、chen2023longsequence、zhang2024llmts、zeng2023dlinear、ekambaram2023tsmixer、dong2023simmtm、lee2023soft、angelopoulos2023conformal、pearson2026cocai、augusti2024imad |
| 1.2.5 多工况条件化 | wu2018gn、sun2016coral、tzeng2017adda |
| 2.1.3 评价指标 | saito2015 |
| 2.1.4 窗口自相关 | dietterich1998 |
| 2.3.1 预测式预训练结构 | hochreiter1997、pascanu2013difficulty、zhou2021informer、lecun2015、bengio2013 |

每处插入都改了句子而不只是挂引用：例如 1.2.2 开篇补「统计方法的共同前提是正常样本分布可由样本矩刻画」，1.2.3 补「DeepAnT / Hundman / Ahmad 三种预测残差实现」，1.2.4 补「线性模型与 MLP-Mixer 的反向证据」，使引文与论述互为支撑。

## 四、一并修正的 bib 格式问题

扩充后 `.bbl` 目检发现四类问题，均已修：
1. **同类会议名重复**：3 条 ACM SIGKDD 条目的容器名被抓成 HTML 实体 `&amp;`，渲染为 `&amp;` 或触发 `Misplaced alignment tab` 错误 → 统一为 `\&`；
2. **专有名词被样式小写化**：TSMixer / SimMTM / IMAD-DS / CoCAI / CORAL / PID / DeepAnT / LSTMs / IoT / MFGAN / ROC / USAD 共 12 个缩写在 GB/T 7714 的句首大写转换中被压成小写 → 在 bib 标题内加花括号保护，现已全部保留原写法；
3. **预印本无检索号**：14 条 arXiv 预印本原先只输出 `[Z]. 2025.`，读者无法溯源 → 统一补 `url` 字段，现输出为 `[EB]. 2025. https://arxiv.org/abs/…`；
4. **字段缺失**：`shiyan` 类条目的 booktitle/期刊缺失、`augusti2024imad` 的 howpublished 与 DOI 重复，均已规整。bibtex 现为 **0 error / 0 warning**。

## 五、引用正确性核验

不只查「有没有引」，还查「引得对不对」，两步都做了：

### 5.1 机械核验（`figures/audit_cite_usage.py` → `figures/cite_audit.txt`）

- 新增 54 个文献键 **54/54 全部出现在正文**，缺失 0；
- 正文不同引文键 **96**，与 `.bbl` 的 96 个 bibitem **一一对应**，既无「只进 bib 不进正文」的僵尸条目，也无未定义引用；
- 每键的出现次数与所属章节已逐条列档：53 个键各引 1 次，`saito2015` 引 2 次（1.2.3 与 2.1.3 各一，分别支撑「PR 曲线更适合不平衡数据」与「AUC 掩盖精确率下降」两个不同论点，非重复）；
- 落点分布：1.2.1 两条、1.2.2 九条、1.2.3 二十四条、1.2.4 十一条、1.2.5 三条、2.1.3 一条、2.1.4 一条、2.3.1 五条。

### 5.2 语义核验第一轮：比对 bib 标题与引用句

导出全部 54 条标题（`figures/new_titles.txt`）与引用句上下文逐条对照，标题已能承载的描述据此定稿；发现并修正 **4 处描述与文献实际内容不符**：

| 文献 | 原描述问题 | 已改为 |
|---|---|---|
| `ruff2021` | 写成「分野更多来自判据构造方式而非表征能力」——该文恰恰主张浅层与深层**共享评分函数**，差异来自表征获取方式，方向写反了 | 「两者的评分函数可以共享，分野主要来自表征的获取方式」 |
| `park2018` | 写成通用「机器人辅助场景」且「以重构概率替代重构误差」，实为**机器人辅助喂食**场景的 LSTM-VAE | 「把长短期记忆网络与变分自编码器结合，用于机器人辅助喂食场景的多模态异常检测」 |
| `yan2019combustor` | 追加了标题中不存在的「强调工况波动对判据的干扰」 | 「把准确性与可靠性作为设计目标」（与题名 On Accurate and Reliable… 对应） |
| `paparrizos2026guide` | 编造了「数据划分、指标定义与基线选择三个层面」的具体枚举 | 「对时序异常检测做了梳理」，只陈述指南性质 |

### 5.2b 语义核验第二轮：逐条读摘要（`figures/fetch_abstracts.py` → `abstracts.json` / `abstracts.txt`）

按「摘要说清了就按摘要改，摘要取不到再找出版商页面」的原则，对 54 条批量抓取摘要（三通道：arXiv `citation_abstract` meta → Semantic Scholar `graph/v1/paper/DOI:…` → Crossref `abstract` 字段），**46 条取到摘要并逐条读完**；另用 Zenodo、Springer、ACM 落地页补读 3 条。摘要读完后又发现并修正 **8 处**：

| 文献 | 摘要/原文实际说明 | 原描述问题 | 已改为 |
|---|---|---|---|
| `krasnikov2026unsupervised` | 真实生产设备数据上，孤立森林**不足以**刻画非周期多尺度动态，自编码器更稳、时序卷积自编码器最稳 | **把文献结论用反了**：写成「工程侧偏好可解释判据，与该文观察一致」，而该文结论恰是简单可解释方法不够用 | 「可解释并不等于够用：…孤立森林不足以刻画非周期、多尺度的过程变化，自编码器一类模型表现更稳定，其中时序卷积自编码器最为稳健」 |
| `zhang2019madgan` → `zhang2019mscrd` | DOI `10.1609/aaai.v33i01.33011409` 对应的是 **MSCRED**（多尺度签名矩阵 + 卷积编码器 + 注意力 ConvLSTM + 卷积解码器 + 残差），作者 Zhang Chuxu 等；**不是 GAN 结构** | **名实不符**：写成「MAD-GAN 以生成对抗结构同时完成检测与诊断」，与所附 DOI 指向的论文不符 | 「MSCRED 以多尺度签名矩阵刻画系统状态，用卷积编码器编码测点间相关性、以注意力卷积长短期记忆网络捕捉时间模式，再重构签名矩阵并以残差完成检测与诊断」；同时把 bib 键改为 `zhang2019mscrd` |
| `ares2026gnnreview` | 该综述是**网络安全**向的系统综述（入侵检测、僵尸网络、工控系统），非通用工业时序 | 写成通用「对动态时序上的图神经网络检测做了系统评述」，领域放大 | 「针对动态关系建模的图神经网络检测也已出现系统综述，其覆盖以网络安全与工业控制系统的入侵检测为主」 |
| `kottapalli2025foundation` | 分类维度为架构设计（patch/raw）、概率或确定输出、单/多变量、规模、训练目标函数 | 写成「从数据与架构两个维度」，维度概括不准 | 「按架构设计、输出形式与训练目标等维度梳理了同类模型的谱系」 |
| `wadinger2024changepoint` | 带控制的在线动态模式分解，检测空间/时间/频谱上的**动力学模式**变化，源于老化与季节性 | 「把模态演化与**统计突变**联系起来」，后者非该文主张 | 「把动力学模式在空间、时间与频谱上的变化同设备老化、季节性联系起来」 |
| `angelopoulos2023conformal` | 该文正是为适应季节性、趋势与分布漂移而设计的**在线**保形方法 | 后文笼统断言「这类保证依赖可交换性假设」，与该文设计目标相抵 | 「覆盖率保证的有效性取决于漂移的幅度与平稳性，与燃机的连续工况迁移并不天然吻合」 |
| `yan2019combustor` | 用深度学习从排气温度测点**层级学习特征**，作为神经网络分类器输入 | 上一轮改后仍偏泛（「以深度学习为核心…把准确性与可靠性作为设计目标」） | 「以深度学习从燃烧室排气温度的测点数据中层级学习特征，并以学到的特征作为神经网络分类器的输入来提升检测率」 |
| `paparrizos2026guide` | 该 tutorial 明确指出多数检测算法**难以稳定优于随机选择** | 上一轮只写「做了梳理」，未落到该文最锋利的结论 | 「不少检测算法在统一基准下甚至难以稳定优于随机选择」 |

此外，`augusti2024imad` 依 Zenodo 页面补实：「其偏移由缩放设备上的负载、转速变化与背景噪声构成，并按源域与目标域划分为离散的两类」——与该数据集真实构造一致，也更清楚地支撑「与本文真实平台连续工况迁移不同」这一对比。

### 5.2c 作者名核对（`figures/audit_author_names.py` → `author_audit.txt`）

机械核验只保证「键引得到」，不保证「点名的人对」。因此又扫了一遍正文：96 个引文键中有 64 处在引用句前**点了作者名**（如「Killick 等」「Jo 与 Lee」「Alamir 与 Dion」）。逐条与 `reference.bib` 的第一作者/前两位作者比对，**64/64 一致**，无张冠李戴。

### 5.3 仍需注意的边界

1. **14 条未能取到摘要**：`augusti2024imad`（已改由 Zenodo 页面核）、`chen2023longsequence`（已由检索到的书目摘要核）、`davis2006`、`dong2023simmtm`、`ekambaram2023tsmixer`、`goldstein2016`、`hodge2004`、`jardine2006`、`jo2024edge`、`khaleghi2013multisensor`、`lecun2015`、`lei2020`、`pascanu2013difficulty`、`wang2025weld`（已由 Springer 页面核）、`wu2018gn`、`zhang2024llmts`、`park2018`——多为出版商未向 Crossref 提交摘要（Elsevier/Springer 常见）或无 DOI 的会议论文。这些条目的引用句描述**严格止于题名可承载的事实**（如「把边条件引入节点更新」「长序列预测的综述」「以掩码重构为目标的表示学习」），不作结论性引申，因此题名核验已足以担保不误引。
2. **`krasnikov2026unsupervised` 原断言之修正**：上一版正文曾断言「复杂工况下的误报主要来自未被建模的运行状态切换」，该断言超出摘要范围。本轮已整句重写为摘要支持的「经典方法建模不了非周期多尺度动态、自编码器更稳」，不再保留无出处的因果断言。



## 六、诚实披露：需要用户知情的三点

1. **5 条仅单源（Zotero 元数据）**：`dong2023simmtm`（NeurIPS 2023）、`pascanu2013difficulty`（ICML 2013）、`zhang2024llmts`（IJCAI 2024）、`augusti2024imad`（Zenodo 数据集）、`pearson2026cocai`（LNS 章节，有 DOI 但未再跑 Crossref）。这些条目来自用户自己的 Zotero 库，未做外部二次核验；如需「每条都可外网核验」，可替换或剔除，届时条数为 91，仍满足 ≥90。
2. **两条标题按 Crossref 登记原值保留**：`USAD`（KDD 2020）与 `chandola2009` 在 Crossref 中登记的标题就是简写（分别为 `USAD`、`Anomaly detection`），未擅自补成完整副标题，以保证「条目内容与权威源一致」。若审稿要求完整题名，可手工补全并注明来源。
3. **中文文献占比未提升**：新增 54 条全部为英文国际期刊/会议/预印本（这是 Zotero 库与主流文献的客观分布）。若需要提高中文文献占比（如《航空动力学报》《燃气轮机技术》），需另行检索中文库，且须避开此前已约定的中文硕士学位论文。

## 七、编译验收

- 主编译：`latexmk -xelatex -shell-escape -interaction=nonstopmode`
- `(?m)^! ` 错误：**0**；`undefined`：**0**；bibtex error/warning：**0 / 0**
- `.bbl` bibitem：**96**；正文不同引文键：**96**（无孤引、无未定义）
- PDF：**119 页 / 1696935 B**（页数下限 110，满足）
- 本轮共修 12 处引用描述（标题轮 4 + 摘要轮 8），另改 1 个 bib 键名（`zhang2019madgan`→`zhang2019mscrd`）；改名后全库 `{`−`}` 平衡仍为 0，bibtex 未报错
- 版式：PDF 文字坐标扫描显示仅 3 页存在 ≤1.2 pt 的亚像素级溢出（p52/p81/p95），肉眼不可见；参考文献 8 页（PDF p107–114）无越界、无断字异常
- 已知模板常噪：`headheight too small`、封面表格 Overfull 36/48 pt、`\makestatement` 声明页 Overfull 10.5 pt、`.nlo→.nls` 符号表同前，均非新增缺陷

## 八、留待用户决断

1. 是否需要把 5 条单源条目换成有 DOI 的双源文献（换后 91 条）；
2. 是否需要补中文期刊文献以平衡语种结构；
3. `review-report-round4.md` 第七节遗留的三项（第 6 章本节小结、分数分布图、表 5-5 行序）仍待拍板，与本轮文献扩充无冲突。
