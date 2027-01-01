# 芯谱论文覆盖第五十圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool50.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 私有工作目录 的 `pool50-raw/`（不进公开仓）。

## 选人（续第四十九圈余量队列）

按第四十九圈文档「余量供下圈」队列续选，基线 HEAD 22773c4（Expand46）的 `data/graph.json`。复算口径同第四十九圈平移一圈：候选池为姓名未出现在 pool1–47 文档、且非第四十八/四十九圈已选各 18 位与 deferred 16/21 位（第四十八/四十九圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,196 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第四十九圈保存的 queue_next 基本一致，差异在此披露：Youssef Tawk（1 篇/2021）、Jangwon Suh（2 篇/2021）新插入队列前列、Pierpaolo Palestri（2 篇/2021）插入余量队列 Philipp Schönle 之后，三人此前无简介/领域标签、Expand46 补齐后本圈入队（已核对 Expand45 基线 graph）；其余队列顺序不变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 14 位，见「余量供下圈」）。由此取 18 位（Youssef Tawk 为 1 篇/2021，其余均为 2 篇/2021）：Youssef Tawk、Iris Hui-Ru Jiang、Jangwon Suh、Jesus Maldonado、Jingcheng Wang、Juergen Hasch、Junghwan Yoo、Jungwoo Kim、Keiichi Motoi、Keisuke Ueda、Kuan-Chang Chen、Kunhee Cho、Liang Ying、Licheng Sun、Likai Chai、Maciej Kucharski、Manuele Rusci、Massimo Poncino。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Juergen Hasch 的 Robert Bosch GmbH 与 Kunhee Cho 的 Kyungpook National University（其 bio 载现 Sungkyunkwan University、曾任 Kyungpook）出自其 bio；其余为合著簇机构（Youssef Tawk→American University of Beirut，经 Joseph Costantine；Jangwon Suh→Sogang University，经 Wanyeong Jung；Jesus Maldonado→Princeton University，经 Kaushik Sengupta；Jingcheng Wang→University of Michigan，经 David T. Blaauw；Junghwan Yoo→Korea University，经 Jae-Sung Rieh；Jungwoo Kim→Korea Advanced Institute of Science and Technology，经 Jaehyuk Choi，其图内 VLSI 2021 实际署名 Samsung Electronics；Keiichi Motoi→Tokyo Institute of Technology，经 Kenichi Okada/Atsushi Shirane 簇，其图内两篇实际署名 NEC Corporation；Keisuke Ueda→imec，经 Yao-Hong Liu/Christian Bachmann 簇，其本批净增篇实际署名 Renesas Electronics；Kuan-Chang Chen→California Institute of Technology，经 Azita Emami；Liang Ying→University of Macau，经 Guoxing Wang；Licheng Sun→Xidian University，经 Yintang Yang；Likai Chai→Intel Corporation，经 Brent R. Carlton/Stefano Pellerano；Maciej Kucharski→IHP，经 Dietmar Kissinger/Herman Jalli Ng；Manuele Rusci→University of Bologna，经 Luca Benini 簇；Massimo Poncino→Politecnico di Torino，经 Enrico Macii/Luca Benini 簇）。Iris Hui-Ru Jiang 的机构补召回锚原取 National Yang Ming Chiao Tung University，但其候选篇目署名均为 National Taiwan University 且 ORCID 与图内论文一致（见方法），锚以实际署名 National Taiwan University 为准更正，补召回查询串为原锚、召回完整性按此披露。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Ming-Han Chou、Mohamed Atef Shehata、Nikhil Chawla、Parikha Mehrotra、Pasquale Davide Schiavone、Pengfei Zuo、Philipp Schönle、Pierpaolo Palestri、Roozbeh Jafari、Rotem Banin、Runcong Wu、Sachin S. Sapatnekar、Sai Surya Kiran Pentapati、Satoshi Miura、Seng-Pan U、Seuk Son、Shunichi Kubo、Siddhartha Nath、Somok Mondal、Tibor Schneider、Tsutomu Yoshimura 等（均为 2 篇/2021）。本批 deferred 14 位（与本批已选者同簇）：Miguel de Prado、Nuria Pazos、Tomoya Kaneko、Wei Gao、William Wei-Ting Kuo、Zhongliang Huang、Zixin Chen（均为 2 篇/2021）、Gihwan Cho、Mingyu Woo（2 篇/2022）、Heekang Son、Huan Nguyen、Jungsoo Kim、Minwo Wang（2 篇/2023）、Alessandro Capotondi（2 篇/2026）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十九圈 deferred 21 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Youssef Tawk | rf/rfic | American University of Beirut | 1 | 5 |
| Iris Hui-Ru Jiang | digital/eda | National Taiwan University | 2 | 14 |
| Jangwon Suh | power | Sogang University | 2 | 0 |
| Jesus Maldonado | rf/rfic | Princeton University | 2 | 0 |
| Jingcheng Wang | analog | University of Michigan | 2 | 0 |
| Juergen Hasch | analog/pll/rf/rfic | Robert Bosch GmbH | 2 | 1 |
| Junghwan Yoo | pll/rf/rfic | Korea University | 2 | 5 |
| Jungwoo Kim | analog | Korea Advanced Institute of Science and Technology | 2 | 0 |
| Keiichi Motoi | rf/rfic | Tokyo Institute of Technology | 2 | 0 |
| Keisuke Ueda | pll/rf/rfic | imec | 2 | 1 |
| Kuan-Chang Chen | analog/serdes | California Institute of Technology | 2 | 0 |
| Kunhee Cho | analog/pll/power/rf/trx | Kyungpook National University | 2 | 23 |
| Liang Ying | analog | University of Macau | 2 | 0 |
| Licheng Sun | analog | Xidian University | 2 | 0 |
| Likai Chai | pll | Intel Corporation | 2 | 0 |
| Maciej Kucharski | rf/rfic | IHP | 2 | 0 |
| Manuele Rusci | digital/eda/power | University of Bologna | 2 | 1 |
| Massimo Poncino | device/digital/eda | Politecnico di Torino | 2 | 13 |

