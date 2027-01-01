# 芯谱论文覆盖第五十一圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool51.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 私有工作目录 的 `pool51-raw/`（不进公开仓）。

## 选人（续第五十圈余量队列）

按第五十圈文档「余量供下圈」队列续选，基线 HEAD 5cb87ae（Expand47）的 `data/graph.json`。复算口径同第五十圈平移一圈：候选池为姓名未出现在 pool1–48 文档、且非第四十九/五十圈已选各 18 位与 deferred 21/14 位（第四十九/五十圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,192 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第五十圈保存的 queue_next 基本一致，差异在此披露：Tzu-Chieh Chou（1 篇/2021）、Claude Desset（2 篇/2021）新插入队列前列、Pierre Bisiaux（2 篇/2021）插入 Philipp Schönle 之后，三人此前无简介/领域标签、Expand47 补齐后本圈入队（已核对 Expand46 基线 graph）；第五十圈余量队列中的 Pierpaolo Palestri 本圈未入队，因其姓名出现在 pool48 文档（合著簇提及），按平移口径 pool1–48 文档提及者排除；其余队列顺序不变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 17 位，见「余量供下圈」）。由此取 18 位（Tzu-Chieh Chou 为 1 篇/2021，其余均为 2 篇/2021）：Tzu-Chieh Chou、Claude Desset、Ming-Han Chou、Mohamed Atef Shehata、Nikhil Chawla、Parikha Mehrotra、Pasquale Davide Schiavone、Pengfei Zuo、Philipp Schönle、Pierre Bisiaux、Roozbeh Jafari、Rotem Banin、Runcong Wu、Sachin S. Sapatnekar、Sai Surya Kiran Pentapati、Satoshi Miura、Seng-Pan U、Seuk Son。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Ming-Han Chou 的 National Taiwan University、Philipp Schönle 的 ETH Zurich、Rotem Banin 的 Intel Corporation、Seng-Pan U 的 University of Macau 出自其 bio；其余为合著簇机构（Tzu-Chieh Chou→National Chiao Tung University，经 Demin Liu/Kuan-Neng Chen；Claude Desset→imec，经 André Bourdoux；Mohamed Atef Shehata→University College Dublin，经 Robert Bogdan Staszewski；Nikhil Chawla→Georgia Institute of Technology，经 Saibal Mukhopadhyay；Parikha Mehrotra→Purdue University，经 Shreyas Sen；Pasquale Davide Schiavone→ETH Zurich，经 Luca Benini 簇，其本批净增篇实际署名 EPFL；Pengfei Zuo→Shanghai Jiao Tong University，经 Yu Hua，其本批净增篇实际署名 Huazhong University of Science and Technology/Huawei Cloud；Pierre Bisiaux→University College Dublin，经 Elena Blokhina；Roozbeh Jafari→Texas A&M University，经 Drew Hall 簇且与其 BioCAS 2023 署名一致；Runcong Wu→Xidian University，经 Yintang Yang；Sachin S. Sapatnekar→University of Minnesota，与其候选篇署名一致；Sai Surya Kiran Pentapati→Georgia Institute of Technology，经 Sung Kyu Lim；Satoshi Miura→National Institute of Information and Communications Technology，经 Akifumi Kasamatsu 簇，其图内与本批净增篇实际署名 THine Electronics；Seuk Son→Seoul National University，经 Jaeha Kim）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Siddhartha Nath、Tibor Schneider、Tsutomu Yoshimura、Umut Celik、Wei He、Wen Shi、Xiaoyu Sun、Xin Ding、Yoshinori Kusuda、Youngsik Hur、Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan（均为 2 篇/2021）、Adam Izraelevitz、Andrea Panigada、Andrei Ardelean、Babar Hussain、Bart Thijssen、Christoph Studer 等（1 篇/2022）。本批 deferred 17 位（与本批已选者同簇）：Po-Chih Chen、Shunichi Kubo、Somok Mondal、Wendi Yang、Yohtaro Umeda（均为 2 篇/2021）、Brian Cline、Danfeng Wang、Naoya Toshida、Saurabh Sinha、Scott Weigand、Xiao Yang、Zeyu Chen（2 篇/2022）、Jiang Hu、Veerle Derudder（2 篇/2023）、Manu Komalan、Sandeep Gupta（2 篇/2024）、Jiahua Shi（2 篇/2026）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十圈 deferred 14 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Tzu-Chieh Chou | analog | National Chiao Tung University | 1 | 0 |
| Claude Desset | analog/rf/rfic | imec | 2 | 1 |
| Ming-Han Chou | analog | National Taiwan University | 2 | 0 |
| Mohamed Atef Shehata | analog/pll | University College Dublin | 2 | 0 |
| Nikhil Chawla | analog/digital/eda | Georgia Institute of Technology | 2 | 1 |
| Parikha Mehrotra | analog/pll | Purdue University | 2 | 1 |
| Pasquale Davide Schiavone | digital/eda/power | ETH Zurich | 2 | 2 |
| Pengfei Zuo | analog | Shanghai Jiao Tong University | 2 | 2 |
| Philipp Schönle | adc/analog/digital/pll | ETH Zurich | 2 | 0 |
| Pierre Bisiaux | pll/power | University College Dublin | 2 | 0 |
| Roozbeh Jafari | analog | Texas A&M University | 2 | 1 |
| Rotem Banin | analog/pll/rf/rfic | Intel Corporation | 2 | 1 |
| Runcong Wu | analog | Xidian University | 2 | 0 |
| Sachin S. Sapatnekar | digital/eda | University of Minnesota | 2 | 43 |
| Sai Surya Kiran Pentapati | digital/eda | Georgia Institute of Technology | 2 | 0 |
| Satoshi Miura | rf/rfic | National Institute of Information and Communications Technology | 2 | 1 |
| Seng-Pan U | adc/analog | University of Macau | 2 | 0 |
| Seuk Son | adc/pll | Seoul National University | 2 | 0 |

