# 芯谱论文覆盖第二十三圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool23.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool23-raw/`（不进公开仓）。

## 选人

避开前二十二圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 digital/eda/power/rfic/rf 等领域（候选池 115 位，其中 adc/serdes/trx/rfid 各 0 位、device/eda 各 2 位同为首字母缩写名（K. Tien、M. Yeck）、Crossref 精确匹配不可靠未选，digital 4 位中另 2 位即该二人、power 2 位、rfic 5 位、rf 43 位，故优先稀有领域；按稀有度排序取 digital/power 2 位 + rfic 5 位 + rf 按入图篇数/姓名序前 11 位补满 18 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Xu Liu | digital/eda/pll/power | Beijing University of Technology | 5 | 1 |
| Peiyuan Wan | digital/eda/pll/power | Beijing University of Technology | 7 | 3 |
| Jinchen Wang | analog/pll/rf/rfic | Massachusetts Institute of Technology | 11 | 2 |
| Abanob Shehata | analog/pll/rf/rfic | Politecnico di Milano | 12 | 2 |
| Feng Bu | analog/pll/rfic | Xidian University | 12 | 0 |
| Peter Vis | analog/rf/rfic | imec, Eindhoven | 13 | 1 |
| Johan H. C. van den Heuvel | analog/pll/rf/rfic | imec-Netherlands / Holst Centre | 14 | 0 |
| Hongyang Zhang | analog/pll/rf | University of Electronic Science and Technology of China | 3 | 3 |
| Tianle Chen | analog/pll/rf | Institute of Microelectronics of the Chinese Academy of Sciences | 3 | 0 |
| Xueying Jiang | analog/pll/rf | University of Macau | 3 | 1 |
| Yao Xiao | analog/pll/rf | University of Electronic Science and Technology of China | 3 | 2 |
| Yu Duan | analog/pll/rf | University of Macau | 3 | 0 |
| Ikkyun Jo | analog/pll/rf | Samsung Electronics（简介另称大阪大学，见复核披露） | 4 | 0 |
| Jingchu He | analog/pll/rf | Delft University of Technology | 4 | 0 |
| Junjie Chen | analog/pll/rf | Institute of Semiconductors, Chinese Academy of Sciences | 4 | 0 |
| Li Zhang | analog/pll/rf | Tsinghua University | 4 | 0 |
| Shuangfeng Kong | analog/pll/rf | Hong Kong University of Science and Technology (Guangzhou) | 4 | 0 |
| Shujiang Ji | analog/pll/rf | Fudan University | 4 | 0 |

