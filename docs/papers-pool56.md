# 芯谱论文覆盖第五十六圈（续抓 14 位 + 补位 4 位，Crossref 429 硬停，8 位完整，净增 4）

日期：2027-01-02。本批只写 `data/papers_pool56.csv`（净增 4 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `pool56-raw/`（不进公开仓）。本批先续抓第五十五圈因 429 未抓的 14 位（Alessandro Nadalini 起至 Burak Gonen），再按同口径队列续排补足 18 位；Crossref 在第 17 个请求（Armina Khakpour 主查询）返回 429，按口径硬停不绕、未重试，其后 10 位（Armina Khakpour 起至 Can Cui）两槽均未抓，待下圈优先续抓，不得视为已查无净增。

## 选人（续抓 14 位 + 当前基线复算补位 4 位）

基线 HEAD f7b9164（Expand52）的 `data/graph.json`（学者 21,693、论文 8,451）。前 14 位为第五十五圈已选未抓名单，机构锚同第五十五圈文档。补位按第五十五圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至五十五圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池约 2,128 位），按（last_year 升序、paper_count 升序、姓名升序）排序。因 Expand52 新增简介，队列前端插入 Xuefei Li（2 篇/2021，与 Yanqing Wu 簇）与 Zitao Liao（1 篇/2022，与 Robert Carl Nikolai Pilawa-Podgurski 簇）两位，排在第五十五圈余量队列（Burhan Ahmad Mudassar、Can Cui 起，均为 2 篇/2022）之前。补位 4 位为 Xuefei Li、Zitao Liao、Burhan Ahmad Mudassar、Can Cui；4 位与续抓 14 位及彼此均不共享任一图内论文，同簇去重无 deferred、无需顺延。机构锚（仅作消歧/补召回用，不宣称为其现职）：Xuefei Li→Peking University（经 Yanqing Wu 簇）；Zitao Liao→University of California, Berkeley（经 Pilawa-Podgurski 簇）；Burhan Ahmad Mudassar→Georgia Institute of Technology（经 Saibal Mukhopadhyay 簇）；Can Cui→University of Texas at Austin（经 Jean Anne Incorvia 簇）。续抓 14 位机构锚同第五十五圈：Alessandro Nadalini→University of Bologna、Alhad Daftardar→University of Michigan、Ali Afsahi→Broadcom、Ali Kiaei→Texas Instruments、Alix Trouillet→EPFL、Amitoj Singh→Samsung、Ana Claudia Arias→University of California, Berkeley、Anita Flynn→University of California, Berkeley、Armina Khakpour→California Institute of Technology、Beomkon Kim→Samsung Electronics、Bingzheng Liu→Xidian University、Binjie Zhu→Tsinghua University、Bogdan Govoreanu→imec、Burak Gonen→Delft University of Technology。下表「补前入图篇数」为当前 graph `paper_count`。

待下圈优先续抓（本批已选但因 429 未抓，两槽均未发出，Armina Khakpour 主查询一槽已发并得 429）：Armina Khakpour、Beomkon Kim、Bingzheng Liu、Binjie Zhu、Bogdan Govoreanu、Burak Gonen、Xuefei Li、Zitao Liao、Burhan Ahmad Mudassar、Can Cui 共 10 位，下圈须先于余量队列续抓并逐 DOI 查重。

余量供下圈：10 位续抓之后，队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Carl W. Fuller、Ce Shen、Chandrakanth Reddy Chappidi、Changting Pi、Chi-Yang Tseng、Christoph Preissl、Christopher Sutardja、Chulmin Choi、Chun Lee、Corey Hu、Da Wei、Daniel Lopez、Davide Brunelli、Deboleena Roy、Diego Pena-Colaiocco、Donald Bethune、Dongfang Guan、Duixian Liu、Edith Beigne、Enrico Tabanelli 等（均为 2 篇/2022）。余量前列中 Felipe Garcia-Sanchez 与本批已选 Can Cui 共享图内论文，后续圈次如再选须先逐 DOI 查重。第五十一至五十五圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Alessandro Nadalini | digital/eda/rf/rfic | University of Bologna | 2 | 2 | 完整 |
| Alhad Daftardar | digital/eda/serdes | University of Michigan | 2 | 0 | 完整 |
| Ali Afsahi | power | Broadcom | 2 | 0 | 完整 |
| Ali Kiaei | rf/rfic | Texas Instruments | 2 | 0 | 完整 |
| Alix Trouillet | digital/eda/rf/rfic | EPFL | 2 | 2 | 完整 |
| Amitoj Singh | rf/rfic | Samsung | 2 | 0 | 完整 |
| Ana Claudia Arias | analog | University of California, Berkeley | 2 | 0 | 完整 |
| Anita Flynn | digital/eda | University of California, Berkeley | 2 | 0 | 完整 |
| Armina Khakpour | rf/rfic | California Institute of Technology | 2 | — | 主查询 429 硬停 |
| Beomkon Kim | pll | Samsung Electronics | 2 | — | 未抓 |
| Bingzheng Liu | serdes | Xidian University | 2 | — | 未抓 |
| Binjie Zhu | digital/eda | Tsinghua University | 2 | — | 未抓 |
| Bogdan Govoreanu | analog/digital/eda | imec | 2 | — | 未抓 |
| Burak Gonen | adc | Delft University of Technology | 2 | — | 未抓 |
| Xuefei Li | device | Peking University | 2 | — | 未抓 |
| Zitao Liao | power | University of California, Berkeley | 1 | — | 未抓 |
| Burhan Ahmad Mudassar | analog | Georgia Institute of Technology | 2 | — | 未抓 |
| Can Cui | analog/digital/eda | University of Texas at Austin | 2 | — | 未抓 |

