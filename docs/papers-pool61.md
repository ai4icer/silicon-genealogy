# 芯谱论文覆盖第六十一圈（18 位完整，净增 8）

日期：2027-01-02。本批写 `data/papers_pool61.csv`（净增 8 篇）、本文件，并把 8 行追加到 `data/papers_extra.csv`（7,376→7,384 行数据，追加前已备份）；未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand58-papers/`（不进公开仓）。18 位两槽全部抓取完整，未触发 429。

## 选人（当前基线复算队列前 18 位）

基线 HEAD 2e811d0（Expand57）的 `data/graph.json`（学者 22,583）。按第六十圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至六十圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 2,045 位），按（last_year 升序、paper_count 升序、姓名升序）排序，均为 2 篇/2022。第六十圈余量队列续排：Jan Genoe 为第六十圈 deferred，本圈未重新入队；Jincheol Sim、Jonghyuck Choi 经第六十圈论文入图后已达 20/19 篇，不再属薄覆盖，自动退出队列。贪心同簇去重：Junyi Qiu 与已选 Joe Kennedy 共享图内论文，本批 deferred 并顺延补位至 Katheryn A. Flynn、Kota Hatano 入选，18 位彼此不共享任一图内论文。机构锚（仅作消歧/补召回用，不宣称为其现职）：Jiawei Guo→University of Electronic Science and Technology of China（图内 IMS 2022 署名该校）；Jiaxian Chen→Tsinghua University（图内 JSSC 2022 署名该校）；Jiayan Wu→Southeast University（经 Songbai He 簇，其图内篇实际署名 University of Electronic Science and Technology of China）；Jieyun Zhang→University of Macau（图内 TCAS-I 2022 署名该校）；Jilan Lin→Tsinghua University（经 Guoqi Li/Ling Liang 簇）；Jiu Xiong→University of Texas at Dallas（图内篇署名该校）；Joe Kennedy→Intel（经 Bryan Casper/James Jaussi 簇，本批候选篇署名 Intel）；Johan Vergauwen→KU Leuven（经 Georges Gielen 簇，其图内篇实际署名 Melexis Technologies）；Jongchan Woo→Massachusetts Institute of Technology（图内 JSSC 2022 署名该校）；Joseph Costello→University of Michigan（图内篇署名该校）；Jun-Yu Yang→National Tsing Hua University（图内篇署名该校）；Junjie Feng→Virginia Tech（经 Fred C. Lee 簇，本批候选篇署名 Virginia Polytechnic Institute and State University）；Junxiang Yang→Nanjing University of Science and Technology（图内 TAP 2022 署名该校）；Kailong Zhao→University of California, Davis（经 Qun Jane Gu 簇，其图内篇实际署名 Zhejiang University）；Kambiz Samadi→Georgia Institute of Technology（经 Sung Kyu Lim 簇，其图内篇实际署名 Qualcomm Technologies）；Kangsik Kim→Stanford University（经 H.-S. Philip Wong/Eric Pop 簇，其图内篇实际署名 Ulsan National Institute of Science and Technology 等）；Katheryn A. Flynn→University of Virginia（图内 TBioCAS 2022 署名该校）；Kota Hatano→Tokyo Institute of Technology（图内 JSSC 2022 署名该校）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Junyi Qiu（本批 deferred）、Lain-Jong Li、Laura Isabel Galindez Olascoaga、Laura Waller、Le Zheng、Li-Yang Chen、Liang Qiu、Lingyu Hong、Luca Petruzzi、Lutong Wang、Mahmoud A. A. Ibrahim、Mandovi Mukherjee、Maolong Yang、Mario Huemer、Miaofeng Li、Michael Hoffmann、Michael I. Jordan、Minchang Cho、Mohamed Baker Alawieh、Mohsen Hashemi 等（均为 2 篇/2022）。本批 deferred 1 位（Junyi Qiu）。第五十一至六十圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Jiawei Guo | rf/rfic | University of Electronic Science and Technology of China | 2 | 0 | 完整 |
| Jiaxian Chen | rf/rfic | Tsinghua University | 2 | 0 | 完整 |
| Jiayan Wu | rf/rfic | Southeast University | 2 | 2 | 完整 |
| Jieyun Zhang | digital/eda | University of Macau | 2 | 1 | 完整 |
| Jilan Lin | analog/device | Tsinghua University | 2 | 0 | 完整 |
| Jiu Xiong | adc | University of Texas at Dallas | 2 | 0 | 完整 |
| Joe Kennedy | serdes | Intel | 2 | 3 | 完整 |
| Johan Vergauwen | analog/pll | KU Leuven | 2 | 0 | 完整 |
| Jongchan Woo | rf/rfic | Massachusetts Institute of Technology | 2 | 0 | 完整 |
| Joseph Costello | analog | University of Michigan | 2 | 0 | 完整 |
| Jun-Yu Yang | analog/digital/eda | National Tsing Hua University | 2 | 0 | 完整 |
| Junjie Feng | power | Virginia Tech | 2 | 0 | 完整 |
| Junxiang Yang | analog/rf/rfic | Nanjing University of Science and Technology | 2 | 0 | 完整 |
| Kailong Zhao | rf/rfic | University of California, Davis | 2 | 1 | 完整 |
| Kambiz Samadi | eda | Georgia Institute of Technology | 2 | 0 | 完整 |
| Kangsik Kim | device | Stanford University | 2 | 0 | 完整 |
| Katheryn A. Flynn | analog | University of Virginia | 2 | 0 | 完整 |
| Kota Hatano | rf/rfic | Tokyo Institute of Technology | 2 | 1 | 完整 |

合计净增 **8 篇**（唯一 DOI 8，逐人合计亦 8，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 34 个槽位返回满页 1000 条，其余为 Joe Kennedy 机构补召回 21 条、Kambiz Samadi 机构补召回 745 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第六十圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为其他会议/期刊/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 8 篇构成：Jiayan Wu 2 篇——MWTL 2022、MWTL 2023，ORCID 与图内 JSSC/MWTL 2022 一致、合著 Songbai He/Fei You 图内簇。Jieyun Zhang 1 篇——TIFS 2023 署名 University of Macau、合著 Chongyao Xu/Man-Kay Law/Pui-In Mak/Rui P. Martins 图内簇。Joe Kennedy 3 篇——ISSCC 2024、VLSI 2024、CICC 2026，均署名 Intel、合著 Junyi Qiu/James Jaussi/Mozhgan Mansuri 图内簇。Kailong Zhao 1 篇——IMS 2022 署名 Zhejiang University、合著 Liang Qiu/Qianyi Dong/Qun Jane Gu/Chunyi Song 图内簇。Kota Hatano 1 篇——MWTL 2023 署名 Tokyo Institute of Technology、合著 Ibrahim Abdo/Chun Wang/Ashbir Aviat Fadila/Kenichi Okada 图内簇。
- 同名/存疑剔除 32 篇：Jiawei Guo 名下 2 篇（TPEL 2024 署名 Beijing Jiaotong University、TPEL 2026 署名 Huazhong University of Science and Technology，合著圈与其 UESTC/Maxscend 射频簇无交集）；Jiaxian Chen 名下 18 篇（TCAD/DAC/TII/TMECH，署名 Shenzhen University/Beijing Institute of Technology Zhuhai/Henan Normal University/South China University of Technology 的计算机体系结构与故障诊断工作，ORCID 与合著 Yi Wang/Rui Mao 簇与其 Tsinghua 太赫兹辐射器簇无交集）；Jiayan Wu 名下 1 篇（TWC 2024 署名 Xidian University、ORCID 不一致）；Junjie Feng 名下 1 篇（TGRS 2026 署名 Huzhou Normal University、ORCID 不一致）；Junxiang Yang 名下 10 篇（TED/EDL 署名 University of Electronic Science and Technology of China 真空电子器件、TPEL/TIE 署名 Nanyang Technological University 无线电能传输、TVT/TCOM 署名 Guangdong University of Technology 传感通信，均与其 Nanjing University of Science and Technology 天线簇无合著交集）。venue 误归剔除 29 篇：Jiawei Guo 名下 7 篇（ICBASE 会议误归 TSE、JESTPE 误归 TPEL、ICPE/ECCE Asia 会议误归 TPEL、PEDG 会议误归 TPEL、Proceedings of the ACM on Software Engineering 与 ACM Transactions on Software Engineering and Methodology 误归 TSE、ICWCSG 会议误归 TWC，亦为同名）；Jiayan Wu 名下 2 篇（IEEE Geoscience and Remote Sensing Letters 误归 TGRS、Nature Nanotechnology 期刊误归 TNANO，亦为同名）；Junjie Feng 名下 6 篇（Hindawi Wireless Communications and Mobile Computing 误归 TWC、APEC 会议 2 篇与 IEEE Open Journal of Power Electronics 误归 TPEL、PSSGT 会议误归 TSG、Springer Lecture Notes 书章误归 TMECH；其中 APEC 2 篇与 OJ-PEL 1 篇为本人 Virginia Tech 无线电能传输工作，仅因 venue 不在白名单剔除）；Junxiang Yang 名下 14 篇（PESA 会议 9 篇误归 TPEL、ICIEA 会议 2 篇与 JESTIE 误归 TIE、SGAI/SESG 会议误归 TSG，亦为同名）。非研究剔除 0 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–60 各批次）+ `data/graph.json` papers：DOI 集合 8,548、归一标题 8,566（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 100 篇（Jiawei Guo 11、Jiaxian Chen 20、Jiayan Wu 7、Jieyun Zhang 3、Jilan Lin 2、Jiu Xiong 2、Joe Kennedy 3、Johan Vergauwen 1、Jongchan Woo 2、Joseph Costello 2、Jun-Yu Yang 2、Junjie Feng 9、Junxiang Yang 26、Kailong Zhao 3、Kambiz Samadi 2、Kangsik Kim 2、Katheryn A. Flynn 1、Kota Hatano 2），其中已有重复 31 篇、同名/存疑剔除 32 篇、venue 误归剔除 29 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增 8 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复、`papers_extra.csv` 追加后 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：MWTL 3、CICC 1、IMS 1、ISSCC 1、TIFS 1、VLSI 1。
- 年份：2022 2、2023 3、2024 2、2026 1。
- topic：wireline/optical 3、transceiver/RF 3、analog/mixed-signal 2。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完整抓取。
- 逐 DOI 复核：本批未做抽样复核；8 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Jiawei Guo 998、Jiaxian Chen 939、Jiayan Wu 926、Jieyun Zhang 988、Jilan Lin 455、Jiu Xiong 90、Joe Kennedy 66、Johan Vergauwen 1、Jongchan Woo 248、Joseph Costello 989、Jun-Yu Yang 918、Junjie Feng 471、Junxiang Yang 981、Kailong Zhao 960、Kambiz Samadi 6、Kangsik Kim 91、Katheryn A. Flynn 2、Kota Hatano 3。Jiawei Guo 998、Joseph Costello 989、Jieyun Zhang 988、Junxiang Yang 981 末位顶近 1000，截断风险最高，其净增为下限口径。图内论文未被 venue 候选召回者：Joe Kennedy 的 CICC 2021 与 JSSC 2022、Joseph Costello 的 VLSI 2021、Katheryn A. Flynn 的 TBioCAS 2021、Kota Hatano 的 ISSCC 2021；Johan Vergauwen 的 JSSC 2019 在 2021–2026 窗口外。其余已抓者图内论文均在候选中出现。
- 净增 0 的 13 位（Jiawei Guo、Jiaxian Chen、Jilan Lin、Jiu Xiong、Johan Vergauwen、Jongchan Woo、Joseph Costello、Jun-Yu Yang、Junjie Feng、Junxiang Yang、Kambiz Samadi、Kangsik Kim、Katheryn A. Flynn）均为 venue 候选全部重复或同名/venue 误归剔除，不代表无论文。