合计净增 **15 篇**（唯一 DOI，逐人合计亦 15 篇；Peiyuan Wan 的 A-SSCC 2021 一篇合著含 Xu Liu，合并时 Xu Liu 亦得该篇署名）。其余 10 位净增 0（venue 候选依次 Feng Bu 12、Johan H. C. van den Heuvel 9、Tianle Chen 3、Yu Duan 6、Ikkyun Jo 2、Jingchu He 4、Junjie Chen 12、Li Zhang 8、Shuangfeng Kong 4、Shujiang Ji 4 篇，其中同名/存疑剔除 0/0/0/4/0/0/8/8/0/0 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Johan H. C. van den Heuvel 主查询用 Johan van den Heuvel）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。
- venue 口径同第二十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十二圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Johan H. C. van den Heuvel 另接受 family=van den Heuvel 变体）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 15 篇中机构署名与上表锚一致 10 篇、其余 5 篇逐类核对保留——Peiyuan Wan 的 A-SSCC 2021 无署名，合著者 Xu Liu/Zhijie Chen 均在图内合著圈；Jinchen Wang 入选 2 篇均无署名，Nature Electronics 2025 合著者 Ruonan Han 在图内合著圈，TMTT 2021 功放优化篇合著簇与图内 MIT 簇零重合，但其 Crossref ORCID 与图内 MIT 簇 JSSC 2021/2026、TMTT 2026 及 Nature Electronics 2025 篇全为同一值，判定同一人保留；Abanob Shehata 入选 2 篇 SSCL 署名 Tokyo Institute of Technology / Institute of Science Tokyo（图内机构锚 Politecnico di Milano 为旧署名），合著者 Chun Wang/Chenxin Liu/Hans Herdian/Kazuaki Kunihiro/Hiroyuki Sakai/Atsushi Shirane/Kenichi Okada 等均在图内合著圈，且 ORCID 与其 Politecnico di Milano 署名 JSSC 2022 及东京署名 JSSC 2025/2026 篇全为同一值，判定同一人迁至东京后的产出（合并时建议更新机构轨迹）。同名/存疑剔除 37 篇：Xu Liu 的 TrustCom 2021 云平台 2 篇（署名 China Academy of Industrial Internet）、Watrix 步态识别簇 3 篇（ORCID 与图内北京工业大学簇不同）；Hongyang Zhang 的悉尼科技大学 OTFS 簇 3 篇（ORCID 互同、与电子科技大学簇无交集）、Oregon State University 韧性优化 1 篇、曲阜师范大学车辆控制 1 篇、浙江大学停车调度 1 篇、University of Waterloo 零知识证明 1 篇、香港中文大学 RF 语言模型 1 篇（无一篇署名电子科技大学）；Yao Xiao 的电子科技大学 ADC 神经网络校准簇 4 篇（TCAS-II 2024/ISCAS 2023×2/TVLSI 2024，与图内 PLL 簇同校但合著簇零重合、TCAS-II 篇 ORCID 与其 PLL 簇 MWTL 2024/JSSC 2024 篇不同，按存疑剔除）；Yu Duan 的天津理工大学多实例生成、西北工业大学模糊聚类与数字移相器、吉林大学反射显示器件各 1 篇；Junjie Chen 的天津大学编译器/软件工程簇 5 篇、华东师范大学航班可视化 1 篇、无署名物理层认证 1 篇、河南理工大学遥感 1 篇；Li Zhang 的中国科学院大学区块链、华南理工大学视觉系统、武汉大学/国防科技大学遥感分割簇 3 篇、ByteDance 视频压缩 2 篇、江苏大学电机 1 篇（无一篇署名清华大学）。拼音同名风险较高者（Xu Liu、Hongyang Zhang、Yao Xiao、Yu Duan、Junjie Chen、Li Zhang）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–22 各批次）+ `data/graph.json` papers：DOI 集合 7,062、归一标题 7,125（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 150 篇，其中已有 98 篇剔除（DOI 命中 97、仅标题命中 1）、非研究剔除 0 篇、同名存疑剔除 37 篇，逐人净增 15 篇、唯一 DOI 15 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版关系（Hongyang Zhang 的 TCAS-II 2025 与 TMTT 2025 同为 6.8–14.4GHz 频率综合器系列），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TMTT 3、SSCL 2、TVLSI 2、A-SSCC 1、CICC 1、ESSCIRC 1、ISCAS 1、MWTL 1、Nature Electronics 1、TBioCAS 1、TCAS-II 1。
- 年份：2026 4、2025 6、2024 2、2023 1、2021 2。
- topic：transceiver/RF 6、PLL 3、digital/EDA 3、analog/mixed-signal 2、power 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；15 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Xu Liu 997、Peiyuan Wan 889、Jinchen Wang 993、Abanob Shehata 988、Feng Bu 739、Peter Vis 568、Johan H. C. van den Heuvel 主查询前 1000 无精确匹配（机构补召回得候选 9 篇）、Hongyang Zhang 997、Tianle Chen 912、Xueying Jiang 983、Yao Xiao 996、Yu Duan 982、Ikkyun Jo 主查询前 1000 无精确匹配（机构补召回得候选 2 篇）、Jingchu He 83、Junjie Chen 1000、Li Zhang 1000、Shuangfeng Kong 22、Shujiang Ji 146。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Junjie Chen、Li Zhang 末位 1000，截断风险最高。
- venue 归一误判 8 篇均在同名剔除内、未入选：TrustCom 因含子串「tcom」误归 TCOM 2 篇、ASME Design Automation Conference 误归 DAC 1 篇、ACM Transactions on Software Engineering and Methodology 误归 TSE 5 篇，合并时勿按候选计数引用。入选 Peter Vis 1 篇 container 为 IEEE Biomedical Circuits and Systems Conference (BioCAS) 2025，沿前圈口径归 TBioCAS，合并时如需区分会议/期刊须另行披露。
- 图内既有节点存疑（本批未改）：Hongyang Zhang 图内 3 篇含 TCAS-II 2021 PAM-4 RX 一篇（Mazzanti 合著簇），与电子科技大学 PLL 簇无交集，疑图内同名合并，合并本批时建议核该节点是否应拆分。Ikkyun Jo 简介称大阪大学、图内机构锚与候选 2 篇署名均为 Samsung Electronics，本批未核其机构轨迹。
- 净增 0 的 10 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 4 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