合计净增 **4 篇**（唯一 DOI 4，逐人合计亦 4，批内无合著重复）。已完整抓取 8 位中净增 0 的 6 位不代表无论文（见漏检披露）；未抓 10 位净增未知。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 17 次请求，16 次 200、1 次 429（第 17 个请求，Armina Khakpour 主查询，响应体为空）硬停不绕、未重试，余 19 槽位未发出；16 个 200 槽位中 9 个返回满页 1000 条，其余为 Alhad Daftardar 主查询 134 条/机构补召回 17 条、Ali Afsahi 机构补召回 9 条、Alix Trouillet 机构补召回 14 条、Amitoj Singh 机构补召回 180 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十五圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批已抓部分非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 4 篇构成：Alessandro Nadalini 2 篇——TCAS-I 2024 署名 Khalifa University，但合著 Luca Valente/Yvan Tortorella/Luca Benini/Davide Rossi 均为其图内 Bologna 簇，身份确证（机构变动）；ESSCIRC 2026（ESSERC container 按口径归 ESSCIRC）署名 University of Bologna、合著 Angelo Garofalo/Davide Rossi/Francesco Conti 图内簇。Alix Trouillet 2 篇——ISSCC 2022 署名 EPFL、JSSC 2022 署名 EPFL，均合著 Stephanie P. Lacour/Mahsa Shoaran 簇，与其图内 CICC 2021/JSSC 2022 神经记录簇一致。
- 同名/存疑剔除 0 篇（已抓 8 位 venue 候选均有署名或合著圈确证；Anita Flynn 精确匹配召回仅医学同名条目、无 venue 候选，其图内 JSSC 2022/ISSCC 2021 未被召回，见漏检披露）。venue 误归剔除 1 篇：Amitoj Singh 名下 ISPCC 2021 会议条目（container 为 International Conference on Signal Processing and Communication，非 TSP 期刊）。非研究剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–55 各批次）+ `data/graph.json` papers：DOI 集合 8,399、归一标题 8,417（去 ISSCC session 编号前缀）；已抓 8 位 venue 候选逐人合计 19 篇（Alessandro Nadalini 4、Alhad Daftardar 2、Ali Afsahi 2、Ali Kiaei 2、Alix Trouillet 4、Amitoj Singh 2、Ana Claudia Arias 3、Anita Flynn 0），其中已有重复 15 篇、净增 4 篇；另 venue 误归剔除 1 篇不计入候选。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十五圈续抓名单与当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ESSCIRC 1、ISSCC 1、JSSC 1、TCAS-I 1。
- 年份：2026 1、2024 1、2022 2。
- topic：digital/EDA 2、sensor/reference 2。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 17 次请求，16 次 200、1 次 429 硬停（第 17 个请求，Armina Khakpour 主查询，响应体为空，未重试不绕），余 19 槽位未发出。Armina Khakpour 起 10 位待下圈优先续抓，其净增未知，本批 4 篇净增仅覆盖已完整抓取的 8 位。
- 逐 DOI 复核：本批未做抽样复核；4 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Alessandro Nadalini 217、Alhad Daftardar 73、Ali Afsahi 63、Ali Kiaei 104、Alix Trouillet 455、Amitoj Singh 183、Ana Claudia Arias 997、Anita Flynn 13。Ana Claudia Arias 末位顶近 1000，截断风险最高，其净增 0 为下限口径；Alix Trouillet 455 亦有残余截断风险。Anita Flynn 图内 JSSC 2022/ISSCC 2021 均未被本次召回（精确匹配仅医学同名条目），其净增 0 为召回失败口径，合并时可再以 ORCID/OpenAlex author id 复查；其余已抓者图内论文均在候选中出现。
- 净增 0 的已抓 6 位（Alhad Daftardar、Ali Afsahi、Ali Kiaei、Amitoj Singh、Ana Claudia Arias、Anita Flynn）中前 5 位为 venue 候选全部重复、Anita Flynn 为 venue 候选 0 篇，均不代表无论文；未抓 10 位不得引用本批作无产出结论。
