# 芯谱论文覆盖第三十圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool30.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool30-raw/`（不进公开仓）。

## 选人

避开前二十九圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者。沿用第二十九圈口径（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）时候选只剩 14 位（第二十九圈候选池 32 位取走 18 位后余量），不足 18 位，故本圈把入图篇数上限放宽到 18 篇：候选池 19 位（2–16 篇 14 位、17 篇 1 位、18 篇 4 位），按入图篇数/姓名序取前 18 位，余 1 位（Zule Xu，18 篇）留待下圈。18 位中 pll 单领域 15 位、analog/pll/rf 1 位、analog/rf/rfic 1 位、pll/rf 1 位。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Jeonghyun Lee | pll | Samsung Electronics | 9 | 0 |
| Seungjin Kim | pll | Samsung Electronics | 10 | 0 |
| Xinyu Shen | pll | Institute of Semiconductors, Chinese Academy of Sciences | 10 | 0 |
| Masaru Osada | pll | University of Tokyo | 11 | 0 |
| Sang Won Son | pll | Samsung Semiconductor | 12 | 2 |
| Xi Meng | pll | University of Macau | 12 | 1 |
| Xinlin Geng | pll | University of Electronic Science and Technology of China | 12 | 0 |
| Yuan Gao | pll | Xidian University | 12 | 0 |
| Fan Yang | pll | Peking University | 13 | 0 |
| Peng Chen | pll | University College Dublin | 13 | 1 |
| Yuyang Zhu | pll | University of Tokyo | 13 | 0 |
| Yuang Xiong | pll | Tokyo Institute of Technology | 14 | 1 |
| Juyeop Kim | pll | Korea Advanced Institute of Science and Technology | 15 | 0 |
| Junjun Qiu | pll | Tokyo Institute of Technology | 16 | 0 |
| Francesco Buccoleri | analog/pll/rf | Politecnico di Milano | 17 | 0 |
| Andreia Cathelin | analog/rf/rfic | STMicroelectronics | 18 | 22 |
| Yiyang Shu | pll/rf | University of Electronic Science and Technology of China | 18 | 23 |
| Zheng Sun | pll | Tokyo Institute of Technology | 18 | 1 |

