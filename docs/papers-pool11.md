# 芯谱论文覆盖第十一圈（18 位薄覆盖学者，429 硬停未查 1 位）

日期：2026-12-31。本批只写 `data/papers_pool11.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool11-raw/`（不进公开仓）。

## 选人

优先补查第十圈因 429 未查的 4 位（Pratap Tumkur Renukaswamy、Saurabh Saxena、Fujiang Lin、Xufeng Kou），再避开前十圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）补 14 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。**Crossref 在查到第 18 位 Yintang Yang 主查询时返回 429，按硬停口径立即停止全部 Crossref 查询、不绕**（见方法），故实际完成检索 17 位、未查 1 位（Yintang Yang，留待下一轮优先补查）；Pratap Tumkur Renukaswamy 与 Arya Behzad 同口径检索净增为 0（venue 候选 6/5 篇全部已入图），429 硬停后无法换人补位，如实保留在表中。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Pratap Tumkur Renukaswamy | adc/analog/pll/rf | imec Leuven | 6 | 0 |
| Saurabh Saxena | adc/pll/serdes/trx | UIUC → IIT Madras | 10 | 8 |
| Fujiang Lin | analog/device/pll/rf/rfic | University of Science and Technology of China | 8 | 3 |
| Xufeng Kou | adc/analog/device/eda/pll | ShanghaiTech University | 2 | 20 |
| Waleed Khalil | adc/analog/pll/rf/rfic/trx | Ohio State University（曾 Intel） | 3 | 4 |
| Ping Gui | adc/analog/pll/rf/rfic/serdes/trx | Southern Methodist University | 4 | 11 |
| Bertan Bakkaloglu | adc/analog/pll/power/rf/rfic/trx | Arizona State University | 4 | 5 |
| Sayfe Kiaei | analog/pll/power/rf/rfic/rfid | Arizona State University | 4 | 2 |
| Ralph Mason | analog/pll/rf/serdes/trx | Carleton University | 2 | 2 |
| Cicero S. Vaucher | analog/pll/rf/rfic | TU Delft / NXP Semiconductors | 2 | 2 |
| Paul Leroux | analog/rf/rfic | KU Leuven | 2 | 6 |
| Martin D. F. Wong | eda | Hong Kong Baptist University（CUHK 合作、曾 UIUC） | 2 | 35 |
| Chung-Kuan Cheng | digital/eda | UC San Diego | 4 | 11 |
| Li-Rong Zheng | analog/digital/pll/rf/rfic/trx | KTH Royal Institute of Technology / Fudan University | 3 | 8 |
| Sang-Gug Lee | analog/pll/rf/trx | KAIST | 5 | 50 |
| Arya Behzad | analog/pll/power/rf/trx | Broadcom | 5 | 0 |
| Huailin Liao | analog/rf/trx | Peking University | 8 | 20 |
| Yintang Yang | analog/device/digital | Xidian University | 14 | 未查（429） |

