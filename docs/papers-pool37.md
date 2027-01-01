# 芯谱论文覆盖第三十七圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool37.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool37-raw/`（不进公开仓）。

## 选人

先按第三十六圈文档列出的余 11 位顺序全取（Sungwoo Kim 起至 Ahmed Elkholy 止），机构锚/领域从 `data/graph.json` 查。再按第三十四至三十六圈相同的薄覆盖候选口径（有简介、有机构锚、有领域、姓名未在既往 `docs/papers-pool*.md` 全文出现）从当前 graph（HEAD 6d8b73c）复算顺延补 7 位：pool34 选人时点 last_year ≥2024、入图 ≥2 篇池与 last_year =2023、2–28 篇池在余量之外均已穷尽，但其后各圈简介/机构补录使两池重新有新入池者——本圈复算 last_year ≥2024、入图 ≥2 篇池 6 位（按入图篇数/姓名序：Peter Nygren 3 篇、Jiwon Shin 4 篇、Seong Joong Kim 5 篇、Yoonho Song 6 篇、Yangtao Dong 9 篇、Jihee Kim 10 篇），全取；再顺延 last_year =2023、2–28 篇池 7 位，取首位 Andres Asprilla（2 篇）凑满 18 位。余 19 位留待下圈（按池序、池内按入图篇数/姓名序，篇数为当前 graph 口径）：last_year =2023 池余 Erik Säll、Martin Anderson、Mattias Palm、My-Chien Yee、Robert Hägglund、Roland Strandberg（各 2 篇）；last_year =2022、2–28 篇池 Sheng-Yun Hsu（2 篇）、Danielle Griffith（3 篇）；last_year =2021、2–28 篇池 Xinyu Xu、Xiucheng Hao（各 2 篇），Arzu Ergintav、Hwasuk Cho（各 3 篇），Chia-Jen Liang、Kengo Nakata（各 5 篇），Ja-Yol Lee、Nam-Seog Kim（各 6 篇），Byungsub Kim（7 篇），Wei-Zen Chen（8 篇），Hong-June Park（14 篇）。

下表「补前入图篇数」为当前 graph（HEAD 6d8b73c）`paper_count`，与第三十六圈余量标注时点不同（其间 pool36 等批次合并使部分学者篇数上升，如 Chirn Chye Boon 8→28、Swaminathan Sankaran 6→12、Han-Gon Ko 7→10），选人顺序仍以第三十六圈余量顺序 + 上述顺延复算为准。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sungwoo Kim | pll | SK Hynix | 7 | 0 |
| Swaminathan Sankaran | analog/pll/rf/trx | Texas Instruments | 12 | 0 |
| Yongping Fan | analog/pll | Intel | 7 | 4 |
| Han-Gon Ko | pll/serdes/trx | ONE Semiconductor | 10 | 5 |
| Seojin Choi | pll/rf | Qualcomm | 7 | 0 |
| Chirn Chye Boon | pll | Nanyang Technological University | 28 | 6 |
| Chih-Hsien Chang | pll | TSMC | 13 | 2 |
| Mario Mercandelli | analog/pll/rf | Politecnico di Milano | 14 | 0 |
| Thomas Byunghak Cho | analog/pll/rf/serdes/trx | Samsung Electronics | 14 | 2 |
| Yongsun Lee | pll/serdes/trx | Samsung Electronics | 15 | 1 |
| Ahmed Elkholy | pll | University of Illinois | 18 | 1 |
| Peter Nygren | analog/pll | Ericsson | 3 | 0 |
| Jiwon Shin | analog/pll/power | Seoul National University | 4 | 0 |
| Seong Joong Kim | analog/pll | University of Illinois | 5 | 0 |
| Yoonho Song | power/rf/rfic/serdes | Seoul National University | 6 | 1 |
| Yangtao Dong | analog/pll/rf/rfic | Nanyang Technological University | 9 | 2 |
| Jihee Kim | analog/power/serdes | Seoul National University | 10 | 1 |
| Andres Asprilla | pll | STMicroelectronics | 2 | 0 |