合计净增 **49 篇**（唯一 DOI；逐人合计 51 篇，Xi Meng 与 Peng Chen 共著 OJ-SSCS 1 篇、Yuang Xiong 与 Zheng Sun 共著 SSCL 1 篇，批内重复计）。本批主体为放宽上限后纳入的两位资深学者：Yiyang Shu 23 篇（均为电子科技大学署名、合著圈以 Xun Luo 为核心，Crossref ORCID 全批一致为 0000-0002-6606-9057）与 Andreia Cathelin 22 篇（STMicroelectronics Crolles 署名为主，ORCID 0000-0003-2745-4523），两人图内入图篇数仅 18 篇系既往各圈以 PLL 作者为中心收获、其 RFIC/IMS/ESSCIRC/ISCAS 等产出未被覆盖所致，非同名误并。其余 11 位净增 0（venue 候选依次 Jeonghyun Lee 7、Seungjin Kim 7、Xinyu Shen 11、Masaru Osada 10、Xinlin Geng 11、Yuan Gao 24、Fan Yang 7、Yuyang Zhu 15、Juyeop Kim 18、Junjun Qiu 12、Francesco Buccoleri 17 篇，其中已入图 7/7/10/10/11/8/4/13/11/12/17 篇、同名存疑剔除 0/0/1/0/0/16/3/2/7/0/0 篇），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试；18 位主查询与机构补召回全部完成。未调用 OpenAlex。
- venue 口径同第二十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十九圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC，本批 ESSCIRC 2026/2024 两篇 container 为 ESSERC 已按此归一）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Sang Won Son 的 given 形式 Sangwon/Sang Won 均接受）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 3 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选逐人 51 篇中机构署名与上表锚一致 45 篇（Sang Won Son 2 篇署名 Samsung Semiconductor San Jose 且合著者 Venumadhav Bhagavatula、Xiaohua Yu、Ivan Siu-Chuang Lu 等为其图内合著圈；Peng Chen 的 OJ-SSCS 2026 署名 University College Dublin；Yuang Xiong 与 Zheng Sun 共著 SSCL 2024 署名东京工业大学且两人 ORCID 与图内记录完全一致；Yiyang Shu 23 篇全署名电子科技大学；Andreia Cathelin 17 篇署名 STMicroelectronics Crolles）。余 6 篇：Xi Meng 的 OJ-SSCS 2026 署名 Marvell Technology（标注 formerly with the University of Macau），合著者 Peng Chen、Jun Yin、Pui-In Mak、Robert Bogdan Staszewski 为其图内澳门大学合著圈，合并时机构归属将新增 Marvell 历史署名；Andreia Cathelin 的 JSSC 2026 署名「ST Microelectronics」（空格变体）且合著者 Gwennaël Diverrez、Eric Kerherve、Magali De Matos 与其机构署名一致的 RFIC/IMS/TMTT 多篇相同；其 TCAS-II 2022 无署名但 Crossref ORCID 与其本人一致；其 RFIC 2021 两篇与 ESSCIRC 2021 一篇无署名，合著者 Magali De Matos、Guillaume Tochou 等、Naftali Weiss/Gregory Cooke/Sorin P. Voinigescu 分别出现在其机构署名一致的 RFIC/JSSC/SSCL 篇中，证据链闭合。
- 同名/存疑剔除 52 篇：Xinyu Shen 的 TII 2026 水泥窑 NOx 预测 1 篇（署名济南大学数学科学学院）；Xi Meng 9 篇（北京工业大学信息学部 TII/TIE 模糊神经网络与固废焚烧控制簇，同一 ORCID）；Yuan Gao 16 篇（西安电子科技大学电子工程学院/协同智能系统重点实验室联邦学习与视频异常检测簇 8 篇同一 ORCID、宽禁带半导体器件重点实验室 GaN 器件 EDL/TED 2 篇、南方科技大学微电子学院 ISCAS 2 篇、马萨诸塞大学洛厄尔分校 TMECH 1 篇、复旦大学 TVT 1 篇、西南交通大学 TAES 1 篇、上海大学 TCSI 1 篇；图内 Yuan Gao 为集成电路学部模拟集成电路与系统重点实验室 PLL 方向，以上均无证据链）；Fan Yang 的 TGRS 2026 InSAR 3 篇（署名北京大学但为遥感方向、同一 ORCID，与图内集成电路学院 ADPLL 圈零重合）；Peng Chen 12 篇（东南大学毫米波国家重点实验室数字预失真簇 6 篇同一 ORCID、华为南京 TWC 1 篇、成都理工大学 TGRS 1 篇、浙江工业大学 TIE/TIFS 3 篇、汕头大学 IEEE Sensors Journal 1 篇）；Yuyang Zhu 2 篇（大连理工大学 IEEE Sensors Journal 光声光谱 1、华中科技大学 TPDS 1）；Juyeop Kim 7 篇（淑明女子大学 5G 同步/信道估计簇 TVT/TMC/TCOM，同一 ORCID）；Andreia Cathelin 的 RFIC 2021 LC VCO 1 篇（无署名，合著者 Thomas Tapen、Alyssa Apsel 不在其图内及本批机构署名一致篇的合著圈中，无证据链按存疑剔除，合并时勿直接归入）；Zheng Sun 的 TII 2023 三维重建 1 篇（署名中国科学技术大学精密机械与精密仪器系，ORCID 与图内不同）。
- venue 误归剔除 0 篇；年份存疑剔除 0 篇。
- 非研究剔除 3 篇（均为 Andreia Cathelin）：SSCL 2021 Editorial 1 篇；ISSCC 2021「F3: Silicon Technologies in the Fight Against Pandemics」论坛条目 1 篇；ESSCIRC 2021「Artificial Intelligence: Why moving it to the Edge?」主题演讲式条目 1 篇。其 ISCAS 2023 LNA benchmark 篇虽标题含 Survey，但为带 STMicroelectronics 署名的会议研究论文，按研究论文入选。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–29 各批次）+ `data/graph.json` papers：DOI 集合 7,233、归一标题 7,296（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 296 篇，其中已有 190 篇剔除（DOI 命中 189、仅标题命中 1，为 Francesco Buccoleri 一篇）、非研究剔除 3 篇、同名存疑剔除 52 篇、venue 误归剔除 0 篇、年份存疑剔除 0 篇，逐人净增 51 篇、唯一 DOI 49 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 8、IMS 7、RFIC 7、CICC 5、ESSCIRC 5、TMTT 4、ISCAS 3、ISSCC 2、MWTL 2、OJ-SSCS 2、SSCL 2、TCAS-I 1、TCAS-II 1。
- 年份：2026 7、2025 8、2024 9、2023 13、2022 9、2021 3。
- topic：transceiver/RF 13、analog/mixed-signal 11、VCO/oscillator 10、power 7、PLL 6、ADC/DAC 1、digital/EDA 1。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；49 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）。
- 主查询精确匹配末位位置：Jeonghyun Lee 901、Seungjin Kim 865、Xinyu Shen 735、Masaru Osada 13、Sang Won Son 主查询 1000 条内无精确匹配（靠机构限定补召回召回其 8 篇候选）、Xi Meng 974、Xinlin Geng 314、Yuan Gao 1000、Fan Yang 999、Peng Chen 988、Yuyang Zhu 983、Yuang Xiong 994、Juyeop Kim 110、Junjun Qiu 540、Francesco Buccoleri 17、Andreia Cathelin 816、Yiyang Shu 783、Zheng Sun 985。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yuan Gao 末位 1000、Sang Won Son 主查询无精确匹配，截断/召回风险最高。
- 净增 0 的 11 位为已入图占比较高或同名存疑剔除，不代表无论文。
