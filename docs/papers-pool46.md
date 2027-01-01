# 芯谱论文覆盖第四十六圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool46.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool46-raw/`（不进公开仓）。

## 选人（续第四十五圈余量队列）

按第四十五圈文档「余量供下圈」队列续选，基线 HEAD 9fedbfd（Expand42）的 `data/graph.json`。复算口径：候选池为姓名未出现在 pool1–44 文档、且非第四十五圈已选 18 位与 deferred 17 位（第四十五圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,266 位）；按（last_year 升序、paper_count 升序、姓名升序）排序，复算前 40 位与第四十五圈保存的 queue_next 逐位一致，队列续排无跳变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 17 位，见「余量供下圈」）。由此取 18 位（均为 1 篇/2021）：Daniel Augusto Villamizar、Daniel Stanley、Erik Anderson、Fan Chen、Filip Maksimovic、Florian Glaser、Foad Arvani、Fred Buhler、Heechun Park、Hui Liu、Hyeongseok Kim、Hyunchul Chung、Jack W. Holloway、Jaeseok Jeon、John Kimionis、Jose Silva-Martinez、Jun Zhang、Kerim Kibaroglu。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Florian Glaser 的 ETH Zurich、Fred Buhler 的 University of Michigan、Jose Silva-Martinez 的 Texas A&M University 出自各自 bio；其余为合著簇机构（Daniel Augusto Villamizar→Stanford University，经 Boris Murmann；Daniel Stanley→Stanford University，经 Mark Horowitz 簇；Erik Anderson→University of California Berkeley，经 Vladimir Stojanovic；Fan Chen→Shanghai Jiao Tong University，经 Guohao Dai；Filip Maksimovic→University of California Berkeley，经 Ali M. Niknejad；Foad Arvani→University of Toronto，经 Anthony Chan Carusone；Heechun Park→Georgia Institute of Technology，经 Sung Kyu Lim；Hui Liu→KU Leuven，经 Georges Gielen；Hyeongseok Kim→University of Michigan，经 David D. Wentzloff；Hyunchul Chung 与 Kerim Kibaroglu→University of California San Diego，经 Gabriel Rebeiz；Jack W. Holloway→Massachusetts Institute of Technology，经 Ruonan Han；Jaeseok Jeon→University of California Berkeley，经 Tsu-Jae King Liu；John Kimionis→Georgia Institute of Technology，经 Manos M. Tentzeris；Jun Zhang→Guangdong University of Technology，经 Chunbing Guo）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Khawaja Qasim Maqbool、Lun Li、Martin Wagner、Nathan Narevsky、Nicholas Collins、Omar El-Aassar、Pourya Assem、Preetinder Garcha、Rajeev Dokania、Rasit O. Topaloglu、Sameed Hameed、Sandip Uprety、Satrajit Chatterjee、Shayan Shahramian、Shounak Dhar、Shun-Chi Chang、Sitao Huang、Soyeon Jeong、Sungjin Hong、Taehoon Jeong、Tianjun Zhang、Victoria Chen 等（以上 1 篇/2021）。本批 deferred 17 位（与本批已选者同簇）：Steven Herbst（1 篇/2021）、James B. Wieser、Majid Ahadi Dolatsara（2 篇/2021）、Austin Katzin、Chen Li、Chen Sun、Chong Zhang、Daniel Jeong、Haiwei Lu、Mark Wade（2 篇/2022）、Apostolos Georgiadis、Tsegereda K. Esatu（2 篇/2023）、Christine Weston、Daniel Lambalot、Hai Li、Spyridon Nektarios Daskalakis、Yiran Chen（2 篇/2025）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十五圈 deferred 17 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Daniel Augusto Villamizar | analog | Stanford University | 1 | 0 |
| Daniel Stanley | digital | Stanford University | 1 | 0 |
| Erik Anderson | serdes | University of California Berkeley | 1 | 0 |
| Fan Chen | device | Shanghai Jiao Tong University | 1 | 1 |
| Filip Maksimovic | rf/rfic | University of California Berkeley | 1 | 2 |
| Florian Glaser | analog/digital | ETH Zurich | 1 | 0 |
| Foad Arvani | analog | University of Toronto | 1 | 2 |
| Fred Buhler | rfic/trx | University of Michigan | 1 | 1 |
| Heechun Park | digital | Georgia Institute of Technology | 1 | 17 |
| Hui Liu | adc/analog | KU Leuven | 1 | 0 |
| Hyeongseok Kim | trx | University of Michigan | 1 | 0 |
| Hyunchul Chung | rf | University of California San Diego | 1 | 2 |
| Jack W. Holloway | rf/rfic | Massachusetts Institute of Technology | 1 | 0 |
| Jaeseok Jeon | device | University of California Berkeley | 1 | 0 |
| John Kimionis | rf | Georgia Institute of Technology | 1 | 1 |
| Jose Silva-Martinez | adc/analog | Texas A&M University | 1 | 8 |
| Jun Zhang | rf/rfic | Guangdong University of Technology | 1 | 5 |
| Kerim Kibaroglu | rf | University of California San Diego | 1 | 1 |

