# 芯谱论文覆盖第四十五圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool45.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool45-raw/`（不进公开仓）。

## 选人（续第四十四圈新口径队列）

按第四十四圈文档「余量供下圈」的新口径队列续选，基线 HEAD d0f1b30（Expand41）的 `data/graph.json`。复算口径：候选池为姓名未出现在 pool1–43 文档、且非第四十四圈已选 18 位与 deferred 15 位（第四十四圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,248 位）；按（last_year 升序、paper_count 升序、姓名升序）排序，复算前 40 位与第四十四圈保存的 queue_next 逐位一致，队列续排无跳变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 17 位，见「余量供下圈」）。由此取 18 位：Chen-Ting Ko、Dawei Ye、Federico Pepe、Jianhui Wu、Jung-Hoon Chun、Kang-Chun Peng、Sangdon Jung、Shufu Wang、Yucai Zhang、Yuguang Liu（以上 2 篇/2020），Abraham Gonzalez、Alessandro Dago、Ameer Haj-Ali、Behrooz Abiri、Cameron Hill、Ching-Hua Wang、Chris Mi、Chun-Xun Lin（以上 1 篇/2021）。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Chen-Ting Ko 的 TSMC、Federico Pepe 的 Vrije Universiteit Brussel、Jianhui Wu 的 Southeast University、Jung-Hoon Chun 的 Sungkyunkwan University、Kang-Chun Peng 的 National Kaohsiung University of Science and Technology、Sangdon Jung 的 Samsung Electronics、Yucai Zhang 的 Auburn University、Yuguang Liu 的 Tsinghua University、Chris Mi 的 San Diego State University 出自各自 bio；其余为合著簇机构（Dawei Ye→University of Twente，经 Ronan A. R. van der Zee 簇；Shufu Wang→Tsinghua University，经 Baoyong Chi/Wei Deng；Abraham Gonzalez 与 Ameer Haj-Ali→University of California Berkeley，经 Krste Asanovic/Elad Alon 簇；Alessandro Dago→Politecnico di Milano，经 Carlo Samori/Salvatore Levantino 簇；Behrooz Abiri→California Institute of Technology，经 Ali Hajimiri；Cameron Hill→Columbia University，经 Harish Krishnaswamy；Ching-Hua Wang→Stanford University，经 H.-S. Philip Wong；Chun-Xun Lin→University of Illinois Urbana-Champaign，经 Martin D. F. Wong）。

余量供下圈：新口径队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Daniel Augusto Villamizar、Daniel Stanley、Erik Anderson、Fan Chen、Filip Maksimovic、Florian Glaser、Foad Arvani、Fred Buhler、Heechun Park、Hui Liu、Hyeongseok Kim、Hyunchul Chung、Jack W. Holloway、Jaeseok Jeon、John Kimionis、Jose Silva-Martinez、Jun Zhang、Kerim Kibaroglu、Khawaja Qasim Maqbool、Lun Li、Martin Wagner、Nathan Narevsky 等（以上 1 篇/2021）。本批 deferred 17 位（与本批已选者同簇）：Kee-Won Kwon、Wei Zheng、Zhenqi Chen、Zhiwei Zong（以上 2 篇/2020）、Florian Bohn、Howard Mao、Hussam AlShammary、Ion Stoica、James Buckwalter、Jonathan Ragan-Kelley、Jonathan Tao、Weier Wan（以上 1 篇/2021）、Hasan Genc（2 篇/2021）、Ching-Hsiang Cheng、Farhana Sheikh、Wen-Chin Liu（2 篇/2023）、Chung-Hung Chen（2 篇/2024）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十四圈 deferred 15 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Chen-Ting Ko | analog/pll | TSMC | 2 | 0 |
| Dawei Ye | analog/pll/rf | University of Twente | 2 | 10 |
| Federico Pepe | analog/pll/rf/rfic | Vrije Universiteit Brussel | 2 | 0 |
| Jianhui Wu | analog/pll/rf/rfic/trx | Southeast University | 2 | 10 |
| Jung-Hoon Chun | analog/pll/rf/rfic/serdes/trx | Sungkyunkwan University | 2 | 37 |
| Kang-Chun Peng | analog/pll/rf/rfic | National Kaohsiung University of Science and Technology | 2 | 4 |
| Sangdon Jung | analog/pll/rf/rfic/trx | Samsung Electronics | 2 | 3 |
| Shufu Wang | pll/rf/rfic | Tsinghua University | 2 | 0 |
| Yucai Zhang | analog/pll/rf/rfic | Auburn University | 2 | 0 |
| Yuguang Liu | analog/digital/pll/rf | Tsinghua University | 2 | 0 |
| Abraham Gonzalez | digital | University of California Berkeley | 1 | 0 |
| Alessandro Dago | pll | Politecnico di Milano | 1 | 6 |
| Ameer Haj-Ali | digital | University of California Berkeley | 1 | 0 |
| Behrooz Abiri | serdes | California Institute of Technology | 1 | 0 |
| Cameron Hill | trx | Columbia University | 1 | 4 |
| Ching-Hua Wang | device | Stanford University | 1 | 0 |
| Chris Mi | power | San Diego State University | 1 | 2 |
| Chun-Xun Lin | eda | University of Illinois Urbana-Champaign | 1 | 3 |

