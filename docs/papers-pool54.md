# 芯谱论文覆盖第五十四圈（选 18 位，17 位完整 + 1 位机构补召回 429 待补）

日期：2027-01-02。本批只写 `data/papers_pool54.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `pool54-raw/`（不进公开仓）。本批续选第五十三圈「余量供下圈」队列前 18 位；Crossref 在最后 1 个槽位（Zichao Ye 机构补召回）返回 429，按口径硬停不绕，其余 17 位完整、Zichao Ye 主查询已完成（净增为下限口径，机构补召回待下圈优先补抓）。

## 选人（续第五十三圈余量队列）

基线 HEAD 6dbbf61（Expand50）的 `data/graph.json`（学者 21,436、论文 8,418）。候选池沿用第五十三圈口径复算（姓名未出现在 pool1–50 文档、且非第五十一/五十二/五十三圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 2,160 位），按（last_year 升序、paper_count 升序、姓名升序）排序，复算队列前 18 位与第五十三圈保存的余量队列前 18 位完全一致，均为 1 篇/2022：John Bell、Keertana Settaluri、Lin Cong、Marvin Onabajo、Mehmet Meric Isgenc、Michelle E. Chen、Roger T. Howe、Sameh Ibrahim、Seyed-Mehrdad Babamir、Stephen T. Kim、Trevor Odelberg、Venkata S Rayudu、Xinheng Liu、Xu Chi、Yanqing Wu、Yen-Min Tseng、Yuxuan Lin、Zichao Ye。18 位彼此不共享任一图内论文，同簇去重无 deferred、无需顺延补位。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：John Bell→University of Michigan（bio 明示 Michigan 博士、Flynn 组，其图内 JSSC 2022 实际署名 Qualcomm Technologies）；Keertana Settaluri→University of California, Berkeley（经 Borivoje Nikolic）；Lin Cong→University of Texas at Dallas（经 Hoi Lee）；Marvin Onabajo→Northeastern University（图内 ISCAS 2022 及本批 11 篇净增均署名 Northeastern，机构补召回查询时误用合著者 Jose Silva-Martinez 的 Texas A&M University、靠主查询召回，见下）；Mehmet Meric Isgenc→Carnegie Mellon University（经 Diana Marculescu 簇，图内篇署名 CMU）；Michelle E. Chen→Stanford University（经 Eric Pop/H.-S. Philip Wong 簇）；Roger T. Howe→Stanford University（经 Priyanka Raina）；Sameh Ibrahim→University of California, Los Angeles（经 Chih-Kong Ken Yang）；Seyed-Mehrdad Babamir→University of California, Los Angeles（经 Behzad Razavi，其图内 TCAS-I 2022 实际署名 Broadcom）；Stephen T. Kim→Intel（图内 JSSC 2022 为 Intel 10-nm FinFET 产出）；Trevor Odelberg→University of Michigan（经 David D. Wentzloff）；Venkata S Rayudu→University of Texas at Austin（经 David Z. Pan/Ranjit Gharpurey）；Xinheng Liu→University of Illinois Urbana-Champaign（经 Deming Chen）；Xu Chi→University of Electronic Science and Technology of China（bio 明示 UESTC 硕士、导师 Yunqiu Wu）；Yanqing Wu→Peking University（本批 13 篇净增为北大器件簇，机构补召回查询时误用合著簇 Duke University、靠主查询召回，见下）；Yen-Min Tseng→National Taiwan University（bio 明示 NTU 硕士、导师 Shen-Iuan Liu）；Yuxuan Lin→National Taiwan University（经 C. W. Liu 簇）；Zichao Ye→University of California, Berkeley（经 Robert Carl Nikolai Pilawa-Podgurski/Seth R. Sanders）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Ajibayo Adeyeye、Albert Gural、Alessandro Nadalini、Alhad Daftardar、Ali Afsahi、Ali Kiaei、Alix Trouillet、Amitoj Singh、Ana Claudia Arias、Anita Flynn、Arda Uran、Armina Khakpour、Beomkon Kim、Bingzheng Liu、Binjie Zhu、Bogdan Govoreanu、Brian Richards、Burak Gonen、Burhan Ahmad Mudassar、Carl W. Fuller、Ce Shen、Chandrakanth Reddy Chappidi 等（均为 2 篇/2022）。本批 deferred 9 位（与本批已选者共享图内论文）：Aaron D. Franklin（与 Yanqing Wu 同 Nature Electronics 2022）、Chuan-chang Liu（与 Stephen T. Kim）、Joerg Appenzeller（与 Yanqing Wu）、Ki Yong Kim（与 Venkata S Rayudu）、Mehdi Asheghi（与 Michelle E. Chen）、Matthew Beach（2 篇/2024，与 Stephen T. Kim）、C. W. Liu（2 篇/2026，与 Yuxuan Lin）、Lian-Mao Peng（2 篇/2026，与 Yanqing Wu）、Yousr Ismail（2 篇/2026，与 Sameh Ibrahim），其余均为 2 篇/2022；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十一圈 deferred 17 位、第五十二圈 deferred 5 位、第五十三圈 deferred 6 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。另 Zichao Ye 机构补召回一槽因 429 未抓，下圈须优先补抓该槽（或整人重抓并逐 DOI 查重）。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| John Bell | adc | University of Michigan | 1 | 0 |
| Keertana Settaluri | digital | University of California, Berkeley | 1 | 0 |
| Lin Cong | power | University of Texas at Dallas | 1 | 0 |
| Marvin Onabajo | analog | Northeastern University | 1 | 16 |
| Mehmet Meric Isgenc | digital/eda | Carnegie Mellon University | 1 | 0 |
| Michelle E. Chen | device | Stanford University | 1 | 0 |
| Roger T. Howe | rf/rfic | Stanford University | 1 | 0 |
| Sameh Ibrahim | analog | University of California, Los Angeles | 1 | 0 |
| Seyed-Mehrdad Babamir | rf/rfic | University of California, Los Angeles | 1 | 0 |
| Stephen T. Kim | rf | Intel | 1 | 0 |
| Trevor Odelberg | trx | University of Michigan | 1 | 0 |
| Venkata S Rayudu | eda | University of Texas at Austin | 1 | 0 |
| Xinheng Liu | eda | University of Illinois Urbana-Champaign | 1 | 0 |
| Xu Chi | device | University of Electronic Science and Technology of China | 1 | 0 |
| Yanqing Wu | device | Peking University | 1 | 13 |
| Yen-Min Tseng | analog | National Taiwan University | 1 | 0 |
| Yuxuan Lin | device | National Taiwan University | 1 | 1 |
| Zichao Ye | power | University of California, Berkeley | 1 | 3 |

合计净增 **33 篇**（唯一 DOI，逐人合计亦 33 篇，批内无合著重复）。净增 0 的 14 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<机构锚>`（Marvin Onabajo 查询锚为 Texas A&M University、Yanqing Wu 查询锚为 Duke University，均系合著簇误锚、靠主查询召回后以署名/ORCID/合著圈重新锚定，见上；其余同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求，35 次 200、最后 1 次（Zichao Ye 机构补召回）429 硬停不绕、未重试；其中 Keertana Settaluri 主查询 207 条/机构补召回 42 条、Stephen T. Kim 机构补召回 211 条，其余 32 个 200 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十三圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 33 篇构成：Marvin Onabajo 16 篇中 11 篇署名 Northeastern University，5 篇无署名但 ORCID 0000-0002-6044-3693 与其 Northeastern 署名篇一致（其图内 ISCAS 2022 亦署名 Northeastern，与合著者 Jose Silva-Martinez 的 Texas A&M 无关）。Yanqing Wu 13 篇为 Peking University 器件簇（IEDM 6、EDL 3、Nature Electronics 2、JEDS 1、TED 1；其中 9 篇署名 Peking University、1 篇署名 Huazhong University of Science and Technology（Wuhan），余 3 篇无署名但 ORCID 0000-0003-2578-5214 与其北大署名篇一致，合著圈 Xiong Xiong/Qianlan Hu/Ru Huang 一致，与其图内 Nature Electronics 2022 FET 基准论文同方向同簇）。Yuxuan Lin 1 篇 JEDS 2022 署名 National Taiwan University 且合著 C. W. Liu 等图内合著圈。Zichao Ye 3 篇 TPEL 均署名 University of California, Berkeley 且合著 Robert C. N. Pilawa-Podgurski（图内 canonical 名 Robert Carl Nikolai Pilawa-Podgurski 的缩写形）。
- 同名/存疑剔除 6 篇：Yanqing Wu 名下 3 篇 TPEL 2026（Zhejiang University 电力电子方向，ORCID 0009-0008-8624-1847，与北大器件簇无关，为同名他人）；Yuxuan Lin 名下 2 篇（TED 2023 署名 TSMC San Jose、Nature Electronics 2024 印刷氧化镓介质，两篇互共享 ORCID 0000-0003-0638-2620 但与 NTU 图内合著圈无任何交集、身份未证，存疑剔除）；Sameh Ibrahim 名下 1 篇 ISCAS 2021 蓝牙接收机（无署名、无 ORCID、无图内合著圈交集，身份未证，存疑剔除）。venue 误归剔除 0 篇。非研究剔除 1 篇：Marvin Onabajo 名下 TCAS-I 2025 MWSCAS guest editorial 一篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–53 各批次）+ `data/graph.json` papers：DOI 集合 8,366、归一标题 8,425（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 59 篇，其中已有重复 19 篇（John Bell 的 JSSC 2022、Keertana Settaluri 的 TCAD 2022、Lin Cong 的 JSSC 2022、Marvin Onabajo 的 ISCAS 2022、Mehmet Meric Isgenc 的 TCAD 2022、Roger T. Howe 的 ASP-DAC 2022、Sameh Ibrahim 的 TCAS-II 2022、Seyed-Mehrdad Babamir 的 TCAS-I 2022、Stephen T. Kim 的 VLSI 2025、Trevor Odelberg 的 ISSCC 2022 与 RFIC 2021/OJ-SSCS 2023/ISCAS 2024/RFIC 2024、Venkata S Rayudu 的 RFIC 2022、Xinheng Liu 的 ASP-DAC 2022、Xu Chi 的 TMTT 2022、Yuxuan Lin 的 EDL 2022、Zichao Ye 的 TPEL 2022，DOI 均已在图内或既有批次；Michelle E. Chen、Yen-Min Tseng 图内论文未被本次召回，见漏检披露）、同名/存疑剔除 6 篇、venue 误归剔除 0 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 33 篇、唯一 DOI 33 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十三圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：IEDM 6、TCAS-I 6、EDL 3、TPEL 3、ISCAS 2、JEDS 2、JSSC 2、Nature Electronics 2、TCAS-II 2、SSCL 1、TCAD 1、TED 1、TMTT 1、TVLSI 1。
- 年份：2026 3、2025 8、2024 3、2023 4、2022 9、2021 6。
- topic：power 9、device 6、sensor/reference 5、transceiver/RF 5、digital/EDA 4、analog/mixed-signal 4。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，35 次 200、最后 1 次 429 硬停（Zichao Ye 机构补召回，响应体为空，未重试不绕；其主查询已完成、净增 3 篇为下限口径，该槽待下圈优先补抓）。Keertana Settaluri 主查询 207 条/机构补召回 42 条、Stephen T. Kim 机构补召回 211 条，其余 200 槽位满页 1000 条（见上）。
- 逐 DOI 复核：本批未做抽样复核；33 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义，LaTeX 片段按注册原样保留。
- 主查询精确匹配末位位置：John Bell 284、Keertana Settaluri 1、Lin Cong 998、Marvin Onabajo 57、Mehmet Meric Isgenc 2、Michelle E. Chen 342、Roger T. Howe 942、Sameh Ibrahim 994、Seyed-Mehrdad Babamir 1、Stephen T. Kim 988、Trevor Odelberg 7、Venkata S Rayudu 27、Xinheng Liu 570、Xu Chi 733、Yanqing Wu 998、Yen-Min Tseng 2、Yuxuan Lin 801、Zichao Ye 665。末位靠后者虽已做机构限定补召回（Zichao Ye 该槽 429 未抓），召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Lin Cong 998、Yanqing Wu 998、Sameh Ibrahim 994、Stephen T. Kim 988、Roger T. Howe 942 截断风险最高（其净增均为下限口径）。Keertana Settaluri、Seyed-Mehrdad Babamir、Mehmet Meric Isgenc、Yen-Min Tseng、Trevor Odelberg 精确匹配靠前，召回较完整。另 Michelle E. Chen 的图内 EDL 2022、Yen-Min Tseng 的图内 VLSI 2022、Stephen T. Kim 的图内 JSSC 2022、Yanqing Wu 的图内 Nature Electronics 2022 均未在本次 Crossref 返回的 venue 候选中出现，提示其召回亦非完备，净增为下限口径。
- 净增 0 的 14 位中，11 位为 venue 候选仅图内/既有重复（John Bell、Keertana Settaluri、Lin Cong、Mehmet Meric Isgenc、Roger T. Howe、Seyed-Mehrdad Babamir、Stephen T. Kim、Trevor Odelberg、Venkata S Rayudu、Xinheng Liu、Xu Chi），Sameh Ibrahim 为图内重复外另有存疑剔除 1 篇，Michelle E. Chen、Yen-Min Tseng 为 venue 候选 0 篇（图内论文未被召回），均不代表无论文。