合计净增 **23 篇**（唯一 DOI；逐人合计 25 篇，批内合著重复 2 篇次：Chirn Chye Boon/Yangtao Dong 合著 ISCAS 2021 与 TVLSI 2021）。净增 0 的 8 位（Sungwoo Kim、Swaminathan Sankaran、Seojin Choi、Mario Mercandelli、Peter Nygren、Jiwon Shin、Seong Joong Kim、Andres Asprilla）venue 候选依次 3/10/5/10/3/4/1/2 篇，其中已入图 2/9/5/10/3/4/0/2 篇，Sungwoo Kim 另有同名存疑剔除 1 篇、Swaminathan Sankaran 另有非研究剔除 1 篇、Seong Joong Kim 候选 1 篇为同名存疑剔除（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第三十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十六圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 1 篇：Swaminathan Sankaran 的 ISSCC 2021 Session 23 Overview）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 25 篇中机构署名与上表锚一致 11 篇次（Yongping Fan 3 篇 Intel、Han-Gon Ko 2 篇 ONE Semiconductor、Chirn Chye Boon 2 篇 Nanyang Technological University、Chih-Hsien Chang 1 篇 TSMC、Yongsun Lee 1 篇 Samsung Electronics、Yoonho Song 与 Jihee Kim 各 1 篇 Seoul National University）。无署名但合著圈一致 10 篇次（Chirn Chye Boon 4 篇、Thomas Byunghak Cho 与 Yangtao Dong 各 2 篇、Han-Gon Ko 与 Chih-Hsien Chang 各 1 篇）。异机构署名但合著圈一致 2 篇：Han-Gon Ko 的 ISSCC 2026/ISSCC 2023 署名「ONEsemiconductor」为 ONE Semiconductor 拼写变体、Kwanseo Park/Deog-Kyoon Jeong 合著链一致。余 2 篇：Yongping Fan 的 OJ-SSCS 2021 无署名无合著圈命中，但 ORCID 与其 Intel 署名 JSSC 2025 一致为 0000-0001-5914-2765、合著 Ian A. Young 与其 CICC 2025 的 Ian Young 为同一人；Ahmed Elkholy 的 ISSCC 2026 署名 Broadcom 与图内锚 University of Illinois 不符、无合著圈命中，但图内简介已记录其由 University of Illinois 转入 Broadcom、姓名区分度高、全数字分数分频方向与图内数字 PLL 一致，合并时建议把 Broadcom 补入其机构归属。ORCID 一致性：Chirn Chye Boon 净增 6 篇中 5 篇 ORCID 与图内记录一致为 0000-0003-0298-6232（ISCAS 2021 无 ORCID 但 Yuan Liang/Qian Chen/Yangtao Dong 合著链一致）；Han-Gon Ko 净增 5 篇中 3 篇 ORCID 一致为 0000-0001-5184-3321。
- 同名/存疑剔除 4 篇：Yongsun Lee 2 篇（KAIST 铁电存储方向 TED 2021/2022，合著圈 Sanghun Jeon 等与图内 Samsung SerDes 的 Yongsun Lee 零重叠，整簇剔除）；Sungwoo Kim 1 篇（Yonsei University DAC 2025 神经网络加速器，合著圈 Won Woo Ro 等与图内 SK Hynix 的 Sungwoo Kim 零重叠）；Seong Joong Kim 1 篇（National Security Research Institute DAC 2026 可信域快照/系统安全方向，ORCID 0000-0002-0098-9088，合著圈与图内 University of Illinois 的 Seong Joong Kim 零重叠）。
- venue 误归剔除 0 篇；年份存疑剔除 0 篇；非研究剔除 1 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–36 各批次）+ `data/graph.json` papers：DOI 集合 7,648、归一标题 7,711（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 139 篇，其中已有 109 篇剔除（DOI 命中 108、仅标题命中 1：Mario Mercandelli 的 ISSCC 2021 数字 PLL 标题已入图而 DOI 未入）、同名存疑剔除 4 篇、venue 误归剔除 0 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 25 篇、唯一 DOI 23 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISSCC 4、TCAS-I 3、VLSI 3、RFIC 2、TCAS-II 2、TMTT 2、TVLSI 2、A-SSCC 1、CICC 1、ISCAS 1、JSSC 1、OJ-SSCS 1。
- 年份：2026 4、2025 3、2024 2、2023 1、2022 5、2021 8。
- topic：transceiver/RF 7、digital/EDA 3、power 3、sensor/reference 2、wireline/optical 2、analog/mixed-signal 2、VCO/oscillator 1、PLL 1、device 1、ADC/DAC 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；23 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义（Ahmed Elkholy 的 ISSCC 2026 标题面积上标剥离后为「0.008mm 2」）。
- 主查询精确匹配末位位置：Sungwoo Kim 836、Swaminathan Sankaran 542、Yongping Fan 916、Han-Gon Ko 880、Seojin Choi 245、Chirn Chye Boon 39、Chih-Hsien Chang 989、Mario Mercandelli 55、Thomas Byunghak Cho 367、Yongsun Lee 212、Ahmed Elkholy 795、Peter Nygren 699、Jiwon Shin 970、Seong Joong Kim 805、Yoonho Song 302、Yangtao Dong 400、Jihee Kim 1000、Andres Asprilla 15。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jihee Kim 末位 1000、Chih-Hsien Chang 989、Jiwon Shin 970，截断风险最高，其净增为下限口径。Seong Joong Kim 候选仅 1 篇且为同名剔除、未召回其任何已入图论文，同样为截断/排序所致。
- 净增 0 的 8 位为已入图占比较高、同名存疑剔除或非研究剔除，不代表无论文。