合计净增 **76 篇**（唯一 DOI；逐人合计 79 篇，批内合著重复 3 篇——Sangdon Jung 的 3 篇均为与 Jung-Hoon Chun 合著、已计入其 37 篇）。其中 Jung-Hoon Chun 一人 37 篇（Sungkyunkwan University LiDAR/图像传感器与高速接口簇，见消歧），占本批 49%。净增 0 的 9 位（Chen-Ting Ko、Federico Pepe、Shufu Wang、Yucai Zhang、Yuguang Liu、Abraham Gonzalez、Ameer Haj-Ali、Behrooz Abiri、Ching-Hua Wang）不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 38 次请求（36 个 200、2 个 500、0 个 429）：Federico Pepe 的机构补召回以 Vrije Universiteit Brussel 为锚两次均返回 500（Crossref 服务端 ContentTooLongException），改以 imec 为锚补查一次返回 200/35 条，未触发 429 硬停。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 3 位（Federico Pepe 的 imec 35 条、Chen-Ting Ko 的 TSMC 152 条、Behrooz Abiri 的 California Institute of Technology 725 条，其净增为下限口径）；其余 15 位机构补召回均返回满页 1000 条。18 位主查询均满页 1000 条。
- venue 口径同第四十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十四圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 1 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 79 篇（逐人计）构成：Jung-Hoon Chun 37 篇为 Sungkyunkwan University（27 篇署名）与 SolidVue LiDAR 簇（7 篇署名 SolidVue、3 篇无署名），合著 Jaehyuk Choi/Seong-Jin Kim 贯穿两簇，有 ORCID 者均为 0000-0002-2668-6739（TED 2023 一篇署名 Dongguk University、ORCID 一致，整簇保留）；Dawei Ye 10 篇为 Fudan University→Huazhong University of Science and Technology 簇（与 University of Twente 锚不一致），ORCID 0000-0002-1963-149X 在有 ORCID 的篇目一致，合著 Rongjin Xu/C.-J. Richard Shi/Liangjian Lyu 与图内合著圈连续，方向为数字注入锁定倍频、唤醒接收机与 VCO，整簇保留；Jianhui Wu 10 篇为 Southeast University 簇（6 篇署名 Southeast University，ORCID 0000-0002-7878-498X 一致；3 篇无署名但合著 Jie Sun/Jin Jin 在图内合著圈；1 篇 ISCAS 2021 无署名，合著 Lizhen Zhang 与署名簇同一 SAR ADC 簇，保留）；Alessandro Dago 6 篇全部署名 Politecnico di Milano、ORCID 0000-0001-6763-2799 一致，合著 Salvatore Levantino；Kang-Chun Peng 4 篇 ORCID 0000-0002-8860-8875 一致（2 篇署名 National Kaohsiung University of Science and Technology、合著 Tzyy-Sheng Horng/Wei-Lung Wu 在图内合著圈，2 篇无署名同簇）；Cameron Hill 4 篇合著均为 James F. Buckwalter（图内合著圈），ORCID 0000-0003-3187-4918 在 OJ-SSCS 2022 与 JSSC 2021 两篇一致，署名 LintrinsIC Semiconductors/University of California at Santa Barbara 与 Columbia University 锚不一致，整簇保留；Sangdon Jung 3 篇均为与 Jung-Hoon Chun 合著的 A-SSCC 论文（1 篇署名 Samsung Electronics、2 篇署名 Sungkyunkwan University），与图内 Samsung 时期身份连续；Chun-Xun Lin 3 篇合著 Tsung-Wei Huang（图内合著圈，Taskflow 系列）；Chris Mi 2 篇 ORCID 0000-0002-5471-8953 一致（1 篇署名 San Diego State University、1 篇无署名）。
- 同名/存疑剔除 6 篇：均为 Jianhui Wu 名下——Hunan Institute of Science and Technology 的 Jianhui Wu 5 篇（TCSI 2025/2026、TGRS 2021/2023/2024，高光谱分类/3D 高斯泼溅方向，ORCID 一致为 0000-0002-7226-1619，与图内 Southeast University 的 Jianhui Wu 无关）；ISCAS 2021「Two-Stage Difference-Based Estimation Method for Timing Skew in TI-ADCs」1 篇（合著 Xin Li/Christian Vogel，无署名无图内合著证据，身份存疑剔除）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 非研究剔除 1 篇：Dawei Ye 的 JSSC 2022 Erratum 条目（更正条目，合著圈与 ORCID 本身无疑）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–44 各批次）+ `data/graph.json` papers：DOI 集合 7,969、归一标题 8,030（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 91 篇，其中已有重复 5 篇（Alessandro Dago 的 RFIC 2021、Ameer Haj-Ali 的 DAC 2021、Behrooz Abiri 的 JSSC 2021、Chris Mi 的 TPEL 2021、Chun-Xun Lin 的 TCAD 2021，均为其图内论文、DOI 已在图内）、同名/存疑剔除 6 篇、venue 误归剔除 0 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 79 篇、唯一 DOI 76 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（如 Jianhui Wu 的 ESSCIRC 2021 IoT 接收机前端与 JSSC 2022 扩展版；Jung-Hoon Chun 的 A-SSCC 2022 PAM7 发射机与 SSCL 2023 扩展版、A-SSCC 2025 Trio-Signaling 发射机与 SSCL 2026 扩展版及多篇 LiDAR 会议/期刊同题材论文；Dawei Ye 的唤醒接收机 A-SSCC 2021/RFIC 2022/TMTT 2023 系列），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按新口径队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 14、ISSCC 10、A-SSCC 9、TPEL 7、VLSI 5、IEEE Sensors Journal 4、ISCAS 3、SSCL 3、TMTT 3、OJ-SSCS 2、RFIC 2、TCAD 2、TCAS-I 2、TCAS-II 2、CICC 1、EDL 1、ESSCIRC 1、IMS 1、MWTL 1、TED 1、TPDS 1、TVLSI 1。
- 年份：2026 10、2025 12、2024 8、2023 7、2022 22、2021 17。
- topic：sensor/reference 25、transceiver/RF 22、analog/mixed-signal 8、power 7、ADC/DAC 3、wireline/optical 3、VCO/oscillator 3、PLL 2、digital/EDA 2、device 1。