合计净增 **39 篇**（唯一 DOI；逐人合计 40 篇，批内合著重复 1 篇——Hyunchul Chung 与 Kerim Kibaroglu 合著的 IMS 2021 相控阵论文）。其中 Heechun Park 一人 17 篇（UNIST/Kookmin University 物理设计 EDA 簇，见消歧），占本批 44%。净增 0 的 8 位（Daniel Augusto Villamizar、Daniel Stanley、Erik Anderson、Florian Glaser、Hui Liu、Hyeongseok Kim、Jack W. Holloway、Jaeseok Jeon）不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），未触发 429 硬停。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 2 位（Foad Arvani 的 University of Toronto 573 条、Kerim Kibaroglu 的 University of California San Diego 698 条，其净增为下限口径）；其余 16 位机构补召回均返回满页 1000 条。18 位主查询均满页 1000 条。
- venue 口径同第四十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十五圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 2 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 40 篇（逐人计）构成：Heechun Park 17 篇为 Ulsan National Institute of Science and Technology（UNIST）/Kookmin University/Seoul National University 物理设计 EDA 簇（与 Georgia Institute of Technology 锚不一致，系其回韩国任教后产出），ORCID 0000-0003-2796-518X 在有 ORCID 的篇目一致，合著 Taewhan Kim 反复出现，方向为 3D IC 布局布线与标准单元生成，整簇保留；Jose Silva-Martinez 8 篇全部署名 Texas A&M University（Crossref 把 & 编码为实体致机构正则未命中，人工核署名无疑），ORCID 0000-0002-7960-0177 在有 ORCID 的篇目一致，合著 Tanwei Yan/Junning Jiang/Dadian Zhou/Aydin Ilker Karsilayan 在图内合著圈；Jun Zhang 5 篇为 Guangdong University of Technology 天线/RFID 传感器簇，ORCID 0000-0002-6025-9909 一致，其中 TAP 2022 一篇合著图内合著者 Zhuozhu Chen；Filip Maksimovic 2 篇署名 Inria（Paris）mote-on-chip 簇，ORCID 0000-0002-2099-9208 一致、合著 Kristofer Pister/Thomas Watteyne，与图内 Berkeley/Niknejad 低功耗 RF 作者同名且方向连续，整簇保留；Foad Arvani 2 篇署名 University of Toronto、ORCID 0000-0002-5395-4524 与图内论文一致，合著 Tony Chan Carusone（即 Anthony Chan Carusone）；Hyunchul Chung 2 篇中 TAP 2025 署名 Extreme Waves Inc.（San Diego）、ORCID 0000-0003-3839-2559 与图内 TMTT 2021 一致且合著 Qian Ma/Gabriel M. Rebeiz，IMS 2021 合著 Qian Ma/Gabriel Rebeiz 在图内合著圈；Fan Chen 1 篇 DATE 2021 合著 Hai Li/Yiran Chen 在图内合著圈；Fred Buhler 1 篇 CICC 2023 署名 Movellus Inc. 的 die-to-die 信号论文，与 Michigan/Flynn 毫米波博士同名且时钟方向连续，保留；John Kimionis 1 篇 TWC 2026 署名 Nokia Bell Labs 的 backscatter 定位论文，ORCID 0000-0001-5585-9160 与图内 Nature Electronics 2021 一致；Kerim Kibaroglu 1 篇 IMS 2021 合著 Yusheng Yin/Berktug Ustundag/Mustafa Sayginer/Gabriel Rebeiz 在图内合著圈。
- 同名/存疑剔除 20 篇：Jun Zhang 名下 15 篇——同校 Guangdong University of Technology 无线通信方向的 Jun Zhang 2 篇（TWC 2022 两篇，ORCID 0000-0002-9647-0941，与天线/RFID 簇 ORCID 不同，系同校同名不同人）；Southeast University 超表面 2 篇（TAP 2024/2026）、Central South University 视频编码 TCAS-I 2025、Nanjing University of Posts and Telecommunications 移动通信 TVT 2023、Shanghai Jiao Tong University 电力电子 TPEL 2025 两篇、Hong Kong University of Science and Technology 通信 TWC 2024/TMC 2024、Beijing Institute of Technology 智能交通 TITS 2022、Hubei University of Economics 运动传感 IEEE Sensors Journal 2022、Hanyang University 推荐系统 TKDE 2023、无署名输电线识别 IEEE Sensors Journal 2021 与 TSE 2021 书评条目各 1 篇，均与图内天线作者无关。Fan Chen 名下 2 篇（Indiana University Bloomington 量子神经网络 DAC 2024、HVDC 故障限流器 TIE 2021）；Hui Liu 名下 2 篇（形状记忆合金执行器 TMECH 2021、Central South University 风速传感 IEEE Sensors Journal 2026，与 KU Leuven ADC 作者无关）；Hyeongseok Kim 名下 1 篇（Nature Electronics 2023 柔性电子，与 Michigan 收发机作者无关）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 非研究剔除 2 篇：Fred Buhler 的 JSSC 2021 Erratum 条目（更正条目，合著圈本身无疑）；Jose Silva-Martinez 的 TCAS-II 2021「Recent Advances on Linear Low-Dropout Regulators」（综述条目）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–45 各批次）+ `data/graph.json` papers：DOI 集合 8,045、归一标题 8,104（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 75 篇，其中已有重复 13 篇（Daniel Augusto Villamizar 的 TCAS-I 2021、Filip Maksimovic 的 TMTT 2021、Florian Glaser 的 TPDS 2021、Foad Arvani 的 TCAS-II 2021、Fred Buhler 的 JSSC 2021、Heechun Park 的 TVLSI 2021、Hyeongseok Kim 的 ISSCC 2021、Hyunchul Chung 的 TMTT 2021、Jack W. Holloway 的 ISSCC 2021、Jaeseok Jeon 的 EDL 2021、John Kimionis 的 Nature Electronics 2021、Jose Silva-Martinez 的 RFIC 2021、Kerim Kibaroglu 的 TMTT 2021，均为其图内论文、DOI 已在图内）、同名/存疑剔除 20 篇、venue 误归剔除 0 篇、非研究剔除 2 篇、年份存疑剔除 0 篇，净增逐人合计 40 篇、唯一 DOI 39 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版与同题材系列（如 Heechun Park 的 DTOC DATE 2023 与 DTOC-P TCAD 2024；Jun Zhang 的裂纹监测 TAP 2022/IEEE Sensors Journal 2023/TIE 2024 系列），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第四十五圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：DATE 6、TCAS-I 6、ASP-DAC 4、TAP 3、TCAD 3、TVLSI 3、CICC 2、DAC 2、IEEE Sensors Journal 2、IEDM 1、IMS 1、ISCAS 1、JSSC 1、TCAS-II 1、TIE 1、TIFS 1、TWC 1。
- 年份：2026 14、2025 8、2024 4、2023 5、2022 5、2021 3。
- topic：digital/EDA 14、analog/mixed-signal 7、transceiver/RF 5、sensor/reference 4、ADC/DAC 3、power 2、PLL 2、wireline/optical 1、VCO/oscillator 1。

