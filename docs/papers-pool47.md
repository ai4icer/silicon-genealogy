# 芯谱论文覆盖第四十七圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool47.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool47-raw/`（不进公开仓）。

## 选人（续第四十六圈余量队列）

按第四十六圈文档「余量供下圈」队列续选，基线 HEAD 3952cd2（Expand43）的 `data/graph.json`。复算口径：候选池为姓名未出现在 pool1–44 文档、且非第四十五/四十六圈已选各 18 位与 deferred 17/17 位（第四十五/四十六圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,267 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第四十六圈保存的 queue_next 基本一致，唯一差异为 Preethi Padmanabhan（1 篇/2021，serdes）新入队并排在 Preetinder Garcha 之前——其简介应为 Expand43 批次补入后新满足候选条件，故本批取其入选、原队列末位 Sungjin Hong 顺延至余量队列首位，在此披露。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 15 位，见「余量供下圈」；其中队列前列的 Satrajit Chatterjee 因与本批已选者同簇被 deferred）。由此取 18 位（均为 1 篇/2021）：Khawaja Qasim Maqbool、Lun Li、Martin Wagner、Nathan Narevsky、Nicholas Collins、Omar El-Aassar、Pourya Assem、Preethi Padmanabhan、Preetinder Garcha、Rajeev Dokania、Rasit O. Topaloglu、Sameed Hameed、Sandip Uprety、Shayan Shahramian、Shounak Dhar、Shun-Chi Chang、Sitao Huang、Soyeon Jeong。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Nicholas Collins 的 University of Michigan、Omar El-Aassar 的 University of California San Diego、Sameed Hameed 的 University of California Los Angeles、Shun-Chi Chang 的 National Taiwan University 出自各自 bio；其余为合著簇机构（Khawaja Qasim Maqbool→The Hong Kong University of Science and Technology，经 C. Patrick Yue；Lun Li→ShanghaiTech University，经 Xufeng Kou；Martin Wagner→KU Leuven，经 Patrick Reynaert；Nathan Narevsky 与 Pourya Assem→University of California Berkeley，分别经 Elad Alon/Borivoje Nikolic 与 Robert Pilawa-Podgurski；Preethi Padmanabhan→Ecole Polytechnique Federale de Lausanne，经 Edoardo Charbon 的 SPAD 簇；Preetinder Garcha→Massachusetts Institute of Technology，经 Anantha P. Chandrakasan；Rajeev Dokania→Intel Corporation，经 Priya Wali；Rasit O. Topaloglu→IBM Research，图内 DATE 2021 合著簇的 EDA 方向机构锚；Sandip Uprety→University of Texas at Dallas，经 Hoi Lee；Shayan Shahramian→University of Toronto，经 Anthony Chan Carusone；Shounak Dhar→University of Texas at Austin，经 David Z. Pan；Sitao Huang→Hewlett Packard Labs，经 Paolo Faraboschi/Can Li 簇；Soyeon Jeong→Georgia Institute of Technology，经 Manos M. Tentzeris）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Sungjin Hong、Taehoon Jeong、Tianjun Zhang、Victoria Chen、Wanyeong Jung、Xin Zheng、Xu Zhang、Xuanke He、Yao Shi、Yarui Peng、Zhe Hua、Zhouchangwan Yu（以上 1 篇/2021），其后 Abbas Rahimi、Abdullah Abdulslam、Abdullah Alghaihab、Abdurrahman H. Aljuhani、Abraham Akinin、Ahmed Elnaqib、Ahmed Hamza、Ajmal Vadakkan Kayyil、Anand Kannan、André Bourdoux 等（2 篇/2021）。本批 deferred 15 位（与本批已选者同簇）：Satrajit Chatterjee、Yukio Miyasaka（1 篇/2021）、Jie-Hong R. Jiang（2 篇/2021）、Nathan E. Roberts、Richard K. Sawyer、Sergio Bampi、Wen-Mei W. Hwu、Wuxi Li（2 篇/2022）、Rehan Azmat（2 篇/2024）、Ming Yang、Srinath Ramaswamy、Stephen Kim、Wei Zeng（2 篇/2025）、Alan Mishchenko、Mingfei Yu（2 篇/2026）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十六圈 deferred 17 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Khawaja Qasim Maqbool | serdes | The Hong Kong University of Science and Technology | 1 | 0 |
| Lun Li | digital/eda | ShanghaiTech University | 1 | 0 |
| Martin Wagner | serdes | KU Leuven | 1 | 0 |
| Nathan Narevsky | pll | University of California Berkeley | 1 | 0 |
| Nicholas Collins | analog | University of Michigan | 1 | 0 |
| Omar El-Aassar | rfic/trx | University of California San Diego | 1 | 0 |
| Pourya Assem | power | University of California Berkeley | 1 | 0 |
| Preethi Padmanabhan | serdes | Ecole Polytechnique Federale de Lausanne | 1 | 0 |
| Preetinder Garcha | analog | Massachusetts Institute of Technology | 1 | 0 |
| Rajeev Dokania | trx | Intel Corporation | 1 | 0 |
| Rasit O. Topaloglu | eda | IBM Research | 1 | 4 |
| Sameed Hameed | rfic/trx | University of California Los Angeles | 1 | 0 |
| Sandip Uprety | power | University of Texas at Dallas | 1 | 0 |
| Shayan Shahramian | serdes | University of Toronto | 1 | 0 |
| Shounak Dhar | eda | University of Texas at Austin | 1 | 0 |
| Shun-Chi Chang | analog/serdes | National Taiwan University | 1 | 0 |
| Sitao Huang | eda | Hewlett Packard Labs | 1 | 9 |
| Soyeon Jeong | rf | Georgia Institute of Technology | 1 | 0 |

