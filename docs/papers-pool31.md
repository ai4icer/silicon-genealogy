# 芯谱论文覆盖第三十一圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool31.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool31-raw/`（不进公开仓）。

## 选人

避开前三十圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者；第三十圈余量 Zule Xu（18 篇，其名仅在第三十圈选人说明中作为余量出现）优先纳入候选序。沿用第三十圈口径（入图论文 2–18 篇、有简介、图内 last_year ≥2024、有机构锚）时候选只剩 Zule Xu 1 位，不足 18 位，故本圈把入图篇数上限放宽到 28 篇：候选池 20 位（18 篇 1 位、19 篇 4 位、20 篇 1 位、21 篇 2 位、22 篇 1 位、23 篇 1 位、24 篇 2 位、25 篇 2 位、26 篇 3 位、28 篇 3 位），按入图篇数/姓名序取前 18 位，余 2 位（Dingxin Xu、Wenqian Wang，均 28 篇）留待下圈。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Zule Xu | pll | University of Tokyo（现 imec-Netherlands） | 18 | 0 |
| Giacomo Castoro | analog/pll/rf | Politecnico di Milano | 19 | 0 |
| Haoran Li | pll/rf | University of Macau | 19 | 0 |
| Hongzhuo Liu | pll | Tsinghua University | 19 | 0 |
| Shiyan Sun | pll/rf | Tsinghua University | 19 | 0 |
| Angxiao Yan | pll/rf/rfic | Tsinghua University | 20 | 0 |
| Nereo Markulic | adc/pll/rf/trx | imec | 21 | 0 |
| Pingda Guan | analog/pll/rf/rfic | University College Dublin | 21 | 2 |
| Zezheng Liu | pll | Tokyo Institute of Technology | 22 | 0 |
| Shiheng Yang | pll/rf | University of Electronic Science and Technology of China | 23 | 2 |
| Rong Zhou | analog/pll/rf/rfic | Xidian University | 24 | 0 |
| Shiyu Su | analog/digital/pll | University of Waterloo | 24 | 3 |
| Dmytro Cherniak | analog/pll/rf/rfic | Infineon Technologies | 25 | 0 |
| Li Wang | analog/pll/serdes/trx | Hong Kong University of Science and Technology | 25 | 3 |
| Junhua Liu | pll/rf | Peking University | 26 | 0 |
| Michele Rossoni | analog/digital/pll | Politecnico di Milano | 26 | 0 |
| Zunsong Yang | pll/rf/trx | Institute of Microelectronics, Chinese Academy of Sciences | 26 | 0 |
| Bowen Wang | analog/pll/rf | Xidian University | 28 | 1 |

