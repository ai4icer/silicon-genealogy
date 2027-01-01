# 芯谱论文覆盖第三十八圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool38.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool38-raw/`（不进公开仓）。

## 选人

按第三十七圈文档列出的余 19 位顺序取前 18 位（Erik Säll 起至 Wei-Zen Chen 止，Hong-June Park 留下圈），机构锚/领域从 `data/graph.json` 查；18 位在图内均有机构锚，无需顺延补位。下表「补前入图篇数」为当前 graph（HEAD cec600b）`paper_count`，与第三十七圈余量标注一致。

余量供下圈：先承 Hong-June Park（14 篇）；再按第三十四至三十七圈相同的薄覆盖候选口径（有简介、有机构锚、有领域、姓名未在既往 `docs/papers-pool*.md` 全文出现）从当前 graph 复算各池——last_year ≥2024、入图 ≥2 篇池 1 位（Priya Wali，3 篇），last_year =2023、2–28 篇池 0 位，last_year =2022、2–28 篇池 1 位（Savyasaachi Keshava Murthy，2 篇），last_year =2021、2–28 篇池 0 位；其后按年份顺延放宽，last_year =2020、2–28 篇池 5 位（Raleigh Smith、Shahaboddin Moazzeni、Xin-Jie Wang 各 2 篇，Changhua Cao 3 篇，Brian P. Otis 7 篇），last_year =2019、2–28 篇池 10 位（Dhon-Gue Lee、Jeong-Woo Lee 各 2 篇，Yongping Han 3 篇，Kunal Godbole、Shi-Yu Huang、Yongrong Zuo 各 4 篇，Frank Herzel、Sangyeop Lee、Shinwoong Kim 各 5 篇，Tsung-Hsien Lin 13 篇）。以上 Hong-June Park + 复算 2 位 + 2020 池 5 位 + 2019 池 10 位正好凑满下圈 18 位（按此序、池内按入图篇数/姓名序，篇数为当前 graph 口径）；再余 last_year =2018、2–28 篇池 8 位留待其后（Jin-Hyeok Choi、Kwang-Hee Choi、Sang-Sun Yoo、SeongJin Oh 各 2 篇，YoungGun Pu 3 篇，Kathleen Philips 4 篇，Amr Elshazly 17 篇，Akira Matsuzawa 19 篇）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Erik Säll | analog/pll | Ericsson | 2 | 0 |
| Martin Anderson | analog/pll | Ericsson | 2 | 0 |
| Mattias Palm | analog/pll | Ericsson | 2 | 0 |
| My-Chien Yee | analog/pll | Ericsson | 2 | 0 |
| Robert Hägglund | analog/pll | Ericsson | 2 | 0 |
| Roland Strandberg | analog/pll | Ericsson | 2 | 0 |
| Sheng-Yun Hsu | pll | TSMC | 2 | 0 |
| Danielle Griffith | analog/device/pll/rf/trx | Texas Instruments | 3 | 0 |
| Xinyu Xu | pll | Tsinghua University | 2 | 0 |
| Xiucheng Hao | pll/power | Peking University | 2 | 0 |
| Arzu Ergintav | analog/pll/rf | IHP | 3 | 0 |
| Hwasuk Cho | analog/digital/pll | Pohang University of Science and Technology | 3 | 0 |
| Chia-Jen Liang | analog/pll/rf | University of California, Los Angeles | 5 | 1 |
| Kengo Nakata | pll | Tokyo Institute of Technology | 5 | 0 |
| Ja-Yol Lee | pll/rf | Electronics and Telecommunications Research Institute | 6 | 1 |
| Nam-Seog Kim | pll/rf | Samsung Electronics | 6 | 2 |
| Byungsub Kim | analog/eda/pll/serdes/trx | Pohang University of Science and Technology | 7 | 12 |
| Wei-Zen Chen | analog/pll/rf | National Chiao-Tung University | 8 | 13 |