合计净增 **63 篇**（唯一 DOI，逐人合计亦 63 篇，批内无合著重复）。净增主要来自 Kunhee Cho（23 篇）、Iris Hui-Ru Jiang（14 篇）与 Massimo Poncino（13 篇）；其余净增 0 的 10 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（Iris Hui-Ru Jiang 补召回串为原锚 National Yang Ming Chiao Tung University，见上；均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），未触发 429 硬停。其中机构补召回返回条数偏少者 5 位（Juergen Hasch 264 条、Keisuke Ueda 5 条、Likai Chai 258 条、Maciej Kucharski 7 条、Manuele Rusci 425 条，其净增为下限口径）；其余 31 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第四十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十九圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇：Iris Hui-Ru Jiang 的 DAC 2023「Lightning Talk: All Routes to Timing Closure」；DAC/DATE Late Breaking Results 按先例作研究论文保留，本批 2 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 63 篇构成：Youssef Tawk 5 篇署名 American University of Beirut 或合著 Joseph Costantine，ORCID 0000-0002-0571-1368 全篇一致（含图内 TAP 2021）。Iris Hui-Ru Jiang 14 篇署名 National Taiwan University 或无署名（2 篇），ORCID 0000-0002-4554-3442 在有 ORCID 的篇目一致且与图内 TCAD 2021 相同，合著圈（Yi-Ting Lin、James P. Shiely、Jun-Wei Liang 等）整簇保留。Juergen Hasch 1 篇署名 Robert Bosch GmbH 且合著 Sorin P. Voinigescu。Junghwan Yoo 5 篇署名 Korea University 或合著 Jae-Sung Rieh 簇，ORCID 0000-0002-3239-9242 在有 ORCID 的篇目一致。Keisuke Ueda 1 篇署名 Renesas Electronics 且合著 Kenichi Shibata/Hisayasu Sato 图内合著圈。Kunhee Cho 23 篇署名 Kyungpook National University/Sungkyunkwan University（1 篇无署名 TCAS-II 2021），ORCID 0000-0002-3409-0505 在有 ORCID 的篇目一致（含无署名篇），整簇保留。Manuele Rusci 1 篇署名 KU Leuven 且合著 Lorenzo Lamberti/Luca Benini 图内合著圈。Massimo Poncino 13 篇署名 Politecnico di Torino（1 篇 DATE 2021 无署名但合著 Sara Vinco 簇、1 篇署名 Politecnico of Turin），ORCID 0000-0002-1369-9688 在有 ORCID 的篇目一致。
- 同名/存疑剔除 8 篇：Jingcheng Wang 名下 7 篇（Shanghai Jiao Tong University 自动化/控制方向 4 篇 ORCID 0000-0002-4277-1263、Beijing University of Technology 交通/气象方向 3 篇 ORCID 0000-0002-4535-8538，均与其图内 SSCL 2021 的 ORCID 0000-0001-5831-9063 及 Michigan 电路方向无关）；Licheng Sun 名下 1 篇（Central South University 地球科学 TGRS 2024，ORCID 0000-0002-7137-2966，与其图内 LIGBT 两篇 ORCID 0000-0002-3556-6800 无关）。venue 误归剔除 2 篇：Massimo Poncino 的 BioCAS 会议 2022/2024 两篇（container 为 IEEE Biomedical Circuits and Systems Conference，非 TBioCAS 期刊）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–49 各批次）+ `data/graph.json` papers：DOI 集合 8,184、归一标题 8,243（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 98 篇，其中已有重复 24 篇（Youssef Tawk 的 TAP 2021、Iris Hui-Ru Jiang 的 TCAD 2021、Jangwon Suh 的 TPEL/ISCAS 2021 各一篇、Jesus Maldonado 的 TBioCAS/ISSCC 2021 各一篇、Jingcheng Wang 的 SSCL 2021、Juergen Hasch 的 TMTT 2021、Junghwan Yoo 的 TMTT 2021、Jungwoo Kim 的 JSSC/VLSI 2021 各一篇、Keiichi Motoi 的 JSSC/VLSI 2021 各一篇、Kuan-Chang Chen 的 JSSC 2021、Kunhee Cho 的 TVLSI 2021、Licheng Sun 的 TED/JEDS 2021 各一篇、Likai Chai 的 JSSC 2021、Maciej Kucharski 的 JSSC/TMTT 2021 各一篇、Manuele Rusci 的 ISCAS 2021 两篇、Massimo Poncino 的 TBioCAS/DAC 2021 各一篇，均为其图内论文、DOI 已在图内）、同名/存疑剔除 8 篇、venue 误归剔除 2 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 63 篇、唯一 DOI 63 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第四十九圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：DATE 12、DAC 6、TCAS-I 5、TCAS-II 5、A-SSCC 4、ESSCIRC 3、ISCAS 3、TAP 3、TCAD 3、ICCAD 2、JSSC 2、TMTT 2、TVLSI 2、TVT 2、ASP-DAC 1、IEEE Sensors Journal 1、IMS 1、ISSCC 1、MWTL 1、SSCL 1、TBioCAS 1、TPEL 1、VLSI 1。
- 年份：2026 16、2025 11、2024 10、2023 9、2022 12、2021 5。
- topic：power 20、analog/mixed-signal 20、digital/EDA 11、transceiver/RF 5、wireline/optical 4、sensor/reference 2、device 1。

