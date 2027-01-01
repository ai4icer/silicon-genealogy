# 芯谱论文覆盖第五十八圈（续抓 9 位 + 补位 9 位，18 位完整，净增 32）

日期：2027-01-02。本批只写 `data/papers_pool58.csv`（净增 32 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand55-papers/`（不进公开仓）。本批先续抓第五十七圈因 429 未抓的 9 位（Can Cui 起至 Chun Lee），再按同口径队列续排补足 18 位；18 位两槽全部抓取完整，未触发 429。同轮 DOI 逐篇补核在抓取后顺序执行，核 17 篇后触发 429 硬停（见 `docs/papers-recheck-2027-01-02-round55.md`）。

## 选人（续抓 9 位 + 当前基线复算补位 9 位）

基线 HEAD 848d981（Expand54）的 `data/graph.json`（学者 21,913、论文 8,466）。前 9 位为第五十七圈已选未抓名单，机构锚同第五十七圈文档。补位按第五十七圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至五十七圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池约 2,105 位），按（last_year 升序、paper_count 升序、姓名升序）排序；复算队列前端无新增简介插入者排在第五十七圈余量队列（Corey Hu 起，均为 2 篇/2022）之前，队列前 9 位与第五十七圈余量前列完全一致。贪心同簇去重：补位 9 位与续抓 9 位及彼此均不共享任一图内论文，无 deferred、无需顺延。补位 9 位为 Corey Hu、Da Wei、Daniel Lopez、Davide Brunelli、Deboleena Roy、Diego Pena-Colaiocco、Donald Bethune、Dongfang Guan、Duixian Liu。机构锚（仅作消歧/补召回用，不宣称为其现职）：Corey Hu→NVIDIA（经 Brucek Khailany 簇，其图内两篇均署名 NVIDIA）；Da Wei→University of Illinois Urbana-Champaign（bio 明示 UIUC 博士）；Daniel Lopez→University of California, Berkeley（经 Rikky Muller/Laura Waller 簇，其图内篇实际署名 Pennsylvania State University）；Davide Brunelli→University of Trento（其候选篇多署名该校）；Deboleena Roy→Purdue University（经 Kaushik Roy 簇）；Diego Pena-Colaiocco→University of Washington（经 Jacques C. Rudell 簇）；Donald Bethune→IBM（图内 Cryo-CMOS 簇）；Dongfang Guan→Nanjing University of Science and Technology（经 Wen Wu 簇，其候选篇实际署名 National University of Defense Technology）；Duixian Liu→IBM（经 Alberto Valdes-Garcia 簇）。续抓 9 位机构锚同第五十七圈：Can Cui→University of Texas at Austin、Carl W. Fuller→University of California, San Diego、Ce Shen→Tsinghua University（其候选篇实际署名 University of Electronic Science and Technology of China）、Chandrakanth Reddy Chappidi→Princeton University、Changting Pi→University of Electronic Science and Technology of China、Chi-Yang Tseng→University of California, San Diego、Christoph Preissl→Johannes Kepler University Linz、Christopher Sutardja→Stanford University、Chun Lee→Intel。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Edith Beigne、Enrico Tabanelli、Eric Huang、Fei You、Feifei Chen、Fred van Rijs、Frederic T. Chong、Gaurav Sharma、Georg Ellguth、George Bocchetti、George F. Kokai、Geraldo Pradipta、Giannino Dziallas、Giovanni Boi、Guoqi Li 等（均为 2 篇/2022）。本批 deferred 0 位。余量前列中 Enrico Tabanelli 与本批已选 Davide Brunelli、Fei You 与 Ce Shen、Geraldo Pradipta 与 Corey Hu 共享图内论文，后续圈次如再选须先逐 DOI 查重。第五十一至五十七圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Can Cui | analog/digital/eda | University of Texas at Austin | 2 | 0 | 完整 |
| Carl W. Fuller | analog | University of California, San Diego | 2 | 0 | 完整 |
| Ce Shen | rf/rfic | Tsinghua University | 2 | 5 | 完整 |
| Chandrakanth Reddy Chappidi | pll/rf/rfic | Princeton University | 2 | 0 | 完整 |
| Changting Pi | analog/pll | University of Electronic Science and Technology of China | 2 | 0 | 完整 |
| Chi-Yang Tseng | analog/rf/rfic | University of California, San Diego | 2 | 0 | 完整 |
| Christoph Preissl | analog/pll | Johannes Kepler University Linz | 2 | 0 | 完整 |
| Christopher Sutardja | rf/rfic | Stanford University | 2 | 0 | 完整 |
| Chun Lee | adc/pll | Intel | 2 | 0 | 完整 |
| Corey Hu | analog | NVIDIA | 2 | 0 | 完整 |
| Da Wei | analog | University of Illinois Urbana-Champaign | 2 | 0 | 完整 |
| Daniel Lopez | analog/serdes | University of California, Berkeley | 2 | 0 | 完整 |
| Davide Brunelli | analog/digital/eda | University of Trento | 2 | 7 | 完整 |
| Deboleena Roy | digital/eda | Purdue University | 2 | 0 | 完整 |
| Diego Pena-Colaiocco | rf/rfic | University of Washington | 2 | 3 | 完整 |
| Donald Bethune | device/digital/eda | IBM | 2 | 0 | 完整 |
| Dongfang Guan | rf/rfic | Nanjing University of Science and Technology | 2 | 17 | 完整 |
| Duixian Liu | rf/rfic | IBM | 2 | 0 | 完整 |

合计净增 **32 篇**（唯一 DOI 32，逐人合计亦 32，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 32 个槽位返回满页 1000 条，其余为 Chun Lee 机构补召回 227 条、Corey Hu 机构补召回 99 条、Donald Bethune 机构补召回 7 条、Duixian Liu 机构补召回 255 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十七圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为其他会议/期刊/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 32 篇构成：Ce Shen 5 篇——MWTL 2021/2022/2025、IMS 2022、TMTT 2022，均署名 University of Electronic Science and Technology of China（或其 Huzhou 研究院）、合著 Songbai He/Fei You 图内簇且 ORCID 一致（机构锚 Tsinghua University 与实际署名不符，锚仅作补召回、身份以署名与合著圈确证）。Davide Brunelli 7 篇——TIE 2021、DATE 2022、IEEE Sensors Journal 2022 两篇/2023/2026、TCAD 2023，多署名 University of Trento（2026 篇署名 University of Bologna）、ORCID 一致。Diego Pena-Colaiocco 3 篇——ISSCC 2022、JSSC 2023 均署名 University of Washington、合著 Chi-Hsiang Huang/Visvesh Sathe 簇，ESSCIRC 2025（ESSERC container 按口径归 ESSCIRC）署名 Georgia Institute of Technology、同合著簇。Dongfang Guan 17 篇——TCAS-I 2021、TCOM 2022、TAP 2024/2025、TMTT 2024 两篇/2025 三篇/2026 四篇、TAES 2025 两篇/2026、TGRS 2026，除 TCAS-I 2021 无署名（合著 Zhang-Biao Yang 为其后续 NUDT 簇成员）外均署名 National University of Defense Technology 且 ORCID 一致（机构锚 Nanjing University of Science and Technology 与实际署名不符，身份以署名、合著圈与 ORCID 确证）。
- 同名/存疑剔除 8 篇：Can Cui 名下 7 篇（TIE/TII 2021 与 TIE 2023 HVAC 通风控制、TAP 2022/2026 天线优化、TMC 2025、TVT 2026，署名与合著圈均与其 UT Austin 器件簇无交集、ORCID 不一致）；Daniel Lopez 名下 TGRS 2026 一篇（署名 Aerospace Corporation、ORCID 与其 MEMS 光学簇不一致）。venue 误归剔除 30 篇：Can Cui 名下 18 篇（NMDC 会议误归 TNANO、ICPECA/ACM 电力电子会议误归 TPEL、APCAP 会议误归 TAP、ICIEA 会议 4 篇与 ONCON 会议误归 TIE、ITSC 会议与 Intelligent Transportation Systems Magazine 2 篇误归 TITS、CNSSE 会议误归 TSE、MobiHoc 误归 TMC、ITOEC 会议 2 篇与 MIC 会议误归 TMECH、IOP Nanotechnology 期刊误归 TNANO）；Ce Shen 名下 2 篇（Springer 书章误归 TVT、ITSC 会议误归 TITS）；Davide Brunelli 名下 3 篇（SPEEDAM 会议、Journal of Low Power Electronics and Applications、ISLPED 会议均误归 TPEL）；Dongfang Guan 名下 3 篇（APCAP 会议误归 TAP、SPIE 会议误归 TPEL、IEEE Wireless Communications Letters 误归 TWC）；Duixian Liu 名下 4 篇（AP-S/URSI 天线会议误归 TAP）。非研究剔除 1 篇：Can Cui 名下 TKDE 2022 survey（亦为同名）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–57 各批次）+ `data/graph.json` papers：DOI 集合 8,414、归一标题 8,432（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 108 篇（Can Cui 28、Carl W. Fuller 2、Ce Shen 9、Chandrakanth Reddy Chappidi 2、Changting Pi 2、Chi-Yang Tseng 1、Christoph Preissl 2、Christopher Sutardja 2、Chun Lee 4、Corey Hu 2、Da Wei 1、Daniel Lopez 2、Davide Brunelli 12、Deboleena Roy 2、Diego Pena-Colaiocco 6、Donald Bethune 3、Dongfang Guan 22、Duixian Liu 6），其中已有重复 37 篇、同名/存疑剔除 8 篇、venue 误归剔除 30 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增 32 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十七圈续抓名单与当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TMTT 10、IEEE Sensors Journal 4、MWTL 3、TAES 3、TAP 2、DATE 1、ESSCIRC 1、IMS 1、ISSCC 1、JSSC 1、TCAD 1、TCAS-I 1、TCOM 1、TGRS 1、TIE 1。
- 年份：2021 3、2022 8、2023 3、2024 3、2025 8、2026 7。
- topic：analog/mixed-signal 17、transceiver/RF 10、digital/EDA 2、sensor/reference 2、power 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完整抓取。
- 逐 DOI 复核：本批未做抽样复核；32 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Can Cui 941、Carl W. Fuller 0、Ce Shen 969、Chandrakanth Reddy Chappidi 2、Changting Pi 6、Chi-Yang Tseng 967、Christoph Preissl 3、Christopher Sutardja 2、Chun Lee 993、Corey Hu 571、Da Wei 976、Daniel Lopez 529、Davide Brunelli 378、Deboleena Roy 70、Diego Pena-Colaiocco 19、Donald Bethune 0、Dongfang Guan 598、Duixian Liu 16。Chun Lee 993、Da Wei 976、Ce Shen 969、Chi-Yang Tseng 967、Can Cui 941 末位顶近 1000，截断风险最高，其净增为下限口径。Carl W. Fuller 与 Donald Bethune 主查询精确匹配 0 篇、靠机构补召回召回图内论文（末位 89/3），其净增 0 为召回受限口径；Chi-Yang Tseng 候选仅 1 篇、图内另一篇未被召回；Da Wei 图内 ISSCC 2015 在年份过滤外、仅 JSSC 2022 在候选中。其余已抓者图内论文均在候选中出现。
- 净增 0 的 14 位（Can Cui、Carl W. Fuller、Chandrakanth Reddy Chappidi、Changting Pi、Chi-Yang Tseng、Christoph Preissl、Christopher Sutardja、Chun Lee、Corey Hu、Da Wei、Daniel Lopez、Deboleena Roy、Donald Bethune、Duixian Liu）均为 venue 候选全部重复、同名或 venue 误归剔除，不代表无论文。