## 复核与漏检披露

- **无 429**：36 槽位共 36 次请求（36 个 200；其中 2 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；39 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Daniel Augusto Villamizar 21、Daniel Stanley 114、Erik Anderson 268、Fan Chen 978、Filip Maksimovic 91、Florian Glaser 917、Foad Arvani 3、Fred Buhler 53、Heechun Park 68、Hui Liu 997、Hyeongseok Kim 307、Hyunchul Chung 494、Jack W. Holloway 204、Jaeseok Jeon 150、John Kimionis 6、Jose Silva-Martinez 712、Jun Zhang 1000、Kerim Kibaroglu 6。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jun Zhang 末位 1000、Hui Liu 997、Fan Chen 978、Florian Glaser 917、Jose Silva-Martinez 712 截断风险最高（其净增均为下限口径）。Foad Arvani、John Kimionis、Kerim Kibaroglu、Daniel Augusto Villamizar、Fred Buhler、Heechun Park、Filip Maksimovic 精确匹配靠前，召回较完整。
- 净增 0 的 8 位中，Daniel Augusto Villamizar、Florian Glaser、Jack W. Holloway、Jaeseok Jeon 为 venue 候选仅图内已有重复，Daniel Stanley、Erik Anderson 为产出 venue 不在口径内（精确匹配的 venue 外条目分别为 4、85 条，多为同名他人或口径外 venue），Hui Liu、Hyeongseok Kim 为 venue 候选均为同名他人（venue 外条目分别为 601、68 条），均不代表无论文。
