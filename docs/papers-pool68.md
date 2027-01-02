# 芯谱论文覆盖第六十八圈（18 位完整，净增 51）

日期：2027-01-02。本批产出 `papers_pool68.csv`（净增 51 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十七圈「余量供下圈」队列在当前基线复算，3 位因同簇去重跳过并以队列续排替补，18 位全部完成抓取与分析。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 23,740、论文 8,875，HEAD 98824f1 Expand64）。第六十七圈余量队列前 18 位（Dan Wang、David Moore、Desmond A. Kirkpatrick、Fatemeh Aghlmand、Friedemann Zenke、Hyung-Min Lee、Jaehyun Park、Jeffrey Fredenburg、Katie Neilson、Kourosh Hakhamaneshi、Lauren Hoang、Lixue Xia、Min Xie、Ming Jin、Minsik Cho、Ning Wang、Pieter Abbeel、Pouyan Keshavarzian）复算：18 位均为有简介、领域标签非空、入图 1 篇、last_year 2023、姓名未出现在既往 pool 文档，全部符合薄覆盖口径；其中 Jeffrey Fredenburg 与 David Moore 同篇（CICC 2023）、Min Xie 与 Dan Wang 同篇（IMS 2023）、Pieter Abbeel 与 Kourosh Hakhamaneshi 同篇（TCAD 2023），按同簇去重规则跳过并记为 deferred。替补按同排序（last_year、paper_count、姓名升序）队列在 Pouyan Keshavarzian 之后续排、同簇去重后取前 3 位：Roberto Passerone、Ruocheng Wang、Stefano Michelis（均为 1 篇/2023，有简介、领域标签非空、姓名未出现在既往 pool 文档）；续排首位 Richard M. Murray 与本批 Fatemeh Aghlmand 同篇（JSSC 2023），同簇去重跳过并记为 deferred。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Dan Wang→Xidian University（经 Xiaohua Ma/Yue Hao 簇）、David Moore→Movellus（图内 CICC 2023 署名 Movellus Inc.，一致）、Desmond A. Kirkpatrick→Intel Labs（图内 ASP-DAC 2023 署名一致）、Fatemeh Aghlmand→California Institute of Technology（经 Azita Emami 簇，图内 JSSC 2023 署名一致）、Friedemann Zenke→Forschungszentrum Jülich（推定，本批 DAC 2024 实际署名 Friedrich Miescher Institute for Biomedical Research, Basel）、Hyung-Min Lee→Samsung Electronics（经 Jongwoo Lee 簇推定，图内 TPEL 2023 与本批论文实际署名均为 Korea University）、Jaehyun Park→Pohang University of Science and Technology（经 Jae-Yoon Sim 簇，图内 VLSI 2023 署名 POSTECH，一致）、Katie Neilson→imec（经图内 IEDM 2023 合著簇推定）、Kourosh Hakhamaneshi→University of California, Berkeley（经 Vladimir Stojanovic 簇推定，图内 TCAD 2023 实际署名 Intel AI Labs）、Lauren Hoang→Stanford University（图内 TED 2023 署名一致）、Lixue Xia→Tsinghua University（经 Yu Wang/Huazhong Yang 簇推定，图内 TCAD 2023 实际署名 Alibaba Group）、Ming Jin→Institute of Semiconductors, Chinese Academy of Sciences（经 Jian Liu/Nanjian Wu 簇推定，图内 ISCAS 2023 实际署名 Peking University）、Minsik Cho→University of Michigan（经 David T. Blaauw 簇推定，图内 JSSC 2023 与本批论文实际署名均为 Sungkyunkwan University）、Ning Wang→Xidian University（经 Xiaohua Ma/Yue Hao 簇推定，图内 EDL 2023 实际署名 Northwestern Polytechnical University）、Pouyan Keshavarzian→EPFL（图内 JSSC 2023 署名一致）、Roberto Passerone→University of Trento（经 Davide Brunelli 簇，图内 TCAD 2023 署名一致）、Ruocheng Wang→University of California, Berkeley（经 Vladimir Stojanovic 簇，图内 ESSCIRC 2023 署名 UC Berkeley，一致）、Stefano Michelis→University of Udine（经 Stefano Saggini 簇推定，图内 TPEL 2023 实际署名 CERN）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Stephen Weinreich、Suhong Moon、Tzu-Chien Hsueh、Xiangyu Chen、Yan Zhuang、Yi-En Hsu、Young-Kyu Choi、Yuhan Wen、Yun Heo、A. Serdar Yonar、Abhishek Ray、Aditya Iyer、Adrian Ildefonso、Aishwarya Gunaputi Sreenivasulu、Akira Matsuoka、Alain Gravel、Alessandro Catania、Alex J. Hanson 等（Stephen Weinreich 至 Yun Heo 为 1 篇/2023，其后为 2 篇/2023，当前基线复算）。本圈同簇 deferred（Jeffrey Fredenburg、Min Xie、Pieter Abbeel、Richard M. Murray）与第五十二至六十六圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Dan Wang | device | Xidian University | 1 | 0 | 完整 |
| David Moore | trx | Movellus | 1 | 0 | 完整 |
| Desmond A. Kirkpatrick | eda | Intel Labs | 1 | 0 | 完整 |
| Fatemeh Aghlmand | analog | California Institute of Technology | 1 | 1 | 完整 |
| Friedemann Zenke | digital/eda | Forschungszentrum Jülich | 1 | 1 | 完整 |
| Hyung-Min Lee | analog | Samsung Electronics | 1 | 42 | 完整 |
| Jaehyun Park | digital/eda | Pohang University of Science and Technology | 1 | 0 | 完整 |
| Katie Neilson | device | imec | 1 | 0 | 完整 |
| Kourosh Hakhamaneshi | serdes | University of California, Berkeley | 1 | 0 | 完整 |
| Lauren Hoang | device | Stanford University | 1 | 0 | 完整 |
| Lixue Xia | digital | Tsinghua University | 1 | 0 | 完整 |
| Ming Jin | trx | Institute of Semiconductors, Chinese Academy of Sciences | 1 | 0 | 完整 |
| Minsik Cho | eda | University of Michigan | 1 | 3 | 完整 |
| Ning Wang | device | Xidian University | 1 | 0 | 完整 |
| Pouyan Keshavarzian | serdes | EPFL | 1 | 0 | 完整 |
| Roberto Passerone | eda | University of Trento | 1 | 3 | 完整 |
| Ruocheng Wang | serdes | University of California, Berkeley | 1 | 0 | 完整 |
| Stefano Michelis | power | University of Udine | 1 | 1 | 完整 |