合计净增 **53 篇**（唯一 DOI，逐人合计亦 53 篇，批内无合著重复）。净增主要来自 Sachin S. Sapatnekar（43 篇）；其余净增 0 的 9 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），未触发 429 硬停。其中机构补召回返回条数偏少者 3 位（Claude Desset 29 条、Pasquale Davide Schiavone 789 条、Rotem Banin 10 条，其净增为下限口径）；其余 33 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第五十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 3 篇：Mohamed Atef Shehata 的 SSCL 2021 Correction、Sachin S. Sapatnekar 的 ASP-DAC 2022 Review 与 DAC 2026 Special Research Session；Invited Paper 按先例作研究论文保留，本批 2 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 53 篇构成：Claude Desset 1 篇署名 IMEC。Nikhil Chawla 1 篇署名 Intel Corp.，ORCID 0000-0003-3454-6135 与其图内 TIFS 2021 相同。Parikha Mehrotra 1 篇无署名但合著 Shovan Maity/David Yang/Shreyas Sen 图内合著圈。Pasquale Davide Schiavone 2 篇署名 EPFL，TCSI 2026 的 ORCID 0000-0003-2931-0435 与其图内 TVLSI 2021 相同。Pengfei Zuo 2 篇署名 Huazhong University of Science and Technology/Huawei Cloud，ORCID 0000-0001-9982-5130 与其图内 TCAD 2021 相同（TKDE 2024 另合著图内合著者 Yu Hua）。Roozbeh Jafari 1 篇无署名，ORCID 0000-0002-6358-0458 与其图内 TBioCAS 2021 两篇相同。Rotem Banin 1 篇署名 Intel Corporation 且合著 Ashoke Ravi 图内合著圈。Sachin S. Sapatnekar 43 篇署名 University of Minnesota（35 篇）或无署名但合著图内合著圈/Chris H. Kim、Vidya A. Chhabria 等 Minnesota 簇（8 篇），ORCID 0000-0002-5353-2364 在有 ORCID 的篇目一致，整簇保留。Satoshi Miura 1 篇署名 THine Electronics 且合著 Shunichi Kubo/Shinsuke Hara/Satoru Tanoi/Takeshi Yoshida 图内合著圈。
- 同名/存疑剔除 4 篇：Pengfei Zuo 名下 2 篇（Zhejiang University 地球科学 TGRS 2025 两篇，ORCID 0009-0002-7607-7488，与其图内 TCAD 2021 的 ORCID 0000-0001-9982-5130 无关）；Satoshi Miura 名下 2 篇（机器人方向 TIE/TMECH 2021 各一篇，与其 THine Electronics 射频方向无关）。venue 误归剔除 2 篇：Roozbeh Jafari 的 BioCAS 会议 2023 两篇（container 为 IEEE Biomedical Circuits and Systems Conference，非 TBioCAS 期刊）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–50 各批次）+ `data/graph.json` papers：DOI 集合 8,247、归一标题 8,306（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 88 篇，其中已有重复 25 篇（Tzu-Chieh Chou 的 JEDS 2021、Claude Desset 的 JSSC/TCAS-I 2021 各一篇、Ming-Han Chou 的 TCAS-II 2021、Mohamed Atef Shehata 的 JSSC/SSCL 2021 各一篇、Nikhil Chawla 的 DAC/TIFS 2021 各一篇、Parikha Mehrotra 的 ISCAS 2021、Pasquale Davide Schiavone 的 ISCAS/TVLSI 2021 各一篇、Pengfei Zuo 的 DAC/TCAD 2021 各一篇、Pierre Bisiaux 的 IMS/TCAS-I/TCAS-II 2021 各一篇、Roozbeh Jafari 的 TBioCAS 2021 两篇、Runcong Wu 的 IEEE Sensors Journal/TUFFC 2021 各一篇、Sai Surya Kiran Pentapati 的 DAC/TVLSI 2021 各一篇、Satoshi Miura 的 A-SSCC 2021、Seng-Pan U 的 ISCAS 2021、Seuk Son 的 TCAS-I 2021，均为其图内论文、DOI 已在图内），另图内重复 1 篇（Rotem Banin 的 ISSCC 2021「32.6 A K-Band 12.1-to-16.6GHz Subsampling ADPLL…」，图内同题篇无 DOI 且标题写法不同（47.3fsrms），DOI/归一标题查重未命中、人工核对剔除）、同名/存疑剔除 4 篇、venue 误归剔除 2 篇、非研究剔除 3 篇、年份存疑剔除 0 篇，净增逐人合计 53 篇、唯一 DOI 53 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：DATE 13、ASP-DAC 8、TCAD 8、DAC 6、JSSC 4、ICCAD 3、Nature Electronics 2、RFIC 2、CICC 1、IEEE Sensors Journal 1、ISSCC 1、TAP 1、TCSI 1、TKDE 1、TPDS 1。
- 年份：2026 6、2025 8、2024 12、2023 9、2022 7、2021 11。
- topic：digital/EDA 21、analog/mixed-signal 19、transceiver/RF 6、power 2、device 2、VCO/oscillator 2、ADC/DAC 1。

