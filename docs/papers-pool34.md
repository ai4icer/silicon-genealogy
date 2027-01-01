# 芯谱论文覆盖第三十四圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool34.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool34-raw/`（不进公开仓）。

## 选人

避开前三十三圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者；第三十三圈余量 5 位（Kyungmin Lee 7 篇、Luca Avallone 9 篇、Romesh Kumar Nandwana 11 篇、Woo-Seok Choi 11 篇、Alessio Santiccioli 13 篇，其名仅在第三十三圈选人说明中作为余量出现）优先纳入。沿用第三十三圈口径（入图论文 2 篇起、有简介、有机构锚、有领域）并按其放宽逻辑继续顺延：last_year ≥2024 池（篇数无上限）新增 0 位、last_year =2023 薄覆盖 2–28 篇池在余量 5 位之外新增 0 位，两维均已穷尽，故本圈再放宽一维：last_year 由 =2023 顺延至 =2022、入图篇数保持薄覆盖 2–28 篇（其余口径不变），该池 60 位，按入图篇数/姓名序取前 13 位与余量 5 位合为 18 位。余 47 位留待下圈（按序）：Sachin Kalia、Sarah Shahraini、Siraj Akhtar、Staffan Ek、Stephen Au、Timo Huusari、Tobias Fritz、Tolga Dinc、Woosong Jung、Yuan Liang、Zhe Liu（各 2 篇），Bichoy Bahr、Brian Shelly、Chengkai Guo、Chulho Kim、Herman Jalli Ng、Hyman Shanan、Mina Kim、Mohamed Abdel-moneum、Patrick Griffin、Salvatore Finocchiaro、Stephen Brookes、Vamshi Krishna Chillara、Yeonggeun Song、Yue Chen（各 3 篇），Dietmar Kissinger、Dongseok Shin、Eslam Helal、Hyung Seok Kim、Sangwook Han、Yann Donnelly（各 4 篇），Aravind Tharayil Narayanan、Min-Seong Choo、Tsung-Hsien Tsai、Weiyu Leng、Woo-Young Choi（各 5 篇），Sungwoo Kim、Swaminathan Sankaran、Yongping Fan（各 6 篇），Han-Gon Ko、Seojin Choi（各 7 篇），Chirn Chye Boon（8 篇），Chih-Hsien Chang（12 篇），Mario Mercandelli、Thomas Byunghak Cho（各 14 篇），Yongsun Lee（15 篇），Ahmed Elkholy（18 篇）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Kyungmin Lee | analog/pll | Samsung Electronics | 7 | 0 |
| Luca Avallone | analog/pll | Infineon Technologies | 9 | 0 |
| Romesh Kumar Nandwana | pll/serdes | University of Illinois | 11 | 0 |
| Woo-Seok Choi | analog/pll/serdes/trx | Seoul National University | 11 | 31 |
| Alessio Santiccioli | analog/digital/pll | Politecnico di Milano | 13 | 0 |
| Ashwin Raghunathan | analog/pll/rf | Texas Instruments | 2 | 0 |
| Benjamin Cook | analog/device/pll/rf | Texas Instruments | 2 | 1 |
| Changhyun Kim | pll | ONE Semiconductor | 2 | 0 |
| Eduardo Alban | pll | Intel | 2 | 0 |
| Gerd Schuppener | adc/analog/pll/rf/rfic | Texas Instruments | 2 | 3 |
| Jason Mix | pll | Intel | 2 | 1 |
| Jonghyun Oh | serdes | Columbia University | 2 | 19 |
| Kaituo Yang | analog/pll/rf/rfic/trx | Nanyang Technological University | 2 | 9 |
| Kwandong Kim | pll/serdes | SK Hynix | 2 | 0 |
| Lars Sundström | adc/pll/rf/rfic | Ericsson | 2 | 1 |
| Michael Connor | analog/pll/rf | Analog Devices | 2 | 0 |
| Nikola Ivanisevic | adc/analog/pll | Ericsson | 2 | 1 |
| Ruey-Bin Sheen | analog/pll/power/serdes | TSMC | 2 | 1 |