合计净增 **13 篇**（唯一 DOI，逐人合计亦 13 篇，批内无合著重复）。净增全部来自 Rasit O. Topaloglu（4 篇）与 Sitao Huang（9 篇）；其余 16 位净增 0，不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 37 次请求（35 个 200、2 个 500、0 个 429），未触发 429 硬停。其中 Sitao Huang 的机构补召回槽位两次返回 500（首次与间隔后重试各一次），该槽位无数据，其净增为下限口径；其余 35 槽位均 200。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 4 位（Preethi Padmanabhan 的 Ecole Polytechnique Federale de Lausanne 124 条、Preetinder Garcha 的 Massachusetts Institute of Technology 46 条、Rajeev Dokania 的 Intel Corporation 69 条、Rasit O. Topaloglu 的 IBM Research 190 条，其净增为下限口径）；主查询返回条数偏少者 1 位（Preetinder Garcha 438 条）；其余主查询与机构补召回均返回满页 1000 条。
- venue 口径同第四十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十六圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认，如 Rasit O. Topaloglu 的 Crossref 署名 Rasit Onur Topaloglu 亦计精确匹配），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 0 篇；Rasit O. Topaloglu 的 ICCAD 2022「Quantum Machine Learning for Material Synthesis and Hardware Security (Invited Paper)」为会议 proceedings 论文、非主题演讲条目，保留并在此披露）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 13 篇构成：Sitao Huang 9 篇为 University of California, Irvine / University of Illinois Urbana-Champaign 边缘 AI 加速器簇（与 Hewlett Packard Labs 锚不一致，系其转入高校后产出），ORCID 0000-0001-7669-1467 在有 ORCID 的篇目一致，合著 Yifan Zhang/Hongzheng Tian/Junyao Wang/Mohsen Imani 反复出现；其中 Nature Electronics 2026 一篇合著图内合著者 Can Li（HPE 时期合著圈桥梁，其 ORCID 0009-0002-3157-4819 与上簇不同、按合著圈保留），DAC 2023 的 PyAIE 一篇无署名、合著 Hongzheng Tian 与 ICCAD 2024 篇目同簇，DAC 2025 的 SSDTrain 一篇署名 University of Illinois Urbana-Champaign 且合著 Wen-Mei W. Hwu，整簇保留。Rasit O. Topaloglu 4 篇中 3 篇署名 IBM（ASP-DAC 2021、DATE 2022、ICCAD 2022），DATE 2025 一篇署名 Adeia Inc. 且合著 Azadeh Davoodi（与 ASP-DAC 2021 及图内 DATE 2021 合著圈一致），整簇保留。
- 同名/存疑剔除 7 篇，全部为 Lun Li 名下：Institute of Information Engineering, Chinese Academy of Sciences 网络安全/大模型溯源方向 4 篇（TCOM 2024 两篇、TPDS 2023、TSE 2026，ORCID 0000-0002-6700-7835 在有 ORCID 的篇目一致）、State Key Laboratory of Mobile Network and Mobile Multimedia 无线通信方向 2 篇（TVT 2024、TWC 2026，ORCID 0000-0002-2234-9401 一致）、Henan University 碳化硅开关 JEDS 2026 一篇，均与图内 ShanghaiTech University 自旋电子器件作者无关。venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–46 各批次）+ `data/graph.json` papers：DOI 集合 8,084、归一标题 8,143（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 35 篇，其中已有重复 15 篇（Khawaja Qasim Maqbool 的 TCAS-I 2021、Lun Li 的 IEDM 2021、Martin Wagner 的 ESSCIRC 2021、Nathan Narevsky 的 DAC 2021、Omar El-Aassar 的 JSSC 2021、Pourya Assem 的 CICC 2021、Preethi Padmanabhan 的 ISSCC 2021、Preetinder Garcha 的 ISSCC 2021、Rajeev Dokania 的 VLSI 2021、Sameed Hameed 的 JSSC 2021、Sandip Uprety 的 JSSC 2021、Shayan Shahramian 的 ISCAS 2021、Shounak Dhar 的 TCAD 2021、Shun-Chi Chang 的 TCAS-II 2021、Soyeon Jeong 的 IMS 2021，均为其图内论文、DOI 已在图内）、同名/存疑剔除 7 篇、venue 误归剔除 0 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增逐人合计 13 篇、唯一 DOI 13 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订（EDA 类标题多落 analog/mixed-signal 兜底类），合并时可人工校订。
- 未用 Magpie：选人按第四十六圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：DAC 5、DATE 3、ICCAD 2、ASP-DAC 1、Nature Electronics 1、TCAD 1。
- 年份：2026 3、2025 2、2024 2、2023 3、2022 2、2021 1。
- topic：analog/mixed-signal 8、digital/EDA 5。

