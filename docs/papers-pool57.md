# 芯谱论文覆盖第五十七圈（续抓 10 位 + 补位 8 位，Crossref 429 硬停，9 位完整，净增 11）

日期：2027-01-02。本批只写 `data/papers_pool57.csv`（净增 11 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand54-papers/`（不进公开仓）。本批先续抓第五十六圈因 429 未抓的 10 位（Armina Khakpour 起至 Can Cui），再按同口径队列续排补足 18 位；Crossref 在第 19 个请求（Can Cui 主查询）返回 429，按口径硬停不绕、未重试，其后 9 位（Can Cui 起至 Chun Lee）两槽均未抓（Can Cui 主查询一槽已发并得 429），待下圈优先续抓，不得视为已查无净增。因本批已触发 429，同轮 DOI 逐篇补核按口径记 0、未再发请求（见 `docs/papers-recheck-2027-01-02-round54.md`）。

## 选人（续抓 10 位 + 当前基线复算补位 8 位）

基线 HEAD 6749cb0（Expand53）的 `data/graph.json`（学者 21,813、论文 8,455）。前 10 位为第五十六圈已选未抓名单，机构锚同第五十六圈文档。补位按第五十六圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至五十六圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018），按（last_year 升序、paper_count 升序、姓名升序）排序；复算队列前端无新增简介插入者排在第五十六圈余量队列（Carl W. Fuller 起，均为 2 篇/2022）之前。贪心同簇去重：Chulmin Choi 与已选 Carl W. Fuller 共享图内两篇论文，按同簇规则 deferred 并顺延补位至 Chun Lee。补位 8 位为 Carl W. Fuller、Ce Shen、Chandrakanth Reddy Chappidi、Changting Pi、Chi-Yang Tseng、Christoph Preissl、Christopher Sutardja、Chun Lee。机构锚（仅作消歧/补召回用，不宣称为其现职）：Carl W. Fuller→University of California, San Diego（经 Drew Hall 簇）；Ce Shen→Tsinghua University（经 Anding Zhu 簇）；Chandrakanth Reddy Chappidi→Princeton University（经 Kaushik Sengupta 簇）；Changting Pi→University of Electronic Science and Technology of China（经 Xun Luo 簇）；Chi-Yang Tseng→University of California, San Diego（经 Yu-Hwa Lo/Drew Hall 簇）；Christoph Preissl→Johannes Kepler University Linz（经 Andreas Springer/Mario Huemer 簇）；Christopher Sutardja→Stanford University（经 Amin Arbabian 簇）；Chun Lee→Intel（经 Somnath Kundu 簇）。续抓 10 位机构锚同第五十六圈：Armina Khakpour→California Institute of Technology、Beomkon Kim→Samsung Electronics、Bingzheng Liu→Xidian University、Binjie Zhu→Tsinghua University、Bogdan Govoreanu→imec、Burak Gonen→Delft University of Technology、Xuefei Li→Peking University、Zitao Liao→University of California, Berkeley、Burhan Ahmad Mudassar→Georgia Institute of Technology、Can Cui→University of Texas at Austin。下表「补前入图篇数」为当前 graph `paper_count`。

待下圈优先续抓（本批已选但因 429 未抓，两槽均未发出，Can Cui 主查询一槽已发并得 429）：Can Cui、Carl W. Fuller、Ce Shen、Chandrakanth Reddy Chappidi、Changting Pi、Chi-Yang Tseng、Christoph Preissl、Christopher Sutardja、Chun Lee 共 9 位，下圈须先于余量队列续抓并逐 DOI 查重。

余量供下圈：9 位续抓之后，队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Corey Hu、Da Wei、Daniel Lopez、Davide Brunelli、Deboleena Roy、Diego Pena-Colaiocco、Donald Bethune、Dongfang Guan、Duixian Liu、Edith Beigne、Enrico Tabanelli 等（均为 2 篇/2022）。本批 deferred 1 位：Chulmin Choi（2 篇/2022，与 Carl W. Fuller 共享图内论文）。余量前列中 Felipe Garcia-Sanchez 与本批已选 Can Cui 共享图内论文，后续圈次如再选须先逐 DOI 查重。第五十一至五十六圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Armina Khakpour | rf/rfic | California Institute of Technology | 2 | 0 | 完整 |
| Beomkon Kim | pll | Samsung Electronics | 2 | 0 | 完整 |
| Bingzheng Liu | serdes | Xidian University | 2 | 0 | 完整 |
| Binjie Zhu | digital/eda | Tsinghua University | 2 | 1 | 完整 |
| Bogdan Govoreanu | analog/digital/eda | imec | 2 | 6 | 完整 |
| Burak Gonen | adc | Delft University of Technology | 2 | 0 | 完整 |
| Xuefei Li | device | Peking University | 2 | 3 | 完整 |
| Zitao Liao | power | University of California, Berkeley | 1 | 1 | 完整 |
| Burhan Ahmad Mudassar | analog | Georgia Institute of Technology | 2 | 0 | 完整 |
| Can Cui | analog/digital/eda | University of Texas at Austin | 2 | — | 主查询 429 硬停 |
| Carl W. Fuller | analog | University of California, San Diego | 2 | — | 未抓 |
| Ce Shen | rf/rfic | Tsinghua University | 2 | — | 未抓 |
| Chandrakanth Reddy Chappidi | pll/rf/rfic | Princeton University | 2 | — | 未抓 |
| Changting Pi | analog/pll | University of Electronic Science and Technology of China | 2 | — | 未抓 |
| Chi-Yang Tseng | analog/rf/rfic | University of California, San Diego | 2 | — | 未抓 |
| Christoph Preissl | analog/pll | Johannes Kepler University Linz | 2 | — | 未抓 |
| Christopher Sutardja | rf/rfic | Stanford University | 2 | — | 未抓 |
| Chun Lee | adc/pll | Intel | 2 | — | 未抓 |

合计净增 **11 篇**（唯一 DOI 11，逐人合计亦 11，批内无合著重复）。已完整抓取 9 位中净增 0 的 5 位不代表无论文（见漏检披露）；未抓 9 位净增未知。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 19 次请求，18 次 200、1 次 429（第 19 个请求，Can Cui 主查询，响应体为空）硬停不绕、未重试，余 17 槽位未发出；18 个 200 槽位中 15 个返回满页 1000 条，其余为 Armina Khakpour 主查询 952 条/机构补召回 122 条、Bogdan Govoreanu 机构补召回 41 条。未调用 OpenAlex/Semantic Scholar。本批触发 429 后同轮 DOI 补核未再发任何 Crossref 请求。
- venue 口径同第五十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十六圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为 APEC 会议、JESTPE、GRS Letters 及其他会议/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批已抓部分非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 11 篇构成：Binjie Zhu 1 篇——IEEE Sensors Journal 2021，合著 Zhihua Wang 图内 Tsinghua 簇。Bogdan Govoreanu 6 篇——TED 2021 四篇（其中两篇署名 imec、合著 Iuliana Radu/Alexander Grill 簇，另两篇合著 Eddy Simoen/Cor Claeys 的 imec 器件可靠性簇）、TNANO 2023 与 EDL 2025 均署名 IMEC 且 ORCID 一致。Xuefei Li 3 篇——IEDM 2022 三篇均署名 Huazhong University of Science and Technology、合著 Ru Huang/Yanqing Wu 图内簇（其机构锚 Peking University 与实际署名不符，锚仅作补召回、身份以署名与合著圈确证）。Zitao Liao 1 篇——TPEL 2021，合著 Robert Pilawa-Podgurski 图内簇、ORCID 与其图内 TPEL 2022 一致。
- 同名/存疑剔除 9 篇：Bingzheng Liu 名下 TCSI（TCSVT）2024 两篇（署名 Tianjin University、ORCID 与其 Xidian University/Zhangming Zhu 图内簇无交集）；Xuefei Li 名下 7 篇（TPEL 2021 电机控制、TKDE 2022、IEEE Sensors Journal 2025、TIE 2025、TII 2025、TGRS 2026、TVT 2026，署名与合著圈均与其 HUST 器件簇无交集、ORCID 不一致或缺失）。venue 误归剔除 12 篇：Zitao Liao 名下 APEC 会议 5 篇（container 为 Applied Power Electronics Conference，非 TPEL 期刊）与 Springer 书章 1 篇（Wide Bandgap Power Electronics）；Xuefei Li 名下 6 篇（ICSESS 会议误归 TSE、IEEE Geoscience and Remote Sensing Letters 误归 TGRS、JESTPE 误归 TPEL、ICEEMT/MEAI 会议误归 TMECH、ICPADS 会议误归 TPDS）。非研究剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–56 各批次）+ `data/graph.json` papers：DOI 集合 8,403、归一标题 8,421（去 ISSCC session 编号前缀）；已抓 9 位 venue 候选逐人合计 49 篇（Armina Khakpour 2、Beomkon Kim 2、Bingzheng Liu 4、Binjie Zhu 3、Bogdan Govoreanu 8、Burak Gonen 2、Xuefei Li 17、Zitao Liao 8、Burhan Ahmad Mudassar 3），其中已有重复 17 篇、同名/存疑剔除 9 篇、venue 误归剔除 12 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增 11 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十六圈续抓名单与当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TED 4、IEDM 3、EDL 1、IEEE Sensors Journal 1、TNANO 1、TPEL 1。
- 年份：2021 6、2022 3、2023 1、2025 1。
- topic：analog/mixed-signal 5、sensor/reference 3、device 2、power 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 19 次请求，18 次 200、1 次 429 硬停（第 19 个请求，Can Cui 主查询，响应体为空，未重试不绕），余 17 槽位未发出。Can Cui 起 9 位待下圈优先续抓，其净增未知，本批 11 篇净增仅覆盖已完整抓取的 9 位。
- 逐 DOI 复核：本批未做抽样复核；11 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Armina Khakpour 2、Beomkon Kim 2、Bingzheng Liu 412、Binjie Zhu 642、Bogdan Govoreanu 28、Burak Gonen 101、Xuefei Li 994、Zitao Liao 497、Burhan Ahmad Mudassar 70。Xuefei Li 末位顶近 1000，截断风险最高，其净增 3 为下限口径；Binjie Zhu 642、Zitao Liao 497 亦有残余截断风险。已抓 9 位图内论文均在候选中出现（Burhan Ahmad Mudassar 候选 3 篇含 1 篇既有批次重复）。
- 净增 0 的已抓 5 位（Armina Khakpour、Beomkon Kim、Bingzheng Liu、Burak Gonen、Burhan Ahmad Mudassar）均为 venue 候选全部重复或同名剔除，不代表无论文；未抓 9 位不得引用本批作无产出结论。
