# 芯谱论文覆盖第二十八圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool28.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool28-raw/`（不进公开仓）。

## 选人

避开前二十七圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 50 位，领域计数 pll 50、analog 1；按稀有度排序取 analog 1 位，再取 pll 单领域中按入图篇数/姓名序前 17 位，其中 14 位为 2 篇、3 位为 3 篇）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Xinyu Wu | analog/pll | University of Idaho | 2 | 0 |
| Junao Zhu | pll | Xidian University | 2 | 0 |
| Kevin Fong | pll | MediaTek, Hsinchu | 2 | 0 |
| Khurram Muhammad | pll | MediaTek, Dallas, TX | 2 | 0 |
| Lei Zeng | pll | Joywell Semiconductor, Shanghai | 2 | 0 |
| Qianshui Yu | pll | Beijing University of Technology | 2 | 0 |
| Qingxuan Lin | pll | Hong Kong University of Science and Technology | 2 | 0 |
| Reed Parker | pll | Broadcom Inc., San Jose, CA | 2 | 0 |
| Riccardo Dell'Orto | pll | Politecnico di Milano | 2 | 0 |
| Weichen Zhao | pll | University of Science and Technology of China | 2 | 1 |
| Yanwei Liu | pll | Southern University of Science and Technology | 2 | 0 |
| Yixuan Wen | pll | University of Electronic Science and Technology of China | 2 | 0 |
| Yongheng Liu | pll | University of Science and Technology of China | 2 | 0 |
| Yu Xin | pll | Beijing University of Technology | 2 | 0 |
| Zhiyu Chen | pll | Samsung Semiconductor, Inc. | 2 | 3 |
| Hao Lian | pll | Guangdong University of Technology | 3 | 0 |
| Ningyi Zhang | pll | Xidian University | 3 | 0 |
| Rui Liu | pll | Xidian University | 3 | 0 |

合计净增 **4 篇**（唯一 DOI，逐人合计亦 4 篇，无批内共著重复）。其余 16 位净增 0（venue 候选依次 Xinyu Wu 13、Junao Zhu 2、Kevin Fong 1、Khurram Muhammad 2、Lei Zeng 2、Qianshui Yu 2、Qingxuan Lin 2、Reed Parker 2、Riccardo Dell'Orto 2、Yanwei Liu 4、Yixuan Wen 2、Yongheng Liu 3、Yu Xin 5、Hao Lian 6、Ningyi Zhang 3、Rui Liu 5 篇，其中已入图 0/2/1/2/1/2/2/2/2/2/2/2/2/3/3/3 篇、同名存疑剔除 13/0/0/0/1/0/0/0/0/2/0/1/3/3/0/2 篇），如实保留在表中。Zhiyu Chen 净增 3 篇为本批主体：图内 2 篇为 Samsung Semiconductor 署名，Crossref 核出其 UT Dallas 时期 300 GHz 上变频方向产出（ORCID 证据链见消歧），合并时机构归属将新增 UT Dallas 历史署名。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试；18 位主查询与机构补召回全部完成。未调用 OpenAlex。
- venue 口径同第二十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十七圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批候选 container 逐一核对，子串误归 0 篇。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选 4 篇中机构署名与上表锚一致 2 篇（Weichen Zhao 的 TCAS-I 2025 署名中国科学技术大学且合著者 Jingyuan Zhang、Xu Yan 均为其图内直接合著者；Zhiyu Chen 的 TCAS-I 2025 署名 Samsung Semiconductor Inc.、ORCID 0000-0001-6073-9067）。余 2 篇为 Zhiyu Chen 的 JSSC 2022（署名 UT Dallas Texas Analog Center of Excellence，ORCID 与 Samsung 篇同一值 0000-0001-6073-9067）与 ISSCC 2021（无署名、无 ORCID，作者三人组 Zhiyu Chen/Wooyeol Choi/Kenneth O 与 JSSC 2022 篇完全相同且为同一 300 GHz 上变频工作的会议版，证据链闭合）。
- 同名/存疑剔除 31 篇：Xinyu Wu 13 篇（MIT TNET 2026 队列网络 1、新疆大学 TGRS 2025 地质反演 1、深圳先进技术研究院 TIE/TMECH/TMC/TVT/TSP/IEEE Sensors Journal/TCSI 共 9、重庆理工大学 IEEE Sensors Journal 2026 1，及同院 TMECH 2026 1；四个不同 ORCID、合著簇与图内 Idaho/MEMs 圈零重合）；Lei Zeng 的 TCAS-II 2021 电阻抗断层成像 SoC 1 篇（无署名、合著者 Chun-Huat Heng 不在图内合著圈，与图内 Joywell 署名无证据链，按存疑剔除，合并时勿直接归入）；Yanwei Liu 的 TVT 2021 VR 视频缓存 1 篇（无署名）与 TVT 2026 路径规划 1 篇（署名广东工业大学）；Yongheng Liu 的 TVT 2026 车联网资源分配 1 篇（署名鹏城实验室）；Yu Xin 的 TVT 2026 OFDM 检测 1 篇（署名中兴通讯）、TAP 2026 与 TGRS 2025 各 1 篇（均署名北京遥感信息研究所）；Zhiyu Chen 6 篇（Rice University 的 TVLSI 2025 与 CICC 2022 内存计算 2、浙江大学 TWC 2026 1、浙江工业大学 TCSI 2024 1、电子科技大学 TED 2025/2022 TWT 与 IGBT 2）；Hao Lian 的 TAES 2025 两篇与 TVT 2025 雷达检测共 3 篇（署名西安电子科技大学/大连水下测控实验室）；Rui Liu 的 TVT 2025 IoV 数据聚合 1 篇（署名 University of Victoria）与 TITS 2024 联邦学习 1 篇（署名南洋理工大学）。
- venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–27 各批次）+ `data/graph.json` papers：DOI 集合 7,221、归一标题 7,284（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 70 篇，其中已有 35 篇剔除（DOI 命中 35、仅标题命中 0）、非研究剔除 0 篇、同名存疑剔除 31 篇、venue 误归剔除 0 篇、年份存疑剔除 0 篇，逐人净增 4 篇、唯一 DOI 4 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订；Zhiyu Chen 上变频两篇因标题含 Power 落 power。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TCAS-I 2、ISSCC 1、JSSC 1。
- 年份：2025 2、2022 1、2021 1。
- topic：power 2、VCO/oscillator 1、analog/mixed-signal 1。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；4 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名；Kenneth O 在 ISSCC/JSSC 两篇中 Crossref 录作 "O Kenneth"/"K. O Kenneth"，合并时建议归一）。
- 主查询精确匹配末位位置：Xinyu Wu 992、Junao Zhu 103、Kevin Fong 967、Khurram Muhammad 1、Lei Zeng 992、Qianshui Yu 8、Qingxuan Lin 125、Reed Parker 14、Riccardo Dell'Orto 主查询无精确匹配（其 2 篇候选由机构补召回命中且均为已入图）、Weichen Zhao 982、Yanwei Liu 999、Yixuan Wen 995、Yongheng Liu 977、Yu Xin 996、Zhiyu Chen 998、Hao Lian 873、Ningyi Zhang 960、Rui Liu 1000。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Xinyu Wu 图内 TED 2025 篇与 Kevin Fong 图内另一篇两查均未召回，截断风险最高。
- 净增 0 的 16 位为已入图占比较高或同名存疑剔除，不代表无论文。
