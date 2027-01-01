# 芯谱论文覆盖第四十九圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool49.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool49-raw/`（不进公开仓）。

## 选人（续第四十八圈余量队列）

按第四十八圈文档「余量供下圈」队列续选，基线 HEAD 828eff8（Expand45）的 `data/graph.json`。复算口径同第四十八圈平移一圈：候选池为姓名未出现在 pool1–46 文档、且非第四十七/四十八圈已选各 18 位与 deferred 15/16 位（第四十七/四十八圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,220 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第四十八圈保存的 queue_next 基本一致，差异一处，在此披露：Berktug Ustundag（2 篇/2021）本在第四十八圈余量队列 Benjamin L. Dobbins 与 Bilal Chehab 之间，本圈因其姓名出现在 pool46 文档（本圈起 pool46 文档纳入排除文本，平移口径所致）而被排除、未入选，仍待后续圈次处理；其余队列顺序不变。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 21 位，见「余量供下圈」）。由此取 18 位（均为 2 篇/2021）：Ahmed Hamza、Ajmal Vadakkan Kayyil、Anand Kannan、André Bourdoux、Arash Hejazi、Benjamin L. Dobbins、Bilal Chehab、Byeong-Gi Jang、Chen Cai、Darren Abramson、Dimitri Galayko、Dongyang Jiang、Enrico Monaco、François Gagnon、Fu-Kang Wang、Guoxiang Han、Han-Wen Hu、Hung-Yi Kuo。下表「补前入图篇数」为当前 graph `paper_count`；18 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：François Gagnon 的 École de technologie supérieure 出自其 bio；其余为合著簇机构（Ahmed Hamza 与 Guoxiang Han→Columbia University，分别经 Harish Krishnaswamy 与 Peter R. Kinget；Ajmal Vadakkan Kayyil→University of Utah，经 Jeffrey S. Walling；Anand Kannan→Indian Institute of Technology Madras，经 Shanthi Pavan；André Bourdoux 与 Bilal Chehab→imec，分别经 Piet Wambacq 簇与 Julien Ryckaert 簇；Arash Hejazi 与 Byeong-Gi Jang→Sungkyunkwan University，经 Kang-Yoon Lee；Benjamin L. Dobbins→Dartmouth College，经 Jason Thaine Stauth；Chen Cai→Chinese Academy of Sciences，经 Xinyu Liu 簇；Darren Abramson→University of Michigan，经 Michael P. Flynn；Dimitri Galayko→Sorbonne University，经其 ADPLL 簇；Dongyang Jiang→University of Macau，经 Rui P. Martins/Sai-Weng Sin；Enrico Monaco→University of Pavia，经 Andrea Mazzanti；Fu-Kang Wang→National Sun Yat-sen University，经 Tzyy-Sheng Horng；Han-Wen Hu→Taiwan Semiconductor Research Institute，经 Jia-Min Shieh 簇；Hung-Yi Kuo→Intel Corporation，经其 10-nm FinFET ADPLL 簇）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Iris Hui-Ru Jiang、Jesus Maldonado、Jingcheng Wang、Juergen Hasch、Junghwan Yoo、Jungwoo Kim、Keiichi Motoi、Keisuke Ueda、Kuan-Chang Chen、Kunhee Cho、Liang Ying、Licheng Sun、Likai Chai、Maciej Kucharski、Manuele Rusci、Massimo Poncino、Miguel de Prado、Ming-Han Chou、Mohamed Atef Shehata、Nikhil Chawla、Nuria Pazos 等（均为 2 篇/2021）。本批 deferred 21 位（与本批已选者同簇）：ByeongGi Jang、Doyoung Jang、Frederic Nabki、Jia-Min Shieh、Jian Luan、Meng-Che Sung、Muhammad Asif、Pieter Schuddinck、Pieter Weckx、Reza E. Rad、Tanmay Halder、Wessam Ajib、Zakaria El Alaoui Ismaili（均为 2 篇/2021）、Deeksha Verma、Khaled Khalaf、Khuram Shehzad、Qurat ul Ain、Zhong-Jie Hong（2 篇/2023）、Matthew Bajor、Tanbir Haque（2 篇/2024）、Miguel Glassee（2 篇/2025）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第四十八圈 deferred 16 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Ahmed Hamza | rf/rfic | Columbia University | 2 | 0 |
| Ajmal Vadakkan Kayyil | rf/rfic | University of Utah | 2 | 0 |
| Anand Kannan | adc/analog | Indian Institute of Technology Madras | 2 | 2 |
| André Bourdoux | rf/rfic | imec | 2 | 11 |
| Arash Hejazi | rf/rfic | Sungkyunkwan University | 2 | 0 |
| Benjamin L. Dobbins | power/serdes | Dartmouth College | 2 | 0 |
| Bilal Chehab | digital/eda | imec | 2 | 2 |
| Byeong-Gi Jang | analog/rf/rfic | Sungkyunkwan University | 2 | 0 |
| Chen Cai | adc/serdes | Chinese Academy of Sciences | 2 | 0 |
| Darren Abramson | rf/rfic | University of Michigan | 2 | 0 |
| Dimitri Galayko | pll | Sorbonne University | 2 | 6 |
| Dongyang Jiang | adc/analog | University of Macau | 2 | 0 |
| Enrico Monaco | serdes | University of Pavia | 2 | 4 |
| François Gagnon | digital/pll/rf/rfic/trx | École de technologie supérieure | 2 | 0 |
| Fu-Kang Wang | rf/rfic | National Sun Yat-sen University | 2 | 18 |
| Guoxiang Han | rf/rfic | Columbia University | 2 | 0 |
| Han-Wen Hu | device/power | Taiwan Semiconductor Research Institute | 2 | 7 |
| Hung-Yi Kuo | analog/pll | Intel Corporation | 2 | 0 |

