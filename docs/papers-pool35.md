# 芯谱论文覆盖第三十五圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool35.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool35-raw/`（不进公开仓）。

## 选人

按第三十四圈文档列出的余 47 位顺序取前 18 位（Sachin Kalia 起至 Mina Kim 止），机构锚/领域从 `data/graph.json` 查。余 29 位留待下圈（按序，篇数为第三十四圈标注时点口径）：Mohamed Abdel-moneum、Patrick Griffin、Salvatore Finocchiaro、Stephen Brookes、Vamshi Krishna Chillara、Yeonggeun Song、Yue Chen（各 3 篇），Dietmar Kissinger、Dongseok Shin、Eslam Helal、Hyung Seok Kim、Sangwook Han、Yann Donnelly（各 4 篇），Aravind Tharayil Narayanan、Min-Seong Choo、Tsung-Hsien Tsai、Weiyu Leng、Woo-Young Choi（各 5 篇），Sungwoo Kim、Swaminathan Sankaran、Yongping Fan（各 6 篇），Han-Gon Ko、Seojin Choi（各 7 篇），Chirn Chye Boon（8 篇），Chih-Hsien Chang（12 篇），Mario Mercandelli、Thomas Byunghak Cho（各 14 篇），Yongsun Lee（15 篇），Ahmed Elkholy（18 篇）。

下表「补前入图篇数」为当前 graph（HEAD 4b13fb1）`paper_count`，与第三十四圈余量标注时点不同（其间 pool34 等批次合并使部分学者篇数上升，如 Zhe Liu 2→9、Tolga Dinc 2→5），选人顺序仍以第三十四圈余量顺序为准。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sachin Kalia | analog/pll/rf | Texas Instruments | 3 | 3 |
| Sarah Shahraini | pll | Intel | 3 | 0 |
| Siraj Akhtar | analog/pll/rf/rfic | Texas Instruments | 4 | 1 |
| Staffan Ek | analog/pll/rf/rfic | Ericsson | 2 | 2 |
| Stephen Au | analog/pll/rf/rfic | Broadcom | 2 | 0 |
| Timo Huusari | pll | Intel | 3 | 0 |
| Tobias Fritz | analog/pll/rf | Texas Instruments | 2 | 0 |
| Tolga Dinc | pll/rf/rfic | Texas Instruments | 5 | 2 |
| Woosong Jung | analog/pll/serdes | Seoul National University | 4 | 8 |
| Yuan Liang | pll | Nanyang Technological University | 3 | 6 |
| Zhe Liu | analog/pll/rf/rfic | Nanyang Technological University | 9 | 5 |
| Bichoy Bahr | analog/device/pll/rf | Texas Instruments | 3 | 6 |
| Brian Shelly | analog/pll/rf | Analog Devices | 3 | 0 |
| Chengkai Guo | analog/pll/rf/rfic | Samsung Semiconductor | 3 | 0 |
| Chulho Kim | digital/pll/rf/rfic | Samsung Semiconductor | 3 | 0 |
| Herman Jalli Ng | adc/analog/pll/rf/rfic | IHP | 3 | 9 |
| Hyman Shanan | analog/pll/rf | Analog Devices | 3 | 0 |
| Mina Kim | pll/rf/rfic | Ulsan National Institute of Science and Technology | 3 | 0 |

