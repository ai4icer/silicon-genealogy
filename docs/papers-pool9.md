# 芯谱论文覆盖第九圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool9.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。

## 选人

避开前八圈（`docs/papers-pool*.md` 标题名单 + 第七、八圈 36 人）已补学者；按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。初选另有 4 位（Michiel S. J. Steyaert、Ronan A. R. van der Zee、Jorge Lagos、Krishna C. Saraswat）同口径检索净增为 0（venue 候选全部已入图），已换为下表 Plouchart、Venkatesh、Taewook Kang、Shengman Li，零净增 4 人的 8 个检索请求计入下述请求总数。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Jean-Olivier Plouchart | analog/pll/rf/rfic | IBM T. J. Watson Research Center | 10 | 7 |
| Michael Peter Kennedy | analog/pll/rf | University College Dublin | 11 | 21 |
| Andrea Bevilacqua | analog/pll/power/rf/rfic/trx | University of Padova | 14 | 15 |
| Bodhisatwa Sadhu | pll/rf/trx | IBM T. J. Watson Research Center | 10 | 16 |
| Aravind Nagulu | rf/rfic/trx | Washington University in St. Louis → Northeastern University | 16 | 5 |
| Suresh Venkatesh | rf/rfic | Princeton University → North Carolina State University | 10 | 5 |
| Valentina Palazzi | rf/rfid/trx | University of Perugia | 8 | 2 |
| Michele Magno | analog/digital/rfid | ETH Zurich | 11 | 24 |
| Taewook Kang | adc/analog | Sungkyunkwan University（博士 Michigan/Flynn 组） | 11 | 2 |
| Lucien J. Breems | adc/analog/pll/rf | NXP Semiconductors / TU Delft / TU Eindhoven | 7 | 12 |
| Qinwen Fan | analog/power | Delft University of Technology | 16 | 18 |
| Younghyun Lim | analog/pll/power | Kyung Hee University | 10 | 5 |
| Jun-Chau Chien | analog/pll/rf/rfic/serdes | National Taiwan University → UC Berkeley | 7 | 15 |
| Harijot Singh Bindra | adc/analog/rf/serdes | University of Twente | 12 | 2 |
| Jiaqi Gu | digital/eda | Arizona State University | 15 | 12 |
| Yi-Chen Lu | digital/eda | NVIDIA（博士 Georgia Tech） | 12 | 5 |
| Shengman Li | device/digital | Stanford University | 9 | 2 |
| Shadi Dayeh | analog/device | UC San Diego | 3 | 4 |