合计净增 **50 篇**（唯一 DOI，逐人合计亦 50 篇，批内无合著重复）。净增主要来自 Fu-Kang Wang（18 篇）与 André Bourdoux（11 篇）；其余净增 0 的 11 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），未触发 429 硬停。其中机构补召回返回条数偏少者 2 位（André Bourdoux 的 imec 105 条、Bilal Chehab 的 imec 17 条，其净增为下限口径）；其余 34 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。
- venue 口径同第四十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十八圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 1 篇：Guoxiang Han 与 Peter R. Kinget 的 TCAS-I 2021「Comments on "Architectural Evolution of Integrated M-Phase High-Q Bandpass Filters"」）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 50 篇构成：Anand Kannan 2 篇署名 Texas Instruments Bengaluru 且合著 Tanmay Halder（其图内合著者，系其转入 TI 后产出），ORCID 0000-0001-5409-0353 见于 JSSC 2025 篇。André Bourdoux 11 篇为 imec 簇，ORCID 0000-0002-9264-7850 在有 ORCID 的篇目一致（含署名 Ghent University 的 TCOM 2026 与 2 篇无署名篇）；唯一无 ORCID 的 TCOM 2021 与其 TWC 2022 同合著 Mamoun Guenach/Ali A. Gorji，姓名罕见，整簇保留。Bilal Chehab 2 篇署名 imec 且合著 Pieter Weckx/Julien Ryckaert 图内合著圈。Dimitri Galayko 6 篇中 4 篇署名 Sorbonne Université/CNRS LIP6、1 篇 TCAS-I 2021 合著 Eugene Koskin/Elena Blokhina 图内合著圈、1 篇 ISCAS 2021 无署名但合著 Amine Rhouni（其 Sorbonne ISCAS 2022 合著者），保留。Enrico Monaco 4 篇中 3 篇署名 Marvell Technology Pavia、1 篇 ISCAS 2021 无署名但合著 Alessio Di Pasquo/Claudio Nani（其 Marvell JSSC 2025 合著者），保留。Fu-Kang Wang 18 篇为 National Sun Yat-sen University 簇，ORCID 0000-0001-6652-5641 在有 ORCID 的篇目一致（含 2 篇无署名 TMTT），整簇保留。Han-Wen Hu 7 篇署名 National Yang Ming Chiao Tung University 或合著 Kuan-Neng Chen/Zhong-Jie Hong/Jui-Han Liu 图内合著圈，ORCID 0000-0002-9052-2552 在有 ORCID 的篇目一致。
- 同名/存疑剔除 3 篇：Chen Cai 名下 2 篇（Sun Yat-sen University 地球科学声呐 TGRS 2024，ORCID 0009-0007-4847-997X；CSIRO Data61 交通信号 TITS 2023，ORCID 0000-0001-6729-227X，均与图内 serdes/ADC 作者无关）；Han-Wen Hu 名下 1 篇（Macronix 超维计算 DAC 2026，ORCID 0000-0002-7985-9939，与其余篇目 ORCID 不一致、方向无关）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–48 各批次）+ `data/graph.json` papers：DOI 集合 8,134、归一标题 8,193（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 78 篇，其中已有重复 24 篇（Ahmed Hamza 的 JSSC 2021、Ajmal Vadakkan Kayyil 的 ISCAS 2021 两篇与 RFIC 2022 一篇、Anand Kannan 的 TCAS-I/ISCAS 2021 各一篇、Arash Hejazi 的 TIE 2021、Benjamin L. Dobbins 的 ISSCC/JSSC 2021 各一篇、Bilal Chehab 的 TED 2021 两篇、Byeong-Gi Jang 的 TPEL 2021 两篇、Darren Abramson 的 CICC/SSCL 2021 各一篇、Dimitri Galayko 的 TCAS-II 2021、Dongyang Jiang 的 OJ-SSCS/JSSC 2021 各一篇、Enrico Monaco 的 TCAS-II 2021、Fu-Kang Wang 的 TMTT/IEEE Sensors Journal 2021 各一篇、Guoxiang Han 的 JSSC/TCAS-I 2021 各一篇、Han-Wen Hu 的 IEDM 2021，均为其图内论文或已随合著者入图的论文、DOI 已在图内）、同名/存疑剔除 3 篇、venue 误归剔除 0 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 50 篇、唯一 DOI 50 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第四十八圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TMTT 9、TWC 6、IMS 5、ISCAS 5、EDL 3、JEDS 3、JSSC 3、IEEE Sensors Journal 2、ISSCC 2、TBioCAS 2、TCAS-I 2、TCOM 2、DATE 1、MWTL 1、TAP 1、TGRS 1、TVLSI 1、VLSI 1。
- 年份：2026 7、2025 9、2024 9、2023 5、2022 12、2021 8。
- topic：transceiver/RF 22、analog/mixed-signal 11、digital/EDA 4、sensor/reference 4、ADC/DAC 4、power 2、device 1、wireline/optical 1、PLL 1。