## 复核与漏检披露

- **无 429**：36 槽位共 36 次请求（36 个 200；其中 Claude Desset 机构补召回 29 条、Pasquale Davide Schiavone 789 条、Rotem Banin 10 条，其余满页 1000 条，见上）。
- 逐 DOI 复核：本批未做抽样复核；53 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义，LaTeX 片段按注册原样保留。
- 主查询精确匹配末位位置：Tzu-Chieh Chou 846、Claude Desset 39、Ming-Han Chou 1、Mohamed Atef Shehata 968、Nikhil Chawla 437、Parikha Mehrotra 3、Pasquale Davide Schiavone 41、Pengfei Zuo 814、Philipp Schönle 无精确匹配、Pierre Bisiaux 22、Roozbeh Jafari 947、Rotem Banin 747、Runcong Wu 103、Sachin S. Sapatnekar 843、Sai Surya Kiran Pentapati 73、Satoshi Miura 785、Seng-Pan U 554、Seuk Son 5。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Mohamed Atef Shehata 968、Roozbeh Jafari 947、Tzu-Chieh Chou 846、Sachin S. Sapatnekar 843、Pengfei Zuo 814 截断风险最高（其净增均为下限口径）。Philipp Schönle 主查询与机构补召回均无 given+family 精确匹配（图内 JSSC 2021 亦未召回），其净增 0 为召回失败口径、非无论文。Ming-Han Chou、Parikha Mehrotra、Seuk Son 精确匹配靠前，召回较完整。另 Sachin S. Sapatnekar 的图内 ICCAD 2021 两篇、Seng-Pan U 的图内 TBioCAS 2021 均未在本次 Crossref 返回的 venue 候选中出现，提示其召回亦非完备，净增为下限口径。
- 净增 0 的 9 位中，8 位为 venue 候选仅图内已有重复（Tzu-Chieh Chou、Ming-Han Chou、Mohamed Atef Shehata、Pierre Bisiaux、Runcong Wu、Sai Surya Kiran Pentapati、Seng-Pan U、Seuk Son 中除 Mohamed Atef Shehata 另有非研究剔除 1 篇外），Philipp Schönle 为 venue 候选 0（召回失败，见上），均不代表无论文。