## 复核与漏检披露

- **无 429**：36 槽位共 37 次请求（35 个 200、Sitao Huang 机构补召回槽位 2 个 500；其中 4 位机构补召回与 1 位主查询返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；13 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Khawaja Qasim Maqbool 782、Lun Li 836、Martin Wagner 651、Nathan Narevsky 1、Nicholas Collins 164、Omar El-Aassar 11、Pourya Assem 1、Preethi Padmanabhan 21、Preetinder Garcha 7、Rajeev Dokania 234、Rasit O. Topaloglu 253、Sameed Hameed 11、Sandip Uprety 1、Shayan Shahramian 1、Shounak Dhar 64、Shun-Chi Chang 2、Sitao Huang 232、Soyeon Jeong 990。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Soyeon Jeong 末位 990、Lun Li 836、Khawaja Qasim Maqbool 782、Martin Wagner 651 截断风险最高（其净增均为下限口径）。Nathan Narevsky、Pourya Assem、Sandip Uprety、Shayan Shahramian、Shun-Chi Chang、Preetinder Garcha、Omar El-Aassar、Sameed Hameed、Preethi Padmanabhan 精确匹配靠前，召回较完整。另 Rasit O. Topaloglu 的图内 DATE 2021 论文未在本次 Crossref 返回中出现（其 4 篇 venue 候选均为净增、无重复命中），提示其召回亦非完备，净增为下限口径。
- 净增 0 的 16 位中，14 位为 venue 候选仅图内已有重复（Khawaja Qasim Maqbool、Martin Wagner、Nathan Narevsky、Omar El-Aassar、Pourya Assem、Preethi Padmanabhan、Preetinder Garcha、Rajeev Dokania、Sameed Hameed、Sandip Uprety、Shayan Shahramian、Shounak Dhar、Shun-Chi Chang、Soyeon Jeong），Lun Li 为 venue 候选除图内重复外均为同名他人，Nicholas Collins 为产出 venue 不在口径内（精确匹配的 venue 外条目 36 条，多为同名他人），均不代表无论文。