合计净增 **51 篇**（唯一 DOI 51，逐人合计亦 51，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 31 个槽位返回满页 1000 条，David Moore 机构补召回 1 条、Desmond A. Kirkpatrick 机构补召回 15 条、Friedemann Zenke 机构补召回 9 条、Katie Neilson 机构补召回 3 条、Pouyan Keshavarzian 机构补召回 7 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十七圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批未发现 venue 误归。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认；连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。Friedemann Zenke 的 DAC 2024「Invited: Achieving PetaOps/W Edge-AI Processing」为 4 页 proceedings-article（非 keynote/forum 条目），按研究条目计入并在此披露。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 51 篇构成：Hyung-Min Lee 42 篇——CICC/ISCAS 2021 至 ISSCC/JSSC/TBioCAS 2026，署名 Korea University（School of Electrical Engineering）、ORCID 0000-0003-1191-3553 与其图内 TPEL 2023 全程一致、合著 Hyunjun Park/Woojoong Jung/Hyun-Su Lee 簇（CICC 2021 与 ISCAS 2021 无署名/ORCID，合著 Minjae Kim/Hyun-Su Lee/Chae-Hyun Kim 与方向一致，认定为本人）。Minsik Cho 3 篇——TCAS-I/A-SSCC 2022、CICC 2025，署名 Sungkyunkwan University、合著 Donguk Seo/Yoonmyung Lee 簇。Roberto Passerone 3 篇——IEEE Sensors Journal/TCAD 2024、TCAS-I 2026，署名 University of Trento、ORCID 0000-0001-6315-1023 与其图内 TCAD 2023 一致。Fatemeh Aghlmand 1 篇——Nature Electronics 2023，合著 Saransh Sharma/Azita Emami 簇。Friedemann Zenke 1 篇——DAC 2024（见上），署名 Friedrich Miescher Institute for Biomedical Research、ORCID 0000-0003-1883-644X、合著 Manil Dev Gomony/Said Hamdioui 簇与其图内 DATE 2023 一致。Stefano Michelis 1 篇——TPEL 2021，ORCID 0000-0003-3102-8797 与其图内 TPEL 2023 一致、合著 Giacomo Ripamonti/Stefano Saggini 簇。
- 同名/存疑剔除 60 篇：Ming Jin 24 篇（署名 Beijing University of Chemical Technology 微波黑体/天线近场方向 TAP/TGRS 共 10 篇、Ningbo University 谱感知/定位方向 Sensors/TWC/TAES/TVT 共 9 篇、Hefei University of Technology 跨模态检索 TCSI 2 篇、Virginia Tech 电力系统 TIFS/TSG 2 篇、Nanyang Technological University 波束形成 TAES 1 篇，均非图内 ISCAS 2023 硅光发射机本人，ORCID 亦各异）；Ning Wang 17 篇（控制/海事、东南大学 SiC MOSFET、重庆大学通信、西安电子科技大学视频理解、Naval Aviation University 无人机、地球物理反演等多个同名簇，均非图内 EDL 2023 黑磷忆阻器本人）；Jaehyun Park 12 篇（Pukyong National University 雷达通信 3 篇、Kwangwoon University SRAM 2 篇、Samsung Electronics 放大器/CFET/SRAM 3 篇、POSTECH 触觉接口 TII 1 篇、University of Ulsan LLM 加速 DAC/TCAD 3 篇，均非图内 VLSI 2023 POSTECH 深度学习处理器本人）；Dan Wang 6 篇（Xidian University 推荐系统/联邦学习/变化检测/编码方向 TKDE/TMC/TGRS/TCOM 5 篇及 TVT 2022 编队控制 1 篇，合著圈与图内 IMS 2023 SiC 器件簇无交集、ORCID 互不一致，非本人）；Ruocheng Wang 1 篇（署名 Zhejiang University of Technology 电机控制 TPEL 2025，非 UC Berkeley 本人）。venue 误归剔除 0 篇，非研究剔除 0 篇，年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–67 各批次）+ `data/graph.json` papers：DOI 集合 8,823、归一标题 8,841（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 126 篇，其中已有重复 15 篇、同名/存疑剔除 60 篇、净增逐人合计 51 篇（唯一 DOI 51）。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 9、CICC 6、ISSCC 6、TBioCAS 6、TCAS-I 4、A-SSCC 3、TPEL 3、VLSI 3、IEEE Sensors Journal 2、TCAS-II 2、DAC 1、ESSCIRC 1、ISCAS 1、Nature Electronics 1、SSCL 1、TCAD 1、TIE 1。
- 年份：2021 3、2022 6、2023 10、2024 11、2025 14、2026 7。
- topic：power 18、transceiver/RF 10、analog/mixed-signal 7、digital/EDA 5、sensor/reference 3、ADC/DAC 3、device 2、VCO/oscillator 2、PLL 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；51 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Dan Wang 1000、David Moore 643、Desmond A. Kirkpatrick 660、Fatemeh Aghlmand 197、Friedemann Zenke 790、Hyung-Min Lee 896、Jaehyun Park 987、Katie Neilson 0、Kourosh Hakhamaneshi 57、Lauren Hoang 715、Lixue Xia 957、Ming Jin 985、Minsik Cho 249、Ning Wang 1000、Pouyan Keshavarzian 608、Roberto Passerone 83、Ruocheng Wang 313、Stefano Michelis 124。Dan Wang 与 Ning Wang 1000（满页截断）、Jaehyun Park 987、Ming Jin 985 接近上限，截断风险最高，其净增为下限口径。图内论文召回：窗口内图内论文除 Dan Wang 的 IMS 2023、Friedemann Zenke 的 DATE 2023 与 Katie Neilson 的 IEDM 2023 未在 venue 候选中出现外，其余均出现，主查询召回不完备，净增为下限口径。Katie Neilson 两槽位精确匹配均为 0（机构补召回返回 Kathryn M. Neilson 的 ACS Nano 2024 一篇，疑为同一人的全名变体，但按 given+family 精确匹配口径未计入，其净增为下限口径）。
- 净增 0 的 12 位（Dan Wang、David Moore、Desmond A. Kirkpatrick、Jaehyun Park、Katie Neilson、Kourosh Hakhamaneshi、Lauren Hoang、Lixue Xia、Ming Jin、Ning Wang、Pouyan Keshavarzian、Ruocheng Wang）候选 0–25 篇全重复或同名剔除，不代表无论文；其中 Dan Wang、Jaehyun Park、Ming Jin、Ning Wang、Ruocheng Wang 净增 0 含同名剔除，见方法节。