合计净增 **64 篇**（唯一 DOI；逐人合计 67 篇，批内合著重复 3 篇：Woo-Seok Choi 与 Jonghyun Oh 合著 2 篇、Lars Sundström 与 Nikola Ivanisevic 合著 1 篇）。净增 0 的 9 位（Kyungmin Lee、Luca Avallone、Romesh Kumar Nandwana、Alessio Santiccioli、Ashwin Raghunathan、Changhyun Kim、Eduardo Alban、Kwandong Kim、Michael Connor）venue 候选依次 11/8/3/10/2/9/2/2/2 篇，其中已入图 6/8/3/10/2/1/2/2/2 篇，Kyungmin Lee 另有同名存疑剔除 5 篇、Changhyun Kim 另有同名存疑剔除 8 篇（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥7.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex。
- venue 口径同第三十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十三圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 67 篇中机构署名与上表锚一致 56 篇（Woo-Seok Choi 31 篇全为 Seoul National University 署名、其中 19 篇 Crossref ORCID 与图内记录 0000-0002-3556-8689 一致；Jonghyun Oh 16 篇 Columbia University 署名、11 篇 ORCID 一致为 0000-0003-0459-577X；Kaituo Yang 4 篇 Nanyang Technological University 署名、ORCID 一致为 0000-0003-1735-2013；Benjamin Cook 1 篇、Gerd Schuppener 2 篇 Texas Instruments 署名；Lars Sundström 与 Nikola Ivanisevic 各 1 篇 Ericsson 署名、为同一篇合著）。余 11 篇：无署名但合著圈一致 9 篇（Kaituo Yang 5 篇、其中 3 篇 ORCID 与其 NTU 署名篇一致；Gerd Schuppener、Jason Mix、Jonghyun Oh、Ruey-Bin Sheen 各 1 篇）；Jonghyun Oh 的 Apple 署名 2 篇（TPEL 2024 合著圈含其 SNU 合著者、TVLSI 2025 无合著圈命中），两篇 ORCID 均与其 Columbia 署名篇一致，证据链闭合。
- 同名/存疑剔除 14 篇：Kyungmin Lee 5 篇（Konkuk University SAR ADC 2 篇、Dongguk University CIS ADC 1 篇、University of Seoul 3D NAND 1 篇；Samsung Semiconductor Inc.（San Jose）TCAD SiC 器件模拟 TED 2024 1 篇，ORCID 与其 Samsung Electronics（Hwaseong）PLL 篇不同、机构与方向均不符）；Changhyun Kim 8 篇（图内为 ONE Semiconductor PLL 作者：Samsung Advanced Institute of Technology 2D 器件 IEDM 2024/VLSI 2026 2 篇、SK hynix IEDM 2024 1 篇、POSTECH DRAM 器件 TED 2 篇、Kangnam University IEEE Sensors Journal 2026 1 篇、无署名 EDL 2021 DRAM 器件与 Nature Electronics 2022 传感器内计算各 1 篇）；Kaituo Yang 1 篇（Hunan University TCAS-II 2026 DQPSK 接收机，无 ORCID、无合著圈命中，存疑不入）。
- venue 误归剔除 0 篇，年份存疑剔除 0 篇，非研究剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–33 各批次）+ `data/graph.json` papers：DOI 集合 7,502、归一标题 7,565（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 132 篇，其中已有 51 篇剔除（DOI 命中 49、仅标题命中 2）、同名存疑剔除 14 篇、venue 误归/非研究/年份存疑剔除各 0 篇，净增逐人合计 67 篇、唯一 DOI 64 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇，为 Kaituo Yang 的 TMTT 2024 双路子采样 PLL 论文与其 CICC 2022 同题会议论文（标题差「2-GHz」前缀、DOI/venue/年份均不同，属会议转期刊扩展版，非重复录入），如实保留。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TCAS-II 10、JSSC 9、ESSCIRC 6、ISSCC 5、TCAS-I 5、CICC 4、ISCAS 4、A-SSCC 3、TMTT 3、TVLSI 3、DATE 2、SSCL 2、TPEL 2、VLSI 2、ICCAD 1、IMS 1、RFIC 1、TED 1。
- 年份：2026 13、2025 8、2024 8、2023 13、2022 12、2021 10。
- topic：wireline/optical 16、digital/EDA 12、power 10、transceiver/RF 10、analog/mixed-signal 8、sensor/reference 4、VCO/oscillator 2、PLL 2。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；64 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Kyungmin Lee 999、Luca Avallone 348、Romesh Kumar Nandwana 3、Woo-Seok Choi 824、Alessio Santiccioli 938、Ashwin Raghunathan 795、Benjamin Cook 881、Changhyun Kim 990、Eduardo Alban 788、Gerd Schuppener 89、Jason Mix 283、Jonghyun Oh 1000、Kaituo Yang 168、Kwandong Kim 18、Lars Sundström 52、Michael Connor 99、Nikola Ivanisevic 主查询 1000 条内无精确匹配（2 篇候选均来自机构补召回）、Ruey-Bin Sheen 2。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jonghyun Oh 末位 1000、Kyungmin Lee 999，截断风险最高，其净增为下限口径。
- 净增 0 的 9 位为已入图占比较高或同名存疑剔除，不代表无论文。