合计净增 **187 篇**（唯一 DOI；17 位已查学者之间无合著重复，逐人合计亦 187）。Sang-Gug Lee 50 篇为 KAIST NICE Lab 高产末位作者（JSSC 11、TMTT 6、TCAS-II 6 为主），经逐篇机构署名+合著圈核对属实（见消歧），非同名合并；Martin D. F. Wong 35 篇为 EDA 大组末位作者（TCAD 15、DAC 13），同理核对属实。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：17 人 × 2 = 34 请求 200；第 18 位 Yintang Yang 主查询返回 **429，立即硬停**，其机构补召回未发、未做逐 DOI 抽样复核，未换 IP/通道绕行。本任务 Crossref 请求合计 35 个（200×34、429×1），429 疑为同 IP 累计（含并行批次）触发。
- venue 口径同第十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序：A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次写法）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配：连字符名须双音节全对（Sang-Gug Lee 不收 Sang-Hoon/Sang-Min Lee 等、Chung-Kuan Cheng 不收 Chung-ying Cheng 等、Li-Rong Zheng 不收 Li Zheng 等）；中间名缩写不得矛盾（Martin D. F. Wong 不收 Martin C. S. Wong——CUHK 的另一位 EDA 学者，本批主查询中其记录已全部排除）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 1 篇：Chung-Kuan Cheng 的 ICCAD 2024 CAD contest overview）。
- 消歧逐篇核机构署名+合著圈（合著圈 = 该学者图内全部合著者，另以本批机构署名已证实篇的合著者作二度簇核对）：187 篇中机构署名与上表锚一致 134 篇、无署名但图内合著圈命中 15 篇、其余 38 篇逐篇核对保留——其中 36 篇与图内合著圈或本批已证实簇重合（如 Martin D. F. Wong 19 篇署名 CUHK，与其 HKBU 任职期与 Bei Yu/Evangeline F. Y. Young 合作圈一致，given 均为 Martin D. F./Martin 且无 C. S. 矛盾；Li-Rong Zheng 2 篇署名 Guangdong Institute of Intelligence Science and Technology，合著圈命中；Sang-Gug Lee 8 篇无署名 2021 年 KAIST 组论文，合著簇与署名篇重合；Ping Gui 2 篇无署名 ADC 论文，合著 Liang Fang/Xianshan Wen 与 SMU 署名篇重合；Xufeng Kou 1 篇署名 Shanghai Engineering Research Center of Energy Efficient and Custom AI IC，低温 eDRAM 主题与合著簇均与 ShanghaiTech 组一致；Ralph Mason 1 篇署名 Synopsys Ottawa，合著圈为其 Carleton 圈），余 2 篇人工裁定保留：Paul Leroux 1 篇无署名 ISCAS 电容数字转换器（姓名独特、合著 Valentijn De Smedt 为 KU Leuven 圈）、Martin D. F. Wong 1 篇 CUHK 署名 ICCAD 2022（given 全称 Martin D. F.、EDA 主题）。剔除存疑 1 篇：Fujiang Lin 无署名 JEDS 2021 GaN HEMT 模型（合著圈与 USTC 组无关、无法证实）。Ping Gui、Li-Rong Zheng、Huailin Liao、Xufeng Kou 拼音同名风险较高，入选篇署名（SMU、Fudan/KTH、Peking University、ShanghaiTech）或合著簇逐篇一致后保留；Saurabh Saxena 入选 8 篇署名均为 IIT Madras（UIUC 期候选已入图），机构迁移轨迹与简介一致。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–10 各批次）+ `data/graph.json` papers：DOI 集合 6,170、归一标题 6,236（去 ISSCC session 编号前缀）；17 人 venue 候选逐人合计 230 篇，其中已有 41 篇剔除（DOI 命中 41、仅标题命中 0）、非研究剔除 1 篇、同名/存疑剔除 1 篇，净增 187 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.75）命中 0。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 4,968；提示 Martin D. F. Wong 缩写同名、Saurabh Saxena/Li-Rong Zheng 机构迁移风险，已按上条逐篇署名+合著圈复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：ISCAS 21、JSSC 20、TCAD 18、DAC 16、TCAS-I 14、TMTT 14、TCAS-II 11、CICC 7、RFIC 7、TVLSI 6、ASP-DAC 5、ICCAD 5、MWTL 5、A-SSCC 4、TPEL 4、DATE 3、ISSCC 3、SSCL 3、TBioCAS 3、TIE 3、EDL 2、ESSCIRC 2、IEDM 2、JEDS 2、TEMC 2、VLSI 2、IMS 1、Nature Electronics 1、TAES 1。
- 年份：2026 32、2025 36、2024 29、2023 23、2022 36、2021 31。
- topic：transceiver/RF 49、digital/EDA 42、analog/mixed-signal 37、power 25、ADC/DAC 10、sensor/reference 7、PLL 6、device 5、VCO/oscillator 3、wireline/optical 3。

## 复核与漏检披露

- **429 硬停未查 1 位**：Yintang Yang 本批零数据（非零净增），下一轮应优先补查；Pratap Tumkur Renukaswamy、Arya Behzad 已查净增 0（候选 6/5 篇全已入图）。
- 逐 DOI 复核：因 429 硬停本批未做抽样复核；187 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Pratap Tumkur Renukaswamy 79、Saurabh Saxena 480、Fujiang Lin 603、Xufeng Kou 529、Waleed Khalil 537、Ping Gui 857、Bertan Bakkaloglu 141、Sayfe Kiaei 10、Ralph Mason 19、Cicero S. Vaucher 13、Paul Leroux 938、Martin D. F. Wong 474、Chung-Kuan Cheng 660、Li-Rong Zheng 962、Sang-Gug Lee 149、Arya Behzad 338、Huailin Liao 112。Ping Gui/Paul Leroux/Li-Rong Zheng 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Sayfe Kiaei 2、Ralph Mason 2、Cicero S. Vaucher 2、Fujiang Lin 3）为已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文。
- 2026 年入选 32 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