合计净增 **168 篇**（唯一 DOI；18 人之间合著篇在逐人计数中重复计，逐人合计 172，重复 4 篇均为 Sadhu/Plouchart IBM 合著）。Magno（24）、Kennedy（21）、Fan（18）为大组/高产末位作者，经逐篇机构署名+合著圈核对属实（见消歧），非同名合并。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto；最终 18 人主查询 18 个（`query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000），间隔约 6 秒；机构限定补召回 18 个（每人 1 个，`query.affiliation` 限定上表机构，rows=1000）；另含换人前零净增 4 人的 8 个请求。检索共 44 请求，**429 共 0 次**，未触发硬停。
- venue 口径 `docs/data-model.md` 六档 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE，与第七、八圈同表）。T5/T6 不入（TBME/TIM/JESTPE 等未明列 Transactions 按 T5 排除）。container 归一：A-SSCC 先于 ISSCC、ASP-DAC 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次 venue 写法）。
- 年份取 published-print（无则 published/published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（允许中间名/缩写变体，如 Michael Peter Kennedy、Jean-Olivier Plouchart、Harijot Singh Bindra）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 13 篇，含 ISSCC Session Overview）。
- 消歧逐篇核机构署名+合著圈：18 人入选篇署名与上表机构一致或为机构迁移轨迹（Nagulu: Columbia 博士 → Washington University in St. Louis 助理教授 → 2025 年 Northeastern，2 篇 WashU 署名属实；Venkatesh: Princeton 博士后/研究学者 → NC State，1 篇 Princeton 署名、1 篇无署名 TAP 与博士导师 David Schurig 合著一致；Chien: National Taiwan University 助理教授（2021–2022）→ UC Berkeley，4 篇 NTU 署名属实；Breems: NXP Eindhoven 为主，3 篇 TU Eindhoven 署名但合著圈 Shagun Bajoria/Robert Rutten/Marco Fattori 与主圈一致；Jiaqi Gu 1 篇署名 Crossref 误拼 "Anzona State University"）。无署名篇（Sadhu 4/16、Kennedy 3/21、Plouchart/Bevilacqua/Magno/Nagulu/Venkatesh 各 1）逐篇核合著圈与主圈一致。同名剔除 4 篇，均为 Taewook Kang 同名不同人（Sogang University 光电探测器 1 篇、ETRI 智能计算实验室 SNN 2 篇、Samsung Display TFT 1 篇，署名与合著圈均与 Sungkyunkwan 的 ADC 学者无关）；其余 17 人未发现同名存疑篇。Qinwen Fan、Younghyun Lim、Yi-Chen Lu 三人拼音同名风险较高，入选篇署名（TU Delft / Kyung Hee / NVIDIA）与合著圈（Huajun Zhang、Sunhaeng Heo、Haoxing Ren 等）逐篇一致后保留。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 全部既有 `data/papers*.csv`（含 pool1–8 各批次）：DOI 集合 5,695、归一标题 5,761（去 ISSCC session 编号前缀）；venue 候选逐人合计 328 篇，其中已有 139 篇剔除、非研究剔除 13 篇、同名剔除 4 篇，净增逐人合计 172 篇、唯一 DOI 168 篇。另做模糊标题查重（token Jaccard 预筛，≥0.75 命中 1 篇：Taewook Kang 650μW 语音识别前端 SSCL 2021 版与已入图 CICC 2021 版同标题、DOI/venue 不同，属同题会议版/期刊版，两版均保留）。批次内 DOI 无重复、无同标题重复。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 2 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 2,038（首调 865 截断无正文、次调 1,173）；次调提示 Yi-Chen Lu / Qinwen Fan / Younghyun Lim 同名风险高，已按上条逐篇署名+合著圈复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：JSSC 18、TCAS-I 15、IEEE Sensors Journal 11、ISSCC 11、ISCAS 10、RFIC 10、DATE 8、TMTT 8、ESSCIRC 7、TBioCAS 7、TCAS-II 7、DAC 6、IMS 6、SSCL 6、VLSI 5、MWTL 4、OJ-SSCS 4、ASP-DAC 3、CICC 3、ICCAD 3、TED 3、TVLSI 3、IEDM 2、TAP 2、TCAD 2、EDL 1、Nature Electronics 1、TPEL 1、TUFFC 1。
- 年份：2026 43、2025 46、2024 26、2023 16、2022 23、2021 14。
- topic：transceiver/RF 60、PLL 22、sensor/reference 20、wireline/optical 14、device 13、analog/mixed-signal 12、power 11、digital/EDA 8、ADC/DAC 5、VCO/oscillator 3。

## 复核与漏检披露

- 逐 DOI 复核：抽样 18/168（每人 1 篇，`works/{doi}` 标题核对全一致，18 请求全 200、429 共 0 次）；其余 150 篇未逐 DOI 复核，字段来自 Crossref 检索 API 同一注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Plouchart 481、Kennedy 880、Bevilacqua 905、Sadhu 932、Nagulu 45、Venkatesh 913、Palazzi 273、Magno 955、Taewook Kang 389、Breems 728、Fan 787、Lim 539、Chien 989、Bindra 25、Gu 983、Lu 991、Shengman Li 437、Dayeh 851。Chien/Lu/Gu/Magno/Sadhu/Venkatesh/Bevilacqua/Kennedy 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Palazzi 2、Taewook Kang 2、Bindra 2、Shengman Li 2、Dayeh 4）为主力产出不在 T1–T4 venue、已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文。
- 2026 年入选 43 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