合计净增 **11 篇**（唯一 DOI，逐人合计同为 11 篇，批内无合著重复）。其余 13 位净增 0（venue 候选依次 Zule Xu 12、Giacomo Castoro 17、Haoran Li 13、Hongzhuo Liu 19、Shiyan Sun 21、Angxiao Yan 20、Nereo Markulic 13、Zezheng Liu 22、Rong Zhou 26、Dmytro Cherniak 14、Junhua Liu 22、Michele Rossoni 23、Zunsong Yang 25 篇，其中已入图 12/17/10/19/18/20/13/22/24/14/18/23/25 篇、同名存疑剔除 0/0/3/0/3/0/0/0/2/0/3/0/0 篇，Junhua Liu 另有 venue 误归 1 篇），如实保留在表中。本圈上限放宽后入选者入图覆盖本已较厚，净增低于前圈属预期。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**；抓取中途运行环境重启中断一次（已完成 16 请求），恢复后跳过已完成项续跑剩余 20 请求，未重复请求已完成项。未调用 OpenAlex。
- venue 口径同第三十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC，本批 Pingda Guan 的 ESSCIRC 2025 container 为 ESSERC 已按此归一）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 1 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选 11 篇中机构署名与上表锚一致 9 篇（Pingda Guan 2 篇分别署名 University College Dublin 与清华大学集成电路学院，后者 ORCID 与图内记录一致；Shiheng Yang 2 篇署名电子科技大学、JSSC 篇 ORCID 与图内一致且两篇合著圈相同；Shiyu Su 3 篇署名滑铁卢大学电气与计算机工程系、两篇 JSSC 的 ORCID 一致且合著者为其图内 ISSCC 合著圈，IEDM 2025 自旋量子比特紧凑模型篇同系署名；Li Wang 的 OJ-SSCS 2025 与 SSCL 2025 署名香港科技大学）。余 2 篇：Li Wang 的 JSSC 2026 署名中国科学院，但 Crossref ORCID 与其 OJ-SSCS 2025（港科大署名）一致、合著者 C. Patrick Yue 与 Chongyun Zhang 为其图内合著圈，证据链闭合，合并时机构归属将新增中国科学院历史署名；Bowen Wang 的 SSCL 2021 无署名，合著者 Cong Ding、Woogeun Rhee、Zhihua Wang 均在其图内合著圈（同题材 FSK 收发机 TCAS-I 2024 已入图），按合著圈证据入选。
- 同名/存疑剔除 25 篇：Haoran Li 3 篇（清华大学苏州汽车研究院 TITS 2026 自动泊车 1、山东大学控制科学与工程学院 IEEE Sensors Journal 2025 鱼类计数 1、山东大学电气工程学院 TSG 2023 电热气流 1）；Shiyan Sun 3 篇（海军工程大学武器工程系 IEEE Sensors Journal 2024 故障诊断 1、成都理工大学 TGRS 2025 地震反演 1、上海大学 TGRS 2025 XCO2 降尺度 1）；Rong Zhou 2 篇（广东工业大学自动化学院 TCSI 2025 图像密码 1、无署名 TIE 2021 自抗扰控制 1，两篇 ORCID 互不相同且与图内西安电子科技大学模拟/RF 圈零重合）；Li Wang 2 篇（中国科学技术大学自动化系储能系统 TITS 2022 与 TPEL 2021，同一 ORCID，与图内港科大圈零重合）；Junhua Liu 3 篇（湖南邮电职业技术学院 TWC 2025 ISAC 1；北京大学集成电路学院 TCAD 2023 高西格玛良率与 TCAS-I 2024 模型降阶 2 篇虽机构署名与图内一致，但方向为 EDA/建模、合著圈与图内 ADPLL 圈零重合、图内无 ORCID 可核，按存疑剔除，合并时勿直接归入，如后续证实为同一人再补入）；Bowen Wang 12 篇（广东工业大学自动化学院 CICC 误归另计见下；东北大学 IEEE Sensors Journal 2025 变压器故障诊断、悉尼大学方向 TSG 2021 微电网、TPEL 2026 电机驱动、电子科技大学 TVT 2024/2026 双功能雷达通信 2 篇同一 ORCID、中国矿业大学 TVT 2024 无人机、IEEE Sensors Journal 2021/2022 磁致伸缩传感器 2 篇同一 ORCID、东南大学数学学院 TIE 2026 船舶控制、重庆理工大学 IEEE Sensors Journal 2023 位移传感器、中国科学院空天信息创新研究院 IEEE Sensors Journal 2023 MEMS 谐振传感器、北京理工大学 TVT 2023 无人车博弈）。
- venue 误归剔除 2 篇：Junhua Liu 的 TrustCom 2025（container 含 Trust, Security and Privacy in Computing and Communications，缩写误归 TCOM）1 篇；Bowen Wang 的 ICICC 2026（International Conference on Intelligent Communications and Computing，缩写误归 CICC）1 篇。年份存疑剔除 0 篇。
- 非研究剔除 1 篇：Shiyu Su 的 ISSCC 2026「Tutorial: Principles and Practices of High-Speed Digital-to-Analog Converter Design」教程条目。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–30 各批次）+ `data/graph.json` papers：DOI 集合 7,282、归一标题 7,345（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 370 篇，其中已有 331 篇剔除（全部 DOI 命中、仅标题命中 0）、非研究剔除 1 篇、同名存疑剔除 25 篇、venue 误归剔除 2 篇、年份存疑剔除 0 篇，净增 11 篇唯一 DOI。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇，为 Shiyu Su 的 JSSC 2025 阻断容忍接收机与已入图 ISSCC 2025 同题会议版（DOI 不同，期刊扩展版，按独立论文入选）。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 4、OJ-SSCS 2、SSCL 2、ESSCIRC 1、IEDM 1、VLSI 1。
- 年份：2026 3、2025 6、2024 1、2021 1。
- topic：analog/mixed-signal 4、transceiver/RF 4、wireline/optical 2、PLL 1。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成（中途环境重启中断后断点续跑，已完成 16 请求未重复）。
- 逐 DOI 复核：本批未做抽样复核；11 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）。
- 主查询精确匹配末位位置：Zule Xu 46、Giacomo Castoro 35、Haoran Li 1000、Hongzhuo Liu 258、Shiyan Sun 993、Angxiao Yan 46、Nereo Markulic 115、Pingda Guan 56、Zezheng Liu 867、Shiheng Yang 726、Rong Zhou 1000、Shiyu Su 898、Dmytro Cherniak 163、Li Wang 994、Junhua Liu 984、Michele Rossoni 361、Zunsong Yang 101、Bowen Wang 999。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Haoran Li 与 Rong Zhou 末位 1000，截断风险最高。
- 净增 0 的 13 位为已入图占比较高或同名存疑剔除，不代表无论文。
