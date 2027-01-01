# 芯谱论文覆盖第三十六圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool36.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool36-raw/`（不进公开仓）。

## 选人

按第三十五圈文档列出的余 29 位顺序取前 18 位（Mohamed Abdel-moneum 起至 Woo-Young Choi 止），机构锚/领域从 `data/graph.json` 查。余 11 位留待下圈（按序，篇数为第三十五圈标注时点口径）：Sungwoo Kim、Swaminathan Sankaran、Yongping Fan（各 6 篇），Han-Gon Ko、Seojin Choi（各 7 篇），Chirn Chye Boon（8 篇），Chih-Hsien Chang（12 篇），Mario Mercandelli、Thomas Byunghak Cho（各 14 篇），Yongsun Lee（15 篇），Ahmed Elkholy（18 篇）。

下表「补前入图篇数」为当前 graph（HEAD e443ca1）`paper_count`，与第三十五圈余量标注时点不同（其间 pool35 等批次合并使部分学者篇数上升，如 Dietmar Kissinger 4→8、Yeonggeun Song 3→5、Tsung-Hsien Tsai 5→6），选人顺序仍以第三十五圈余量顺序为准。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Mohamed Abdel-moneum | analog/digital/pll | Intel | 4 | 1 |
| Patrick Griffin | analog/pll | Analog Devices | 3 | 0 |
| Salvatore Finocchiaro | analog/pll/rf/rfic | Texas Instruments | 3 | 0 |
| Stephen Brookes | analog/pll/rf | Analog Devices | 3 | 0 |
| Vamshi Krishna Chillara | analog/pll/rf/rfic | Vishay | 3 | 0 |
| Yeonggeun Song | analog/digital/pll | Seoul National University | 5 | 0 |
| Yue Chen | analog/pll/power | Delft University of Technology | 3 | 0 |
| Dietmar Kissinger | pll/rf/rfic | Technische Universitaet Berlin（图内锚，见下） | 8 | 14 |
| Dongseok Shin | analog/pll/serdes | Intel | 4 | 2 |
| Eslam Helal | adc/analog/pll/rf | University of California San Diego | 4 | 0 |
| Hyung Seok Kim | analog/pll/rf/trx | Intel | 4 | 1 |
| Sangwook Han | pll/rf/rfic/trx | Samsung Electronics | 4 | 0 |
| Yann Donnelly | analog/pll/rf | Qualcomm | 4 | 0 |
| Aravind Tharayil Narayanan | pll | Ericsson | 5 | 0 |
| Min-Seong Choo | pll/serdes | Hanyang University | 5 | 15 |
| Tsung-Hsien Tsai | pll | TSMC | 6 | 1 |
| Weiyu Leng | analog/pll/power/rf | Broadcom | 5 | 0 |
| Woo-Young Choi | pll/serdes | Yonsei University | 5 | 12 |