合计净增 **29 篇**（唯一 DOI；逐人合计亦 29 篇，批内无合著重复）。净增 0 的 13 位（Erik Säll、Martin Anderson、Mattias Palm、My-Chien Yee、Robert Hägglund、Roland Strandberg、Sheng-Yun Hsu、Danielle Griffith、Xinyu Xu、Xiucheng Hao、Arzu Ergintav、Hwasuk Cho、Kengo Nakata）venue 候选依次 2/2/2/2/2/2/2/3/3/1/1/1/1 篇，其中已入图 2/2/2/2/2/2/2/1/1/1/1/1/0 篇，Danielle Griffith 另有非研究剔除 2 篇、Xinyu Xu 另有同名存疑剔除 2 篇、Kengo Nakata 候选 1 篇为同名存疑剔除（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第三十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十七圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 10 篇：Danielle Griffith 的 ISSCC 2023 Tutorial 与 A-SSCC 2022 单作者主题演讲式条目「Innovation at the edge: IoT 2.0」；Byungsub Kim 的 ISSCC 2022 Tutorial、OJ-SSCS 2024「Review on Resistive Termination Techniques…」与 JSSC 2025 Guest Editorial；Wei-Zen Chen 的 ISSCC 2026 Tutorial、ISSCC 2021 Session 11 Overview、ISSCC 2021 F6 forum、JSSC 2021「Introduction to the Special Section on the 2020 A-SSCC」与 JSSC 2025 Guest Editorial）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 29 篇中机构署名与上表锚一致 23 篇次（Byungsub Kim 12 篇 Pohang University of Science and Technology、Wei-Zen Chen 10 篇 National Yang Ming Chiao Tung University（图内锚 National Chiao-Tung University 的现名）、Ja-Yol Lee 1 篇 ETRI）。无署名但合著圈一致 1 篇次（Chia-Jen Liang 的 MWTL 2021，合著 Ching-Wen Chiang、Jia Zhou、Rulin Huang、Kuei-Ann Wen、Mau-Chung Frank Chang、Yen-Cheng Kuan 均在图内合著圈）。异机构署名但图内简介可核 2 篇：Nam-Seog Kim 的 TVLSI 2026 与 TED 2026 均署名 Chungbuk National University、两篇 ORCID 一致为 0000-0002-1039-5945，图内简介已记录其为忠北大学研究者、曾与 Samsung Electronics 相关联，合并时建议把 Chungbuk National University 补入其机构归属。余 3 篇为 Wei-Zen Chen 无署名无合著圈命中：TCAS-II 2021 的 ORCID 与其机构署名论文一致为 0000-0003-2840-0754；A-SSCC 2021 接收机与 SSCL 2022 机构署名版同题同作者（Yu-Ping Huang、Yi-Wei Chang）；A-SSCC 2021 SAR ADC 仅合著 Yu-Sian Liao、姓名区分度高且为混合信号方向。ORCID 一致性：Byungsub Kim 净增 12 篇中 9 篇 ORCID 一致为 0000-0003-1528-6235（ISSCC 2022 两篇与 ESSCIRC 2022 无 ORCID 但机构署名一致）；Wei-Zen Chen 净增 13 篇中 6 篇 ORCID 一致为 0000-0003-2840-0754，JSSC 2023 接收机一篇 Crossref 标注 ORCID 为 0000-0001-5126-9163 与其余不一致，疑注册元数据误标，其机构署名与合著圈（Yao-Chia Liu）均一致故保留。
- 同名/存疑剔除 3 篇：Xinyu Xu 2 篇（Shanghai University 光纤传感器方向 IEEE Sensors Journal 2025、Beijing University of Technology 入侵检测方向 TII 2024，合著圈与图内 Tsinghua University 的 Xinyu Xu 零重叠，整簇剔除）；Kengo Nakata 1 篇（ISCAS 2021 CNN 量化方向，无署名，合著 Daisuke Miyashita、Jun Deguchi、Ryuichi Fujimoto 与图内 Tokyo Institute of Technology 的 Kengo Nakata 合著圈零重叠；同名精确匹配的另一簇署名 Kanazawa Institute of Technology）。
- venue 误归剔除 0 篇；年份存疑剔除 0 篇；非研究剔除 10 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–37 各批次）+ `data/graph.json` papers：DOI 集合 7,671、归一标题 7,734（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 67 篇，其中已有 25 篇剔除（DOI 命中 25、仅标题命中 0）、同名存疑剔除 3 篇、venue 误归剔除 0 篇、非研究剔除 10 篇、年份存疑剔除 0 篇，净增逐人合计 29 篇、唯一 DOI 29 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TCAS-I 6、JSSC 4、TVLSI 4、A-SSCC 3、ISSCC 2、MWTL 2、TCAS-II 2、DATE 1、ESSCIRC 1、ISCAS 1、SSCL 1、TED 1、VLSI 1。
- 年份：2026 6、2025 5、2024 3、2023 4、2022 7、2021 4。
- topic：transceiver/RF 10、analog/mixed-signal 8、wireline/optical 4、ADC/DAC 2、power 2、digital/EDA 2、device 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；29 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义（Byungsub Kim 的 ISSCC 2022 标题面积上标剥离后为「1149µm2」）。
- 主查询精确匹配末位位置：Erik Säll 22、Martin Anderson 227、Mattias Palm 未命中、My-Chien Yee 未命中、Robert Hägglund 507、Roland Strandberg 未命中、Sheng-Yun Hsu 904、Danielle Griffith 12、Xinyu Xu 991、Xiucheng Hao 133、Arzu Ergintav 9、Hwasuk Cho 2、Chia-Jen Liang 684、Kengo Nakata 22、Ja-Yol Lee 1、Nam-Seog Kim 34、Byungsub Kim 34、Wei-Zen Chen 449。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Xinyu Xu 末位 991、Sheng-Yun Hsu 904 截断风险最高，Mattias Palm、My-Chien Yee、Roland Strandberg 主查询前 1000 无精确匹配、其已入图论文靠机构补召回命中。Ja-Yol Lee 候选仅 1 篇且未召回其任何已入图论文、Kengo Nakata 候选仅 1 篇同名剔除且未召回其任何已入图论文，同样为截断/排序所致，其净增为下限口径。
- 净增 0 的 13 位为已入图占比较高、同名存疑剔除或非研究剔除，不代表无论文。