合计净增 **37 篇**（唯一 DOI；逐人合计 42 篇，批内合著重复 5 篇次、涉 3 篇：Sachin Kalia/Siraj Akhtar/Tolga Dinc 合著 RFIC 2021、Sachin Kalia/Tolga Dinc/Bichoy Bahr 合著 A-SSCC 2021、Sachin Kalia/Bichoy Bahr 合著 RFIC 2023）。净增 0 的 9 位（Sarah Shahraini、Stephen Au、Timo Huusari、Tobias Fritz、Brian Shelly、Chengkai Guo、Chulho Kim、Hyman Shanan、Mina Kim）venue 候选依次 3/2/3/1/2/3/1/3/7 篇，其中已入图 3/2/3/1/2/3/1/2/0 篇，Hyman Shanan 另有非研究剔除 1 篇、Mina Kim 另有同名存疑剔除 7 篇（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex。
- venue 口径同第三十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十四圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 1 篇：Hyman Shanan 的 SSCL 2021 Correction 条目）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 42 篇中机构署名与上表锚一致 17 篇（Staffan Ek 2 篇 Ericsson、Woosong Jung 4 篇 Seoul National University 且 2 篇 JSSC ORCID 一致为 0000-0002-7470-1630、Yuan Liang 2 篇 Nanyang Technological University 且 MWTL 2022 ORCID 与图内记录 0000-0003-0640-8544 一致、Zhe Liu 4 篇 Nanyang Technological University 且 3 篇 ORCID 一致为 0000-0002-2008-8623、Bichoy Bahr 4 篇 Texas Instruments、Sachin Kalia 1 篇 Texas Instruments）。无署名但合著圈一致 11 篇（Woosong Jung 3 篇、Sachin Kalia 2 篇、Tolga Dinc 2 篇、Herman Jalli Ng 2 篇、Siraj Akhtar 与 Bichoy Bahr 各 1 篇）。异机构但合著圈一致 8 篇：Woosong Jung 的 ISCAS 2023（署名 Seoul National Univeristy 拼写变体、合著圈一致）；Yuan Liang 的 Guangzhou University 3 篇（RFIC 2023/TMTT 2024/TMTT 2026，均与 Chirn Chye Boon 合著，TMTT 2024 ORCID 与图内一致，TMTT 2026 ORCID 不同但 Boon/Qian Chen 合著链一致）与 Kun Gao Xinxin Technologies 的 JSSC 2023（ORCID 与图内一致、Boon 合著）；Zhe Liu 的 Tianjin University ESSCIRC 2026（Boon/Jiaming Piao 合著）；Herman Jalli Ng 的 Karlsruhe University of Applied Sciences TMTT 2023 与 Leibniz-Institut für innovative Mikroelektronik (IHP) TMTT 2023（ORCID 均一致）。余 6 篇：Herman Jalli Ng 5 篇（Brandenburg University of Technology TMTT 2023、IHP Microelectronics TMTT 2024、Hochschule Karlsruhe RFIC 2022 及无署名 MWTL 2021/TMTT 2021，其中 3 篇 ORCID 与其已入图 TMTT 2022 一致为 0000-0001-9685-3048，RFIC 2022 与 TMTT 2024 共用 Wenger/Issakov 合著链，TMTT 2021 THz 论文合著含 IHP 的 Mehmet Kaynak，姓名本身区分度高）；Bichoy Bahr 的 Nature Electronics 2022 1 篇（无署名，合著 Dana Weinstein 与其 TUFFC 2022 一致、声学谐振器方向一致）。
- 同名/存疑剔除 14 篇：Mina Kim 7 篇（TPEL 4 篇、TIE 3 篇，电力电子方向，6 篇 ORCID 一致为 0000-0002-6575-6584，署名 Hanbat National University/Korea Electronics Technology Institute/Ulsan National Institute of Science and Technology，合著圈 Hwa-Pyeong Park/Jee-Hoon Jung 与图内 Mina Kim 的 Cheng Wang/Ruonan Han/Jaehyouk Choi 等 RF/分子钟合著圈零重叠，含 UNIST 署名的 TIE 2022 亦属同一 ORCID 簇，整簇剔除）；Zhe Liu 6 篇（Harbin Institute of Technology IEEE Sensors Journal 2024 感应同步器、IEEE Sensors Journal 2021 电阻抗成像、Shanghai Jiao Tong University TII 2024 视觉运动导航、Nanjing University of Aeronautics and Astronautics TAES 2022 SAR 对抗样本、University of Electronic Science and Technology of China TGRS 2022/2024 SAR 恢复 2 篇且两篇 ORCID 一致为 0000-0002-0312-1938、与 NTU 的 Zhe Liu ORCID 不同）；Yuan Liang 1 篇（Chinese Academy of Sciences TED 2024 X 波段多注速调管）。
- venue 误归剔除 1 篇：Yuan Liang 名下 Suqian University 的 IEEE Transactions on Computational Social Systems 2025 知识图谱论文（container 缩写与 TCSI 碰撞，非 Circuits and Systems I）；年份存疑剔除 0 篇；非研究剔除 1 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–34 各批次）+ `data/graph.json` papers：DOI 集合 7,566、归一标题 7,629（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 102 篇，其中已有 44 篇剔除（DOI 命中 44、仅标题命中 0）、同名存疑剔除 14 篇、venue 误归剔除 1 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 42 篇、唯一 DOI 37 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TMTT 9、RFIC 5、A-SSCC 4、ESSCIRC 4、JSSC 4、ISSCC 2、MWTL 2、TCAS-II 2、CICC 1、ISCAS 1、Nature Electronics 1、TCAS-I 1、TUFFC 1。
- 年份：2026 5、2024 4、2023 11、2022 8、2021 9（2025 年 0 篇）。
- topic：transceiver/RF 12、PLL 8、wireline/optical 5、power 3、VCO/oscillator 2、analog/mixed-signal 2、ADC/DAC 2、device 2、sensor/reference 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；37 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义（Yuan Liang 的 ISSCC 2023 标题中「8b>36.4d8」为 Crossref 注册原文如此，未擅改）。
- 主查询精确匹配末位位置：Sachin Kalia 393、Sarah Shahraini 16、Siraj Akhtar 489、Staffan Ek 3、Stephen Au 367、Timo Huusari 19、Tobias Fritz 162、Tolga Dinc 365、Woosong Jung 40、Yuan Liang 993、Zhe Liu 999、Bichoy Bahr 542、Brian Shelly 主查询 1000 条内无精确匹配（2 篇候选均来自机构补召回）、Chengkai Guo 872、Chulho Kim 894、Herman Jalli Ng 253、Hyman Shanan 21、Mina Kim 898。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Zhe Liu 末位 999、Yuan Liang 993，截断风险最高，其净增为下限口径。Tobias Fritz 候选仅 1 篇、Chulho Kim 候选仅 1 篇，均未召回其全部已入图论文，同样为截断/排序所致。
- 净增 0 的 9 位为已入图占比较高、同名存疑剔除或非研究剔除，不代表无论文。