## 复核与漏检披露

- **无 429**：36 槽位共 38 次请求（36 个 200、Federico Pepe 机构补召回 2 个 500 后改 imec 锚补查成功，见上；其中 3 位机构补召回返回条数偏少）。
- 逐 DOI 复核：本批未做抽样复核；76 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Chen-Ting Ko 未命中、Dawei Ye 961、Federico Pepe 4、Jianhui Wu 898、Jung-Hoon Chun 987、Kang-Chun Peng 111、Sangdon Jung 8、Shufu Wang 81、Yucai Zhang 995、Yuguang Liu 738、Abraham Gonzalez 41、Alessandro Dago 53、Ameer Haj-Ali 2、Behrooz Abiri 2、Cameron Hill 200、Ching-Hua Wang 837、Chris Mi 204、Chun-Xun Lin 29。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yucai Zhang 末位 995、Jung-Hoon Chun 987、Dawei Ye 961、Jianhui Wu 898、Ching-Hua Wang 837 截断风险最高（Jung-Hoon Chun 净增 37 篇仍为下限口径），Chen-Ting Ko 主查询与机构补召回前 1000/152 无精确匹配（原始响应中仅见同姓他人），其净增 0 为下限口径。Federico Pepe、Sangdon Jung、Ameer Haj-Ali、Behrooz Abiri、Abraham Gonzalez、Alessandro Dago、Chun-Xun Lin、Shufu Wang、Kang-Chun Peng 精确匹配靠前，召回较完整。
- 净增 0 的 9 位中，Ameer Haj-Ali、Behrooz Abiri 为 venue 候选仅图内已有重复，Federico Pepe、Shufu Wang、Yucai Zhang、Yuguang Liu、Abraham Gonzalez、Ching-Hua Wang 为产出 venue 不在口径内（精确匹配的 venue 外条目分别为 2、7、107、38、6、4 条，多为同名他人或口径外 venue），Chen-Ting Ko 为 venue 候选 0 篇且主查询无精确匹配，均不代表无论文。
