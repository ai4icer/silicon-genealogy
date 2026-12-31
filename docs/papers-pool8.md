# 芯谱论文覆盖第八圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool8.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。

## 选人

避开前七圈（`docs/papers-pool*.md` 标题名单 + 第七圈 18 人）已补学者；按库内薄覆盖（入图论文 2–16 篇、有简介、2023 年后仍活跃，即图内 last_year ≥2024）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Mau-Chung Frank Chang | device/serdes/trx | UCLA | 13 | 26 |
| Sebastian Hoyos | adc/serdes/trx | Texas A&M University | 11 | 4 |
| Kamran Entesari | rf/rfic/pll | Texas A&M University | 8 | 10 |
| Wim Dehaene | adc/rfid/digital | KU Leuven | 12 | 26 |
| Ronald Dreslinski | digital/eda | University of Michigan | 10 | 3 |
| Anne-Johan Annema | analog/rf/trx | University of Twente | 5 | 3 |
| Nagendra Krishnapura | adc/analog/pll | IIT Madras | 3 | 15 |
| Filip Tavernier | adc/power | KU Leuven | 3 | 22 |
| Songcheol Hong | pll/rfic/power | KAIST | 4 | 66 |
| Aline Eid | rfid/power/trx | University of Michigan | 8 | 1 |
| Qun Jane Gu | rf/rfic | UC Davis → Georgia Tech | 6 | 36 |
| Priyanka Raina | digital/eda | Stanford University | 7 | 19 |
| Tsung-Yi Ho | digital/eda | National Tsing Hua University → CUHK | 8 | 92 |
| Yogesh Singh Chauhan | device/eda | IIT Kanpur | 8 | 56 |
| Benton H. Calhoun | analog/power/digital | University of Virginia | 11 | 43 |
| Sai-Weng Sin | adc/analog/power | University of Macau | 11 | 41 |
| Madhavan Swaminathan | device/eda/digital | Georgia Tech → Penn State | 8 | 20 |
| Arun Natarajan | rf/trx/pll | Oregon State University → Yale University | 14 | 17 |

合计净增 **499 篇**（唯一 DOI；18 人之间合著篇在逐人计数中重复计，逐人合计 500，重复 1 篇为 Hoyos/Entesari 合著）。Tsung-Yi Ho（92）、Songcheol Hong（66）、Yogesh Singh Chauhan（56）为大组末位作者高产，经逐篇机构署名+合著圈核对属实（见消歧），非同名合并。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto；主查询 18 个（`query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000），间隔约 7 秒；机构限定补召回 18 个（每人 1 个，`query.affiliation` 限定上表机构，rows=1000）。共 36 请求（另有首轮运行中断后重跑的 11 请求，数据以重跑为准），**429 共 0 次**，未触发硬停。
- venue 口径 `docs/data-model.md` 六档 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE，与第七圈同表）。T5/T6 不入（TBME/TIM/JESTPE 等未明列 Transactions 按 T5 排除）。container 归一：A-SSCC 先于 ISSCC、ASP-DAC 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次 venue 写法）。
- 年份取 published-print（无则 published/published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（允许中间名/缩写变体，如 Mau-Chung/Frank Chang、Qun/Jane Gu、Ronald/Ron Dreslinski）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 Guest Editorial 11 篇）。
- 消歧逐篇核机构署名+合著圈：18 人入选篇署名与上表机构一致或为机构迁移轨迹（Gu: UC Davis→Georgia Tech，另 2 篇署名 Xi'an Jiaotong-Liverpool University 但合著圈 Zhiwei Xu/Xiaopeng Yu 与主圈一致；Ho: NTHU→CUHK，合著圈 Bei Yu/Xing Huang/Ulf Schlichtmann 一致；Natarajan: Oregon State→Yale；Swaminathan: Georgia Tech→Penn State）；其余署名偏离锚机构者逐篇核毕均可解释（Chang 1 篇署名仅 "University of California"、合著圈 Runzhou Chen/Chao-Jen Tien 一致；Krishnapura 1 篇署名 USC、合著者为其学生圈；Chauhan 1 篇署名 "IIT Kalyanpur" 系 Kanpur 地名异写）。无署名篇（Hong 19/66、Calhoun 11/43、Dehaene 8/26 等）逐篇核合著圈与主圈一致。姓名区分度高，未发现同名存疑剔除篇。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 全部既有 `data/papers*.csv`（含 pool1–7 各批次）：DOI 集合 5,196、归一标题 5,240（去 ISSCC session 编号前缀）；venue 候选逐人合计 619 篇，其中已有 108 篇剔除、非研究剔除 11 篇，净增逐人合计 500 篇、唯一 DOI 499 篇。另做模糊标题查重（token Jaccard 预筛，≥0.75 命中 0 篇）。批次内 DOI 无重复；同标题会议版/期刊版 2 对（Layout Decomposition via Boolean Satisfiability: DAC 2023/TCAD 2025；RankTuner: ICCAD 2024/TCAD 2026）DOI/venue/年份均不同，两版均保留。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie；事实以 Crossref 公开元数据人工核对为准（模型辅助 0，token 0）。

## 分布

- venue：TCAD 46、JSSC 41、TMTT 38、MWTL 36、TED 32、IMS 29、DAC 29、TCAS-I 25、TCAS-II 25、RFIC 22、CICC 22、ISCAS 20、TBioCAS 17、ESSCIRC 16、ASP-DAC 16、VLSI 15、ISSCC 9、SSCL 9、JEDS 9、EDL 7、A-SSCC 7、OJ-SSCS 6、TVLSI 5、ICCAD 4、TAP 3、TMC 2、TNANO 2、TITS 1、TPEL 1、TVT 1、TSE 1、IEEE Sensors Journal 1、IEDM 1、TEMC 1。
- 年份：2026 106、2025 79、2024 84、2023 91、2022 70、2021 69。
- topic：transceiver/RF 213、analog/mixed-signal 77、digital/EDA 74、sensor/reference 32、ADC/DAC 31、power 28、device 25、wireline/optical 8、PLL 6、VCO/oscillator 5。

## 复核与漏检披露

- 逐 DOI 复核：抽样 18/499（每人 1 篇，`works/{doi}` 标题核对全一致，18 请求全 200、429 共 0 次）；其余 481 篇未逐 DOI 复核，字段来自 Crossref 检索 API 同一注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Chang 946、Hoyos 996、Entesari 52、Dehaene 166、Dreslinski 71、Annema 183、Krishnapura 30、Tavernier 227、Hong 96、Eid 921、Gu 618、Raina 830、Ho 973、Chauhan 978、Calhoun 998、Sin 89、Swaminathan 975、Natarajan 656。Hoyos/Eid/Calhoun/Ho/Chauhan/Swaminathan/Chang 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Eid 1、Dreslinski 3、Annema 3、Hoyos 4）为主力产出不在 T1–T4 venue、已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文；Eid/Hoyos 另有召回不全风险（见上）。
- 2026 年入选 106 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
