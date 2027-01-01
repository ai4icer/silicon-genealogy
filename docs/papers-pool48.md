# 芯谱论文覆盖第四十八圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool48.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool48-raw/`（不进公开仓）。

## 选人（续第四十七圈余量队列）

按第四十七圈文档「余量供下圈」队列续选，基线 HEAD 0fdb90d（Expand44）的 `data/graph.json`。复算口径同第四十七圈平移一圈：候选池为姓名未出现在 pool1–45 文档、且非第四十六/四十七圈已选各 18 位与 deferred 17/15 位（第四十六/四十七圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,258 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第四十七圈保存的 queue_next 基本一致，差异两处，在此披露：Taehwan Kim（1 篇/2021，serdes）新入队并排在 Taehoon Jeong 与 Tianjun Zhang 之间，其简介应为 Expand44 批次补入后新满足候选条件，故本批取其入选；Berktug Ustundag（2 篇/2021）新入余量队列（排 Benjamin L. Dobbins 之后）。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 16 位，见「余量供下圈」；其中队列前列的 Abdullah Alghaihab 因与本批已选 Yao Shi 同簇被 deferred）。由此取 18 位（前 13 位 1 篇/2021、后 5 位 2 篇/2021）：Sungjin Hong、Taehoon Jeong、Taehwan Kim、Tianjun Zhang、Victoria Chen、Wanyeong Jung、Xin Zheng、Xu Zhang、Xuanke He、Yao Shi、Yarui Peng、Zhe Hua、Zhouchangwan Yu、Abbas Rahimi、Abdullah Abdulslam、Abdurrahman H. Aljuhani、Abraham Akinin、Ahmed Elnaqib。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Abdurrahman H. Aljuhani 的 University of California San Diego 出自其 bio；其余为合著簇机构（Sungjin Hong→University of Texas at Austin，经 Nan Sun；Taehoon Jeong 与 Wanyeong Jung→Massachusetts Institute of Technology，经 Anantha P. Chandrakasan；Taehwan Kim→Seoul National University，经 Taewhan Kim；Tianjun Zhang 与 Yao Shi→University of Michigan，分别经 David T. Blaauw/Reetuparna Das 簇与 David D Wentzloff；Victoria Chen→Stanford University，经 Eric Pop；Xin Zheng 与 Zhouchangwan Yu→Stanford University，经 H.-S. Philip Wong；Xu Zhang→University of Electronic Science and Technology of China，经 Kai Kang；Xuanke He→Georgia Institute of Technology，经 Manos M. Tentzeris；Yarui Peng→University of Arkansas，经其 2.5D 封装簇署名；Zhe Hua→University of Texas at Dallas，经 Hoi Lee；Abbas Rahimi→ETH Zurich，经 Luca Benini 的超维计算簇；Abdullah Abdulslam 与 Abraham Akinin→University of California San Diego，分别经 Patrick P. Mercier 与 Gert Cauwenberghs/Patrick P. Mercier；Ahmed Elnaqib→University of Bologna，经 Davide Rossi）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Ahmed Hamza、Ajmal Vadakkan Kayyil、Anand Kannan、André Bourdoux、Arash Hejazi、Benjamin L. Dobbins、Berktug Ustundag、Bilal Chehab、Byeong-Gi Jang、ByeongGi Jang、Chen Cai、Darren Abramson、Dimitri Galayko、Dongyang Jiang、Doyoung Jang、Enrico Monaco、François Gagnon、Frederic Nabki、Fu-Kang Wang、Guoxiang Han、Han-Wen Hu 等（均为 2 篇/2021）。本批 deferred 16 位（与本批已选者同簇，均为 2 篇）：Abdullah Alghaihab、Arun Subramaniyan、Binh Q. Le、Geethan Karunaratne、Hiren D. Thacker、Jeremy M. Ford、Jiajia Wu、Kirstin Schauble、Mark Nelson、Reetuparna Das、Satish Narayanasamy、Tony F. Wu（2021）、Ryan W. Grady（2023）、Manuel Le Gallo、Sam Vaziri、Çağıl Köroğlu（2024）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十七圈 deferred 15 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sungjin Hong | adc | University of Texas at Austin | 1 | 0 |
| Taehoon Jeong | analog | Massachusetts Institute of Technology | 1 | 0 |
| Taehwan Kim | serdes | Seoul National University | 1 | 0 |
| Tianjun Zhang | digital/eda | University of Michigan | 1 | 0 |
| Victoria Chen | device | Stanford University | 1 | 0 |
| Wanyeong Jung | analog | Massachusetts Institute of Technology | 1 | 27 |
| Xin Zheng | device | Stanford University | 1 | 0 |
| Xu Zhang | device | University of Electronic Science and Technology of China | 1 | 1 |
| Xuanke He | rf | Georgia Institute of Technology | 1 | 0 |
| Yao Shi | trx | University of Michigan | 1 | 0 |
| Yarui Peng | digital | University of Arkansas | 1 | 2 |
| Zhe Hua | power | University of Texas at Dallas | 1 | 0 |
| Zhouchangwan Yu | device | Stanford University | 1 | 1 |
| Abbas Rahimi | analog/digital/eda | ETH Zurich | 2 | 2 |
| Abdullah Abdulslam | power | University of California San Diego | 2 | 0 |
| Abdurrahman H. Aljuhani | rfic/trx | University of California San Diego | 2 | 0 |
| Abraham Akinin | serdes | University of California San Diego | 2 | 3 |
| Ahmed Elnaqib | power/rf/rfic | University of Bologna | 2 | 1 |