## 复核与漏检披露

- **无 429**：36 槽位共 36 次请求（36 个 200；其中 André Bourdoux 机构补召回 105 条、Bilal Chehab 机构补召回 17 条，其余满页 1000 条，见上）。
- 逐 DOI 复核：本批未做抽样复核；50 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Ahmed Hamza 988、Ajmal Vadakkan Kayyil 4、Anand Kannan 43、André Bourdoux 110、Arash Hejazi 952、Benjamin L. Dobbins 14、Bilal Chehab 148、Byeong-Gi Jang 918、Chen Cai 983、Darren Abramson 4、Dimitri Galayko 55、Dongyang Jiang 987、Enrico Monaco 10、François Gagnon 554、Fu-Kang Wang 475、Guoxiang Han 422、Han-Wen Hu 982、Hung-Yi Kuo 无精确匹配（主查询满页 1000 条内未出现该姓名形式）。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Ahmed Hamza 988、Dongyang Jiang 987、Chen Cai 983、Han-Wen Hu 982、Arash Hejazi 952、Byeong-Gi Jang 918 截断风险最高（其净增均为下限口径）。Ajmal Vadakkan Kayyil、Darren Abramson、Enrico Monaco、Benjamin L. Dobbins、Anand Kannan、Dimitri Galayko、André Bourdoux、Bilal Chehab 精确匹配靠前，召回较完整。另 Ahmed Hamza 的图内 TMTT 2021、Arash Hejazi 的图内 TMTT 2021、André Bourdoux 的图内 JSSC 2021、Chen Cai 的图内 ESSCIRC 2021 两篇、François Gagnon 的图内 TVLSI 2021、Han-Wen Hu 的图内 TED 2021、Hung-Yi Kuo 的图内 TCAS-I 2021 均未在本次 Crossref 返回中出现（François Gagnon 与 Hung-Yi Kuo 本批 venue 候选为 0），提示其召回亦非完备，净增为下限口径。
- 净增 0 的 11 位中，7 位为 venue 候选仅图内已有重复（Ahmed Hamza、Ajmal Vadakkan Kayyil、Arash Hejazi、Benjamin L. Dobbins、Byeong-Gi Jang、Darren Abramson、Dongyang Jiang），Chen Cai 为 venue 候选均为同名他人（且图内论文未被召回），Guoxiang Han 为 venue 候选除图内重复外仅非研究 Comments 篇，François Gagnon、Hung-Yi Kuo 为 venue 候选 0（图内论文未被召回），均不代表无论文。
