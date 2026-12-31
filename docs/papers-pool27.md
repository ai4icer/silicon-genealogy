# 芯谱论文覆盖第二十七圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool27.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool27-raw/`（不进公开仓）。

## 选人

避开前二十六圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 67 位，领域计数 pll 67、analog 9、digital 1、eda 1、power 1；按稀有度排序取 digital/eda 与 power 各 1 位、analog 9 位全取，再取 pll 单领域中按入图篇数/姓名序前 7 位，均为 2 篇）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Guillaume Mocquard | digital/eda/pll | ETH Zurich | 2 | 1 |
| Jason Woo | pll/power | University of California, Los Angeles | 2 | 0 |
| Zhixiang Shi | analog/pll | University of Electronic Science and Technology of China | 2 | 0 |
| Yongwoo Jo | analog/pll | Korea Advanced Institute of Science and Technology | 11 | 0 |
| Kyu-Sang Park | analog/pll | University of Illinois | 12 | 0 |
| Pietro Salvi | analog/pll | Politecnico di Milano | 12 | 0 |
| Shiwei Zhang | analog/pll | Tsinghua University | 12 | 0 |
| Qian Xie | analog/pll | University of Electronic Science and Technology of China | 13 | 9 |
| Xiaohua Yu | analog/pll | Fudan University | 13 | 0 |
| Hangi Park | analog/pll | Korea Advanced Institute of Science and Technology | 15 | 0 |
| Jiang Gong | analog/pll | Delft University of Technology | 15 | 1 |
| Bodong Zhang | pll | Hong Kong University of Science and Technology | 2 | 0 |
| Chuqiao Wang | pll | Southern University of Science and Technology | 2 | 0 |
| Dingtao Zeng | pll | Xidian University | 2 | 0 |
| Ge Wang | pll | Xidian University | 2 | 0 |
| Hangil Choi | pll | Korea Advanced Institute of Science and Technology | 2 | 0 |
| Jiao Liu | pll | Fudan University | 2 | 0 |
| Jim Strom | pll | IBM Systems Group | 2 | 0 |

合计净增 **11 篇**（唯一 DOI，逐人合计亦 11 篇，无批内共著重复）。其余 15 位净增 0（venue 候选依次 Jason Woo 2、Zhixiang Shi 2、Yongwoo Jo 10、Kyu-Sang Park 11、Pietro Salvi 10、Shiwei Zhang 13、Xiaohua Yu 12、Hangi Park 11、Bodong Zhang 3、Chuqiao Wang 3、Dingtao Zeng 2、Ge Wang 4、Hangil Choi 2、Jiao Liu 4、Jim Strom 1 篇，其中已入图 2/2/10/11/10/12/12/11/2/2/2/2/2/2/1 篇、同名存疑剔除 0/0/0/0/0/1/0/0/1/1/0/2/0/2/0 篇），如实保留在表中。Qian Xie 净增 9 篇为本批主体：图内 13 篇以 PLL 为主，Crossref 核出其电子科技大学近 fmax 放大器/移相器方向同 ORCID 产出，见消歧。Jiang Gong 图内机构另含 ETH Zurich，本批入选篇署名 Delft University of Technology，与其图内已入图篇署名一致。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试；18 位主查询与机构补召回全部完成。未调用 OpenAlex。
- venue 口径同第二十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十六圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批候选 container 逐一核对，子串误归 1 篇已剔除（见下），未入选。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选 11 篇中机构署名与上表锚一致 10 篇，余 1 篇为 Qian Xie 的 TAP 2021 篇（无署名信息，ORCID 与其图内已入图篇同一值 0000-0002-5232-0298 且合著者 Zheng Wang 在图内合著圈）。Qian Xie 入选 9 篇中 8 篇 ORCID 与其图内已入图篇全为同一值（0000-0002-5232-0298），余 1 篇 RFIC 2023 无 ORCID 但署名电子科技大学且合著者 Fei He、Menghu Ni、Zheng Wang 与 ORCID 篇合著者重合。Guillaume Mocquard 入选 ISCAS 2025 篇署名 ETH Zurich 且合著者 Thomas Burger 在图内合著圈。Jiang Gong 入选 ISSCC 2022 篇署名 Delft University of Technology，合著者 Luc Enthoven、Job van Staveren、Fabio Sebastiano、Masoud Babaie 4 人均为其图内直接合著者。
- 同名/存疑剔除 9 篇：Shiwei Zhang 的 TCSVT 2026 目标计数 1 篇（署名电子科技大学、合著簇零重合）；Qian Xie 的 IEEE Sensors Journal 2025 Wi-Fi 人体活动识别 1 篇（署名西安电子科技大学、ORCID 不同）与 TITS 2023 交通灯检测 1 篇（署名中山大学深圳校区）；Bodong Zhang 的 MWTL 2024 CPPLL 1 篇（署名清华大学深圳国际研究生院、合著簇零重合，与图内 HKUST 署名无证据链，按存疑剔除，合并时勿直接归入）；Chuqiao Wang 的 IEEE Sensors Journal 2025 水声传感器 1 篇（署名西北工业大学机械工程系）；Ge Wang 的 TSG 2025 EV 充电定价 1 篇（署名华北电力大学）与 TII 2023 制造系统 1 篇（署名华南理工大学）；Jiao Liu 的 TGRS 2024 遥感去云 1 篇（署名南开大学）与 TCSVT 2026 人体运动生成 1 篇（署名南洋理工大学）。
- venue 误归剔除 1 篇：Guillaume Mocquard 的 BioCAS 2024 会议论文 1 篇（container 为 IEEE Biomedical Circuits and Systems Conference，属专题会 T5，不计 TBioCAS 期刊）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–26 各批次）+ `data/graph.json` papers：DOI 集合 7,210、归一标题 7,273（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 130 篇，其中已有 109 篇剔除（DOI 命中 109、仅标题命中 0）、非研究剔除 0 篇、同名存疑剔除 9 篇、venue 误归剔除 1 篇、年份存疑剔除 0 篇，逐人净增 11 篇、唯一 DOI 11 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订；Qian Xie 放大器篇多落 power 与 analog/mixed-signal。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：MWTL 2、TCAS-I 2、TCAS-II 2、ISCAS 1、ISSCC 1、RFIC 1、TAP 1、TMTT 1。
- 年份：2025 1、2024 3、2023 3、2022 2、2021 2。
- topic：power 5、analog/mixed-signal 4、transceiver/RF 1、VCO/oscillator 1。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；11 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）。
- 主查询精确匹配末位位置：Guillaume Mocquard 5、Jason Woo 663、Zhixiang Shi 585、Yongwoo Jo 162、Kyu-Sang Park 982、Pietro Salvi 558、Shiwei Zhang 995、Qian Xie 977、Xiaohua Yu 997、Hangi Park 30、Jiang Gong 920、Bodong Zhang 478、Chuqiao Wang 718、Dingtao Zeng 103、Ge Wang 1000、Hangil Choi 3、Jiao Liu 994、Jim Strom 87。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jim Strom 图内 2 篇本批候选仅 1 篇已入图命中（另一篇两查均未召回），截断风险最高。
- 净增 0 的 15 位为已入图占比较高或同名存疑剔除，不代表无论文。