## 复核与漏检披露

- **无 429**：36 槽位共 36 次请求（36 个 200；其中 Juergen Hasch 机构补召回 264 条、Keisuke Ueda 5 条、Likai Chai 258 条、Maciej Kucharski 7 条、Manuele Rusci 425 条，其余满页 1000 条，见上）。
- 逐 DOI 复核：本批未做抽样复核；63 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义，LaTeX 片段按注册原样保留。
- 主查询精确匹配末位位置：Youssef Tawk 131、Iris Hui-Ru Jiang 92、Jangwon Suh 172、Jesus Maldonado 970、Jingcheng Wang 986、Juergen Hasch 7、Junghwan Yoo 372、Jungwoo Kim 989、Keiichi Motoi 1、Keisuke Ueda 294、Kuan-Chang Chen 65、Kunhee Cho 206、Liang Ying 964、Licheng Sun 996、Likai Chai 1、Maciej Kucharski 239、Manuele Rusci 27、Massimo Poncino 69。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Licheng Sun 996、Jungwoo Kim 989、Jingcheng Wang 986、Jesus Maldonado 970、Liang Ying 964 截断风险最高（其净增均为下限口径）。Keiichi Motoi、Likai Chai 主查询精确匹配仅首位（其余候选来自机构补召回），Juergen Hasch、Manuele Rusci、Kuan-Chang Chen、Massimo Poncino、Iris Hui-Ru Jiang 精确匹配靠前，召回较完整。另 Iris Hui-Ru Jiang 的图内 ICCAD 2021、Jingcheng Wang 的图内 JSSC 2021、Keisuke Ueda 的图内 JSSC 2021、Kuan-Chang Chen 的图内 JSSC 2021（biofuel-cell 篇）、Liang Ying 的图内 IEEE Sensors Journal/ISCAS 2021 均未在本次 Crossref 返回的 venue 候选中出现（Liang Ying 本批 venue 候选为 0），提示其召回亦非完备，净增为下限口径。
- 净增 0 的 10 位中，7 位为 venue 候选仅图内已有重复（Jangwon Suh、Jesus Maldonado、Jungwoo Kim、Keiichi Motoi、Kuan-Chang Chen、Likai Chai、Maciej Kucharski），Jingcheng Wang、Licheng Sun 为 venue 候选除图内重复外均为同名他人，Liang Ying 为 venue 候选 0（图内论文未被召回），均不代表无论文。