合计净增 **45 篇**（唯一 DOI；逐人合计 46 篇，批内合著重复 1 篇次：Dongseok Shin/Hyung Seok Kim 合著 VLSI 2025）。净增 0 的 11 位（Patrick Griffin、Salvatore Finocchiaro、Stephen Brookes、Vamshi Krishna Chillara、Yeonggeun Song、Yue Chen、Eslam Helal、Sangwook Han、Yann Donnelly、Aravind Tharayil Narayanan、Weiyu Leng）venue 候选依次 1/2/2/5/4/10/4/2/3/2/5 篇，其中已入图 1/2/2/1/4/2/4/2/3/2/5 篇，Vamshi Krishna Chillara 另有同名存疑剔除 4 篇、Yue Chen 另有同名存疑剔除 8 篇（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，35 个 200、Salvatore Finocchiaro 机构补召回首试 500（Crossref ContentTooLongException，Texas Instruments 机构查询结果体过大），间隔后以 rows=200 重试 1 次得 200（候选仍为已入图 2 篇、无新增）；合计 37 请求、**无 429**。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第三十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十五圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批另修正上一圈的碰撞：IEEE Transactions on Computational Social Systems 不再误归 TCSI（本批无此类候选命中）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名（Dongseok Shin/Hyung Seok Kim 合著的 VLSI 2025 中两人的 Hyung-Seok Kim/Dong Seok Shin 写法已归一为图内名）；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 46 篇中机构署名与上表锚一致 25 篇次（Mohamed Abdel-moneum 1 篇 Intel、Dongseok Shin 与 Hyung Seok Kim 合著 VLSI 2025 的 Intel 署名计 2 人次、Min-Seong Choo 10 篇 Hanyang University、Tsung-Hsien Tsai 1 篇 TSMC、Woo-Young Choi 11 篇 Yonsei University）。无署名但合著圈一致 9 篇次（Dongseok Shin 的 ISSCC 2021、Min-Seong Choo 2 篇 JSSC 2021、Dietmar Kissinger 5 篇、Woo-Young Choi 的 TCAS-II 2021 且 ORCID 为其 Yonsei 簇 0000-0003-0067-4657）。异机构/无署名无合著但证据链一致 12 篇：Dietmar Kissinger 9 篇（8 篇署名 Ulm University/Institute of Electronic Devices and Circuits、1 篇无署名无合著圈命中，与图内锚 Technische Universitaet Berlin 不符，但 19 篇候选中 15 篇 ORCID 一致为 0000-0002-9698-4432、含已入图论文，余下靠 Mohamed Hussein Eissa/Andrea Malignaggi 合著链与 SiGe 毫米波/太赫兹方向一致，图内机构锚疑为旧署名，合并时建议把 Ulm University 补入其机构归属）；Min-Seong Choo 3 篇 Yonsei University 署名（TCAS-II 2026/TCAS-I 2026/TCAS-I 2026，均 ORCID 0000-0002-8638-6332 与其 Hanyang 署名论文一致，疑双聘/迁校，姓名+ORCID 双锚）。Min-Seong Choo 净增 15 篇中 12 篇 ORCID 一致为 0000-0002-8638-6332，3 篇 A-SSCC 无 ORCID 但 Hanyang 署名 + Kwang-Ho Lee/Haram Ju 合著链一致。Woo-Young Choi 净增 12 篇中 6 篇 ORCID 为 Yonsei 簇 0000-0003-0067-4657，余 6 篇 Yonsei 署名 + Dae-Won Rho/Jae-Koo Park/Myung-Jae Lee 合著链一致。
- 同名/存疑剔除 35 篇：Woo-Young Choi 22 篇（Seoul National University 器件方向 19 篇：18 篇 ORCID 一致为 0000-0002-5515-2912，另 IEDM 2024 1 篇无 ORCID 但同为 SNU 署名与该簇合著圈；Keimyung University/Hanyang University 汽车控制方向 3 篇，ORCID 一致为 0000-0002-6175-5533；两簇均与图内 Yonsei 的 Woo-Young Choi 合著圈零重叠，整簇剔除）；Yue Chen 8 篇（Chinese University of Hong Kong 智能电网方向 TSG 5 篇，ORCID 一致为 0000-0002-7594-7587；Xidian University TITS 2022 交通拥堵 1 篇；Georgia Institute of Technology/Emory University IEEE Sensors Journal 2025 生物医学 1 篇，ORCID 0000-0003-1350-4972；Chongqing University TPEL 2024 高压脉冲 1 篇，ORCID 0009-0002-6898-4942；均与图内 TU Delft 的 Yue Chen 合著圈零重叠）；Vamshi Krishna Chillara 4 篇（Los Alamos National Laboratory 超声/压电方向 TUFFC 4 篇，ORCID 一致为 0000-0003-0960-0187，合著圈 Cristian Pantea 等与图内 Vishay Cork 的 Chillara 零重叠且 2021–2022 与图内 ISSCC 2022 时间重叠，姓名虽区分度高但无任何机构/合著/方向证据链连接两簇，按存疑整簇剔除，如后续证实为同一人可再补）；Dongseok Shin 1 篇（IEEE Sensors Journal 2021 等离子体监测，合著圈 In Joong Kim/Ilgu Yun 与图内 Intel 的 Dongseok Shin 零重叠）。
- venue 误归剔除 0 篇；年份存疑剔除 0 篇；非研究剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–35 各批次）+ `data/graph.json` papers：DOI 集合 7,603、归一标题 7,666（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 124 篇，其中已有 43 篇剔除（DOI 命中 43、仅标题命中 0）、同名存疑剔除 35 篇、venue 误归剔除 0 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增逐人合计 46 篇、唯一 DOI 45 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。Mohamed Abdel-moneum 的 DAC 2022 标题 Crossref 注册原文即为「O'clock」（OpenAlex 同名记录亦然，Intel 署名），未擅改。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 6、MWTL 6、TCAS-II 5、A-SSCC 4、TCAS-I 4、VLSI 4、IMS 3、TMTT 3、ESSCIRC 2、ISSCC 2、TVLSI 2、ASP-DAC 1、DAC 1、IEDM 1、SSCL 1。
- 年份：2026 13、2025 10、2024 4、2023 2、2022 4、2021 12。
- topic：wireline/optical 15、transceiver/RF 10、analog/mixed-signal 8、digital/EDA 5、power 2、PLL 2、sensor/reference 2、ADC/DAC 1。

## 复核与漏检披露

- **无 429**；37 请求中 36 个 200（Salvatore Finocchiaro 机构补召回首试 500 后 rows=200 重试成功，见上），18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；45 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Mohamed Abdel-moneum 494、Patrick Griffin 919、Salvatore Finocchiaro 232、Stephen Brookes 702、Vamshi Krishna Chillara 383、Yeonggeun Song 34、Yue Chen 995、Dietmar Kissinger 231、Dongseok Shin 310、Eslam Helal 588、Hyung Seok Kim 878、Sangwook Han 804、Yann Donnelly 3、Aravind Tharayil Narayanan 411、Min-Seong Choo 737、Tsung-Hsien Tsai 974、Weiyu Leng 576、Woo-Young Choi 990。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yue Chen 末位 995、Woo-Young Choi 990、Tsung-Hsien Tsai 974，截断风险最高，其净增为下限口径。Patrick Griffin 候选仅 1 篇、Sangwook Han 候选仅 2 篇，均未召回其全部已入图论文，同样为截断/排序所致。
- 净增 0 的 11 位为已入图占比较高或同名存疑剔除，不代表无论文。