合计净增 **37 篇**（唯一 DOI，逐人合计亦 37 篇，批内无合著重复）。净增主要来自 Wanyeong Jung（27 篇）；其余净增 0 的 11 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），未触发 429 硬停。其中机构补召回返回条数偏少者 1 位（Abbas Rahimi 的 ETH Zurich 99 条，其净增为下限口径）；其余 35 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第四十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十七圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 37 篇构成：Wanyeong Jung 27 篇为 KAIST 簇（与 MIT 锚不一致，系其转入 KAIST 任教后产出），ORCID 0000-0002-5671-1341 在有 ORCID 的篇目一致，合著 Kyounghun Kang/Changjoo Park/Minkyu Yang/Jooeun Kim 等反复出现；其 KAIST SEED Lab 主页（seed.kaist.ac.kr/people/professor）载明其 2017–2019 年在 MIT Microsystems Technology Laboratories 任博士后、现为 KAIST 教师，与图内 MIT JSSC 2021 作者为同一人，整簇保留。Xu Zhang 1 篇为 IMS 2022，与图内合著圈 Chenxi Zhao/Huihua Liu/Yiming Yu/Yunqiu Wu/Kai Kang 全重合。Yarui Peng 2 篇署名 University of Arkansas、ORCID 0000-0002-8550-2063 两篇一致。Zhouchangwan Yu 1 篇为 EDL 2022 铁电 HfZrO，合著 S. Simon Wong/Paul C. McIntyre 为其图内 EDL 2021 RRAM 的 Stanford 簇，姓名罕见，保留。Abbas Rahimi 2 篇署名 IBM Research Zurich 且合著 Luca Benini/Michael Hersche 等图内合著者。Abraham Akinin 3 篇署名 Lawrence Livermore National Laboratory 且合著 Jiajia Wu/Patrick P. Mercier/Gert Cauwenberghs 图内合著圈。Ahmed Elnaqib 1 篇无署名、合著 Pierpaolo Palestri/Davide Rossi 图内合著圈。
- 同名/存疑剔除 50 篇：Taehwan Kim 名下 25 篇（Korea University 的 Jongsun Park MRAM 簇、Korea University 的 Chulwoo Kim PAM 收发机簇（ORCID 0009-0001-2072-2989 一致）、Intel 硅光簇（ORCID 0000-0003-1015-8752 一致）、KAIST 的 Lee-Sup Kim 簇、Virginia Tech 计算机系 TPDS 2026、Samsung Electronics TAES 2022，均与图内 Seoul National University 作者无关）；Xu Zhang 名下 18 篇（Fudan University 电磁散射簇（ORCID 0000-0003-1407-4118）、电机驱动簇（ORCID 0000-0001-5638-905X）、Wuhan University 遥感 TGRS、University of Science and Technology of China 室内定位 Sensors 2022、Southern University of Science and Technology EMG Sensors 2026、TED 2021 电子注波管一篇，及同校不同人：University of Electronic Science and Technology of China 自动化学院无损检测 TII 3 篇（ORCID 0000-0003-4834-4163），机构锚命中但学院/方向/ORCID 均与图内射频作者无关，一并剔除）；Tianjun Zhang 名下 3 篇（Tongji University/Shanghai Jiao Tong University 的 SLAM/三维视觉方向）；Xin Zheng 名下 3 篇（Fuzhou University 微电网 TSG 2024、Lanzhou University 多机械臂 TMECH 2025，及与 Ilia Valov 合著的 Nature Electronics 2026 光子忆阻网络一篇无署名、无合著圈证据，存疑剔除）；Yao Shi 名下 1 篇（TVT 2021 D2D HetNets 无线资源分配）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–47 各批次）+ `data/graph.json` papers：DOI 集合 8,097、归一标题 8,156（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 105 篇，其中已有重复 18 篇（Sungjin Hong 的 TCAS-I 2021、Taehoon Jeong 的 JSSC 2021、Taehwan Kim 的 TVLSI 2021、Wanyeong Jung 的 JSSC 2021、Xu Zhang 的 TMTT 2021、Xuanke He 的 IMS 2021、Zhe Hua 的 JSSC 2021、Zhouchangwan Yu 的 EDL 2021、Abbas Rahimi 的 TCAS-I/TCAS-II 2021 各一篇、Abdullah Abdulslam 的 CICC/ISSCC 2021 各一篇、Abdurrahman H. Aljuhani 的 TMTT 2021 两篇、Abraham Akinin 的 ISSCC/JSSC 2021 各一篇、Ahmed Elnaqib 的 TCAS-II/TVLSI 2021 各一篇，均为其图内论文、DOI 已在图内）、同名/存疑剔除 50 篇、venue 误归剔除 0 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增逐人合计 37 篇、唯一 DOI 37 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第四十七圈余量队列确定性续排，事实逐篇核 Crossref 原始响应（Wanyeong Jung 轨迹另核其 KAIST 实验室主页），模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 6、TPEL 6、A-SSCC 4、DAC 3、DATE 2、JSSC 2、OJ-SSCS 2、SSCL 2、TBioCAS 2、TVLSI 2、EDL 1、ESSCIRC 1、ICCAD 1、IMS 1、TCAS-II 1、VLSI 1。
- 年份：2026 7、2025 3、2024 12、2023 8、2022 3、2021 4。
- topic：power 12、digital/EDA 9、sensor/reference 5、analog/mixed-signal 4、transceiver/RF 3、ADC/DAC 2、device 2。

