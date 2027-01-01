# 芯谱论文覆盖第五十九圈（18 位完整，净增 16）

日期：2027-01-02。本批只写 `data/papers_pool59.csv`（净增 16 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand56-papers/`（不进公开仓）。18 位两槽全部抓取完整，未触发 429。

## 选人（当前基线复算队列前 18 位）

基线 HEAD e08fb30（Expand55）的 `data/graph.json`（学者 22,075）。按第五十八圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至五十八圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池约 2,109 位），按（last_year 升序、paper_count 升序、姓名升序）排序。Expand55 新增简介带来 4 位插入者排在第五十八圈余量队列（Edith Beigne 起，均为 2 篇/2022）之前：Angad Rekhi（1 篇/2021）、Cheng Lu（2 篇/2021）、Zihan Lian（2 篇/2021）、Atharav（2 篇/2022，姓名序在 Edith Beigne 前）；其后为余量队列 Edith Beigne、Enrico Tabanelli、Eric Huang、Feifei Chen（Fei You 已随第五十八圈入图增至 6 篇、退出候选）、Felipe Garcia-Sanchez、Fred van Rijs、Frederic T. Chong、Gaurav Sharma、Georg Ellguth、George Bocchetti、George F. Kokai、Geraldo Pradipta、Giannino Dziallas、Giovanni Boi。贪心同簇去重：18 位彼此不共享任一图内论文，无 deferred、无需顺延。机构锚（仅作消歧/补召回用，不宣称为其现职）：Angad Rekhi→Stanford University（bio 明示 Stanford 博士、Arbabian Lab）；Cheng Lu→Virginia Polytechnic Institute and State University（经 Fred C. Lee 簇）；Zihan Lian→Columbia University（经 Weifeng He/Mingoo Seok 簇）；Atharav→University of California, Los Angeles（经 Behzad Razavi 簇）；Edith Beigne→CEA-Leti（其候选篇实际署名 Meta Reality Labs）；Enrico Tabanelli→University of Bologna（图内篇署名该校）；Eric Huang→Georgia Institute of Technology（图内篇署名该校）；Feifei Chen→University of Macau（图内篇署名该校）；Felipe Garcia-Sanchez→Sandia National Laboratories（经 Christopher H. Bennett/Matthew J. Marinella 簇）；Fred van Rijs→Delft University of Technology（经 Leo C. N. de Vreede 簇）；Frederic T. Chong→University of Chicago（图内篇署名该校）；Gaurav Sharma→Columbia University（经 Harish Krishnaswamy 簇，其图内篇实际署名 Oregon State University）；Georg Ellguth→Technische Universität Dresden（图内篇署名该校）；George Bocchetti→University of California, Berkeley（经 Rikky Muller/Laura Waller 簇）；George F. Kokai→University of Texas at Austin（经 David Z. Pan 簇）；Geraldo Pradipta→NVIDIA（图内篇署名该公司）；Giannino Dziallas→IHP（图内篇署名 Leibniz Institute for High Performance Microelectronics）；Giovanni Boi→University of Padova（经 Andrea Bevilacqua 簇，其图内篇实际署名 Infineon Technologies Austria）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Guoqi Li、Gwanghyeon Jeong、Haixin Song、Hanxue Wang、Haosheng Zhang、Hayoung Kim、Hehe Gong、Hideyuki Nosaka、Hieu Minh Pham、Horacio Londoño-Ramírez、Hyunsu Park、Ilja Ocket、Jae-Woo Park、Jan Genoe、Ji-Hwan Kim、Jiahong Zhu、Jiaming Chu、Jianfeng Zhu、Jiawei Guo、Jiaxian Chen 等（均为 2 篇/2022）。本批 deferred 0 位。第五十一至五十八圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Angad Rekhi | analog/rfic | Stanford University | 1 | 3 | 完整 |
| Cheng Lu | power | Virginia Polytechnic Institute and State University | 2 | 0 | 完整 |
| Zihan Lian | device/digital/eda | Columbia University | 2 | 0 | 完整 |
| Atharav | rf/rfic | University of California, Los Angeles | 2 | 3 | 完整 |
| Edith Beigne | device/digital/eda | CEA-Leti | 2 | 5 | 完整 |
| Enrico Tabanelli | digital/eda | University of Bologna | 2 | 0 | 完整 |
| Eric Huang | analog/rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |
| Feifei Chen | analog | University of Macau | 2 | 0 | 完整 |
| Felipe Garcia-Sanchez | analog/device | Sandia National Laboratories | 2 | 0 | 完整 |
| Fred van Rijs | rf/rfic | Delft University of Technology | 2 | 0 | 完整 |
| Frederic T. Chong | digital/eda | University of Chicago | 2 | 2 | 完整 |
| Gaurav Sharma | analog | Columbia University | 2 | 0 | 完整 |
| Georg Ellguth | digital/eda/pll | Technische Universität Dresden | 2 | 0 | 完整 |
| George Bocchetti | analog/serdes | University of California, Berkeley | 2 | 0 | 完整 |
| George F. Kokai | digital/eda | University of Texas at Austin | 2 | 0 | 完整 |
| Geraldo Pradipta | analog | NVIDIA | 2 | 1 | 完整 |
| Giannino Dziallas | pll/serdes | IHP | 2 | 2 | 完整 |
| Giovanni Boi | rf/rfic | University of Padova | 2 | 0 | 完整 |

合计净增 **16 篇**（唯一 DOI 16，逐人合计亦 16，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 29 个槽位返回满页 1000 条，其余为 Angad Rekhi 机构补召回 316 条、Atharav 主查询 40 条与机构补召回 9 条、Edith Beigne 机构补召回 43 条、Geraldo Pradipta 机构补召回 10 条、Giannino Dziallas 主查询 303 条与机构补召回 0 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十八圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为其他会议/期刊/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 16 篇构成：Angad Rekhi 3 篇——ISSCC 2026、VLSI 2026 两篇，均署名 NVIDIA、合著 Brian Zimmer/Stephen G. Tell/C. Thomas Gray 光互连簇（姓名区分度高、与 Stanford 博士后转工业界时间线与方向衔接，Crossref 无 ORCID 可核）。Atharav 3 篇——ISSCC 2023、ISSCC 2025 两篇，均署名 MediaTek（Irvine）、合著 Henry Park/Qaiser Nehal/Joonyeong Lee 簇（单名区分度高、与 Razavi 组高速接收机方向衔接）。Edith Beigne 5 篇——VLSI 2022/2023、IEDM 2024、DAC 2025、DATE 2025，均署名 Meta Reality Labs、合著 Huichu Liu/Tony F. Wu/H. Ekin Sumbul 簇与图内 DATE 2022 同簇（机构锚 CEA-Leti 与实际署名不符，锚仅作补召回、身份以署名与合著圈确证）。Frederic T. Chong 2 篇——ISCAS 2023（署名 Super.tech）、TCAD 2024（署名 University of Chicago、ORCID 一致）。Geraldo Pradipta 1 篇——ICCAD 2023 CircuitOps，署名 NVIDIA、合著 Haoxing Ren 簇。Giannino Dziallas 2 篇——MWTL 2021、TMTT 2022，合著 Adel Fatemi/Andrea Malignaggi/Gerhard Kahmen 图内簇且 ORCID 与图内 TMTT 2022 一致。
- 同名/存疑剔除 20 篇：Cheng Lu 名下 TVT 2026 一篇（署名 Anhui Normal University、RIS 方向，与其 Virginia Tech 电力电子簇无交集）；Feifei Chen 名下 10 篇（TMECH 5 篇软体机器人署名 Shanghai Jiao Tong University、TMC 3 篇与 TPDS 2 篇边缘计算署名 Deakin University，两组 ORCID 均与其 University of Macau 簇不一致）；Gaurav Sharma 名下 9 篇（TWC 2024、TITS 2025、IEEE Sensors Journal 2 篇、TIFS 2 篇、TCSVT 2 篇、TKDE 2023，署名分属印度多校、University of Minnesota、University of Rochester 等，ORCID 与合著圈均与其 Oregon State/Columbia 毫米波簇无交集）。venue 误归剔除 13 篇：Cheng Lu 名下 2 篇（ICMA 会议误归 TMECH、PEPSC 会议误归 TPEL，亦为同名）；Atharav 名下 1 篇（ICCMRAI 会议误归 TMECH，亦为同名）；Enrico Tabanelli 名下 1 篇（BioCAS 会议误归 TBioCAS）；Feifei Chen 名下 3 篇（M2VIP 会议与 AIM 会议误归 TMECH、ACM/IMS Transactions on Data Science 误归 IMS，亦为同名）；Gaurav Sharma 名下 6 篇（WAMS 会议 2 篇误归 IMS、PARC 会议误归 TPEL、IOP Nanotechnology 期刊误归 TNANO、IEEE Geoscience and Remote Sensing Letters 2 篇误归 TGRS，亦为同名）。非研究剔除 1 篇：Geraldo Pradipta 名下 ICCAD 2024 CAD Contest Problem C 赛题说明。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–58 各批次）+ `data/graph.json` papers：DOI 集合 8,433、归一标题 8,451（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 77 篇（Angad Rekhi 4、Cheng Lu 3、Zihan Lian 2、Atharav 6、Edith Beigne 6、Enrico Tabanelli 3、Eric Huang 2、Feifei Chen 15、Felipe Garcia-Sanchez 0、Fred van Rijs 0、Frederic T. Chong 4、Gaurav Sharma 16、Georg Ellguth 1、George Bocchetti 2、George F. Kokai 2、Geraldo Pradipta 4、Giannino Dziallas 4、Giovanni Boi 3），其中已有重复 27 篇、同名/存疑剔除 20 篇、venue 误归剔除 13 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增 16 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISSCC 4、VLSI 4、DAC 1、DATE 1、ICCAD 1、IEDM 1、ISCAS 1、MWTL 1、TCAD 1、TMTT 1。
- 年份：2021 1、2022 2、2023 4、2024 2、2025 4、2026 3。
- topic：wireline/optical 8、digital/EDA 7、sensor/reference 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完整抓取。
- 逐 DOI 复核：本批未做抽样复核；16 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Angad Rekhi 454、Cheng Lu 999、Zihan Lian 51、Atharav 39、Edith Beigne 13、Enrico Tabanelli 16、Eric Huang 650、Feifei Chen 995、Felipe Garcia-Sanchez 854、Fred van Rijs 2、Frederic T. Chong 984、Gaurav Sharma 999、Georg Ellguth 20、George Bocchetti 29、George F. Kokai 40、Geraldo Pradipta 90、Giannino Dziallas 16、Giovanni Boi 27。Cheng Lu 999、Gaurav Sharma 999、Feifei Chen 995、Frederic T. Chong 984 末位顶近 1000，截断风险最高，其净增为下限口径；Cheng Lu 图内两篇 TPEL 2021 未被召回（候选 3 篇全为同名/误归）。Fred van Rijs 主查询精确匹配仅至第 2 位、venue 候选 0 篇，其图内 IMS/TMTT 2022 未被召回（Crossref 该两篇作者 given 名或为首字母形式、精确匹配未命中），净增 0 为召回受限口径；Felipe Garcia-Sanchez venue 候选 0 篇、图内两篇未被召回，净增 0 同为召回受限口径。其余已抓者图内论文均在候选中出现（Giovanni Boi 候选含图内两篇外另有 ESSCIRC 2024 一篇已在库、计重复）。
- 净增 0 的 12 位（Cheng Lu、Zihan Lian、Enrico Tabanelli、Eric Huang、Feifei Chen、Felipe Garcia-Sanchez、Fred van Rijs、Gaurav Sharma、Georg Ellguth、George Bocchetti、George F. Kokai、Giovanni Boi）均为 venue 候选全部重复、同名或 venue 误归剔除（Felipe Garcia-Sanchez、Fred van Rijs 为召回受限），不代表无论文。
