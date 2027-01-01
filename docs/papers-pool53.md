# 芯谱论文覆盖第五十三圈（选 18 位，全部完成）

日期：2027-01-01。本批只写 `data/papers_pool53.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `pool53-raw/`（不进公开仓）。本批优先补抓第五十二圈因 Crossref 429 未抓取的 7 位，再续选 11 位，共 18 位全部完成抓取与分析（无 429）。

## 选人（补抓第五十二圈未抓 7 位 + 续余量队列）

基线 HEAD b40d6a1（Expand49）的 `data/graph.json`。前 7 位为第五十二圈 429 未抓取者，机构锚沿用第五十二圈预定：Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan、Adam Izraelevitz、Andrea Panigada。其余 11 位按第五十二圈方法平移一圈续选：候选池为姓名未出现在 pool1–50 文档、且非第五十一/五十二圈已选各 18 位与 deferred 17/5 位、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,172 位）；按（last_year 升序、paper_count 升序、姓名升序）排序，复算队列与第五十二圈保存的 queue_next 前 40 位完全一致。贪心同簇去重对本批全部 18 位（前 7 位 + 续选）执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 6 位，见「余量供下圈」）。续选 11 位均为 1 篇/2022：Andrei Ardelean、Babar Hussain、Bart Thijssen、Christoph Studer、Chung-Wei Lin、Dhruv Patel、Fei Ding、Guanhua Wang、Guanrong Hou、Jean Anne Incorvia、Jiahui Yuan。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Christoph Studer 的 ETH Zurich 出自其 bio（教授）；其余为合著簇机构（Yu-Wei Liu→National Yang Ming Chiao Tung University，经 Kuan-Neng Chen/Chenming Hu 簇；Yunhong Kim→Yonsei University，经 Youngcheol Chae；Yunyi Gong→Georgia Institute of Technology，经 John D. Cressler；Zheng Song、Zixiang Wan→Tsinghua University，经 Baoyong Chi/Woogeun Rhee 簇；Adam Izraelevitz→University of California, Berkeley，经 Borivoje Nikolic/Krste Asanovic，其图内篇实际署名 SiFive；Andrea Panigada→University of California, San Diego，经 Ian Galton；Andrei Ardelean→EPFL，经 Edoardo Charbon 簇；Babar Hussain→Hong Kong University of Science and Technology，经 C. Patrick Yue；Bart Thijssen→imec，经 Yao-Hong Liu 簇，其图内 JSSC 2021 为 UTwente 时期产出；Chung-Wei Lin→National Taiwan University，经 Iris Hui-Ru Jiang；Dhruv Patel→University of Toronto，经 Tony Chan Carusone；Fei Ding→University of California, Berkeley，经 Tsu-Jae King Liu 簇；Guanhua Wang→Southern Methodist University，经 Ping Gui；Guanrong Hou→University of California, Los Angeles，经 Behzad Razavi；Jean Anne Incorvia→University of Texas at Austin，经 David Z. Pan 簇；Jiahui Yuan→Xidian University，经 Yintang Yang 簇）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 John Bell、Keertana Settaluri、Lin Cong、Marvin Onabajo、Mehmet Meric Isgenc、Michelle E. Chen、Roger T. Howe、Sameh Ibrahim、Seyed-Mehrdad Babamir、Stephen T. Kim、Trevor Odelberg、Venkata S Rayudu、Xinheng Liu、Xu Chi、Yanqing Wu、Yen-Min Tseng、Yuxuan Lin、Zichao Ye（均为 1 篇/2022）、Aaron D. Franklin、Ajibayo Adeyeye 等（2 篇/2022）。本批 deferred 6 位（与本批已选者同簇）：Paul Mos（1 篇/2022）、Alireza Sharif Bakhtiar、Jone F. Chen、Meng-Hsueh Chiang、Yi-Ting Wu（均为 2 篇/2022）、Claudio Bruschini（2 篇/2024）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十一圈 deferred 17 位、第五十二圈 deferred 5 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Yu-Wei Liu | analog/device | National Yang Ming Chiao Tung University | 2 | 0 |
| Yunhong Kim | adc | Yonsei University | 2 | 0 |
| Yunyi Gong | device | Georgia Institute of Technology | 2 | 0 |
| Zheng Song | pll | Tsinghua University | 2 | 0 |
| Zixiang Wan | pll | Tsinghua University | 2 | 0 |
| Adam Izraelevitz | digital | University of California, Berkeley | 1 | 0 |
| Andrea Panigada | adc | University of California, San Diego | 1 | 0 |
| Andrei Ardelean | analog | EPFL | 1 | 0 |
| Babar Hussain | analog | Hong Kong University of Science and Technology | 1 | 1 |
| Bart Thijssen | trx | imec | 1 | 0 |
| Christoph Studer | digital/rf/trx | ETH Zurich | 1 | 35 |
| Chung-Wei Lin | eda | National Taiwan University | 1 | 6 |
| Dhruv Patel | serdes | University of Toronto | 1 | 2 |
| Fei Ding | device | University of California, Berkeley | 1 | 1 |
| Guanhua Wang | adc | Southern Methodist University | 1 | 0 |
| Guanrong Hou | serdes | University of California, Los Angeles | 1 | 0 |
| Jean Anne Incorvia | device | University of Texas at Austin | 1 | 7 |
| Jiahui Yuan | device | Xidian University | 1 | 1 |

合计净增 **53 篇**（唯一 DOI，逐人合计亦 53 篇，批内无合著重复）。净增 0 的 11 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求，全部 200、无 429；其中机构补召回返回条数偏少者 2 位（Andrei Ardelean 57 条、Bart Thijssen 364 条，其净增为下限口径），其余 34 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十二圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 2 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 53 篇构成：Babar Hussain 1 篇署名 Hong Kong University of Science and Technology 且合著 C. Patrick Yue，ORCID 0000-0001-9649-7813 与其图内篇相同。Christoph Studer 35 篇中 28 篇署名 ETH Zurich（其中 1 篇署名简写 ETH、合著 Thomas Burger 簇），7 篇无署名但 ORCID 0000-0001-8950-6267 与其 ETH 署名篇一致（5 篇）或合著 Oscar Castañeda 等图内合著圈（ESSCIRC 2021）/大规模 MIMO 方向（ISCAS 2021）。Chung-Wei Lin 6 篇均署名 National Taiwan University、EDA/智能交通方向，与其图内 DATE 2022 同簇。Dhruv Patel 2 篇：JSSC 2023 署名 University of Toronto 且合著 Alireza Sharif-Bakhtiar，TCAS-I 2021 无署名但 ORCID 0000-0003-4282-5337 与 JSSC 2023 相同。Fei Ding 1 篇 TED 2025 署名 University of California, Berkeley 且合著 Yi-Ting Wu/Meng-Hsueh Chiang 图内合著圈。Jean Anne Incorvia 7 篇中 6 篇署名 University of Texas at Austin，TCAS-I 2021 无署名但 ORCID 0000-0002-4805-2112 与其 UT Austin 署名篇一致。Jiahui Yuan 1 篇 TED 2023 署名 Xidian University（广州研究院）、GaN HEMT 方向，与其图内篇同机构同方向。
- 同名/存疑剔除 21 篇：Yunhong Kim 名下 1 篇（Samsung Electronics 图像传感器 ISCAS 2023，无图内合著圈交集、身份未证，存疑剔除）；Chung-Wei Lin 名下 1 篇（National Taiwan University of Science and Technology 的 SAR ADC ISCAS 2025，机构与方向均与其 NTU EDA 簇无关，为同名他人）；Fei Ding 名下 9 篇（National Renewable Energy Laboratory 电力系统方向 TSG 5 篇、Hunan University 车辆/自动驾驶方向 TITS 3 篇等，ORCID 各异，均无图内合著圈交集）；Guanhua Wang 名下 8 篇（Tsinghua University 卫星通信方向 TCOM/TWC/TVT 6 篇 ORCID 0000-0002-7024-4292、程序分析方向 TSE 2021 一篇 ORCID 0000-0003-1393-5326、配电网故障定位 TSG 2021 一篇，均与其 ADC 方向无关）；Jiahui Yuan 名下 2 篇（Beijing University of Chemical Technology MRI 谱仪 IEEE Sensors Journal 2025、Jinan University 无人机频谱识别 TVT 2025，均无图内合著圈交集）。venue 误归剔除 1 篇：Jiahui Yuan 名下 EAI 信息化经济管理会议（缩写同为 IEDM）2024 一篇，container 含 IEDM 被误归，非 IEEE IEDM 且为同名他人。非研究剔除 2 篇：Christoph Studer 名下 DATE 2025 高校芯片设计使能 position paper 一篇、Jean Anne Incorvia 名下 Nature Electronics 2023 概率比特评述性短文一篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–52 各批次）+ `data/graph.json` papers：DOI 集合 8,313、归一标题 8,372（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 98 篇，其中已有重复 21 篇（Yunhong Kim 的 VLSI/SSCL 2021 各一篇、Yunyi Gong 的 TMTT/IMS 2021 各一篇、Zheng Song 的 ASP-DAC 2021、Zixiang Wan 的 ISCAS/TCAS-I 2021 各一篇、Adam Izraelevitz 的 DAC 2022、Andrea Panigada 的 JSSC 2022、Andrei Ardelean 的 TED 2022、Babar Hussain 的 IEEE Sensors Journal 2022、Bart Thijssen 的 JSSC 2021 与 ESSCIRC 2022、Christoph Studer 的 ESSCIRC 2022、Chung-Wei Lin 的 DATE 2022、Dhruv Patel 的 CICC 2022、Fei Ding 的 TED 2022、Guanrong Hou 的 VLSI 2021 与 JSSC 2022、Jean Anne Incorvia 的 ICCAD 2022、Jiahui Yuan 的 TED 2022，均为其图内论文、DOI 已在图内；Yu-Wei Liu、Guanhua Wang 图内论文未被本次召回，见漏检披露）、同名/存疑剔除 21 篇、venue 误归剔除 1 篇、非研究剔除 2 篇、年份存疑剔除 0 篇，净增逐人合计 53 篇、唯一 DOI 53 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇，为 Dhruv Patel 的 JSSC 2023 与其图内 CICC 2022 同题期刊版（DOI 不同、venue 不同，属合法期刊扩展版，保留并在此披露）。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十二圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TWC 8、ISCAS 7、ESSCIRC 6、TSP 6、TCAS-I 4、ASP-DAC 3、DATE 3、TED 3、TVLSI 3、TCAS-II 2、VLSI 2、IEEE Sensors Journal 1、JSSC 1、TCOM 1、TITS 1、TNANO 1、TVT 1。
- 年份：2026 7、2025 11、2024 8、2023 10、2022 7、2021 10。
- topic：analog/mixed-signal 28、digital/EDA 11、transceiver/RF 9、power 2、device 2、VCO/oscillator 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，全部 200、无 429（其中 Andrei Ardelean 机构补召回 57 条、Bart Thijssen 364 条，其余满页 1000 条，见上）。第五十二圈未抓取的 7 位本批已全部补抓完成。
- 逐 DOI 复核：本批未做抽样复核；53 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义，LaTeX 片段按注册原样保留。
- 主查询精确匹配末位位置：Yu-Wei Liu 524、Yunhong Kim 37、Yunyi Gong 877、Zheng Song 996、Zixiang Wan 884、Adam Izraelevitz 6、Andrea Panigada 3、Andrei Ardelean 249、Babar Hussain 996、Bart Thijssen 1、Christoph Studer 630、Chung-Wei Lin 1000、Dhruv Patel 974、Fei Ding 998、Guanhua Wang 997、Guanrong Hou 2、Jean Anne Incorvia 869、Jiahui Yuan 986。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Chung-Wei Lin 1000、Fei Ding 998、Guanhua Wang 997、Babar Hussain 996、Zheng Song 996、Jiahui Yuan 986 截断风险最高（其净增均为下限口径）。Bart Thijssen、Guanrong Hou、Andrea Panigada、Adam Izraelevitz、Yunhong Kim 精确匹配靠前，召回较完整。另 Yu-Wei Liu 的图内 TED/EDL 2021、Guanhua Wang 的图内 TVLSI 2022 均未在本次 Crossref 返回的 venue 候选中出现，提示其召回亦非完备，净增为下限口径。
- 净增 0 的 11 位中，9 位为 venue 候选仅图内已有重复（Yunyi Gong、Zheng Song、Zixiang Wan、Adam Izraelevitz、Andrea Panigada、Andrei Ardelean、Bart Thijssen、Guanrong Hou，及 Yunhong Kim 为图内重复外另有存疑剔除 1 篇），Yu-Wei Liu 为 venue 候选 0 篇（图内论文未被召回）、Guanhua Wang 为 venue 候选均为同名他人（图内论文未被召回），均不代表无论文。