## 复核与漏检披露

- **无 429**：36 槽位共 36 次请求（36 个 200；其中 Abbas Rahimi 机构补召回 99 条，其余满页 1000 条，见上）。
- 逐 DOI 复核：本批未做抽样复核；37 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Sungjin Hong 895、Taehoon Jeong 89、Taehwan Kim 776、Tianjun Zhang 944、Victoria Chen 210、Wanyeong Jung 35、Xin Zheng 986、Xu Zhang 991、Xuanke He 60、Yao Shi 990、Yarui Peng 199、Zhe Hua 676、Zhouchangwan Yu 7、Abbas Rahimi 982、Abdullah Abdulslam 3、Abdurrahman H. Aljuhani 2、Abraham Akinin 46、Ahmed Elnaqib 3。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Xu Zhang 末位 991、Yao Shi 990、Xin Zheng 986、Abbas Rahimi 982、Tianjun Zhang 944、Sungjin Hong 895 截断风险最高（其净增均为下限口径）。Abdurrahman H. Aljuhani、Abdullah Abdulslam、Ahmed Elnaqib、Zhouchangwan Yu、Wanyeong Jung、Abraham Akinin、Xuanke He、Taehoon Jeong 精确匹配靠前，召回较完整。另 Tianjun Zhang 的图内 JSSC 2021、Victoria Chen 的图内 Nature Electronics 2021、Xin Zheng 的图内 TED 2021、Yao Shi 的图内 JSSC 2021、Yarui Peng 的图内 VLSI 2021 均未在本次 Crossref 返回中出现（Victoria Chen 本批 venue 候选为 0），提示其召回亦非完备，净增为下限口径。
- 净增 0 的 11 位中，6 位为 venue 候选仅图内已有重复（Sungjin Hong、Taehoon Jeong、Xuanke He、Zhe Hua、Abdullah Abdulslam、Abdurrahman H. Aljuhani），Taehwan Kim 为 venue 候选除图内重复外均为同名他人，Tianjun Zhang、Xin Zheng、Yao Shi 为 venue 候选均为同名/存疑他人（且图内论文未被召回），Victoria Chen 为 venue 候选 0（图内论文未被召回），均不代表无论文。
