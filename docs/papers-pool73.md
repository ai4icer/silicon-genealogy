# 芯谱论文覆盖第七十三圈（17 位完整、1 位部分，净增 22）

日期：2027-01-02。本批产出 `papers_pool73.csv`（净增 22 篇）与本文件，未改 graph/site/主表，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第七十二圈「余量供下圈」队列在当前基线复算续排取满 18 位；Heiner Bauer 机构限定补召回两次返回 HTTP 500（主查询完整、无精确匹配），记部分完成，其余 17 位完整，本圈无 429。

## 选人（余量队列在当前基线复算）

基线 `data/graph.json`（学者 24,850、论文 9,239，HEAD f21383b Expand69）。第七十二圈余量队列在当前基线按同排序（last_year、paper_count、姓名升序）复算，18 位均为 2 篇/2023、有简介、领域标签非空，姓名未出现在既往 pool 已选表：Haotian Lan、Haw Yang、Hazem Mohammed、He Zhu、Heiner Bauer、Heng-Shuang Zhang、Honglong Li、Hongxin Tang、Hongying Wang、Hoyeon Cho、Hsiu-Hsien Ting、Hu He、Hugh T. Blair、Hyongmin Lee、Hyungil Chae、Imam Al Razi、Ioannis A. Papistas、Irina Alam。18 位彼此不共享任一图内论文，无同簇去重跳过（Heiner Bauer 与第七十二圈 Florian Kelber、Hu He 与 Hanwen Gong、Hugh T. Blair 与 Garrett J. Blair、Imam Al Razi 与 H. Alan Mantooth 的同篇关系均为跨圈，不触发本批去重）。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Haotian Lan→Xidian University（经 Zhangming Zhu 簇，图内与本批候选署名一致）、Haw Yang→Princeton University（经 Kaushik Sengupta 簇，图内署名 Princeton University 化学系一致）、Hazem Mohammed→Shanghai Jiao Tong University（经 Guoxing Wang 簇，图内署名一致）、He Zhu→Xidian University（经 Lisheng Chen 簇推定有误，图内 EDL 2022 与本批论文实际署名 University of Technology Sydney/CSIRO，见方法节）、Heiner Bauer→Technische Universitaet Dresden（经 Christian Mayr 簇推定，机构限定查询两次 500 未验证）、Heng-Shuang Zhang→Xidian University（经 Xiao-Hua Ma/Yue Hao 簇推定，图内论文实际署名 China Academy of Space Technology (Xi'an)）、Honglong Li→Institute of Semiconductors, Chinese Academy of Sciences（经 Liyuan Liu/Nanjian Wu 簇，图内署名一致）、Hongxin Tang→University of Electronic Science and Technology of China（经 Huizhen Jenny Qian/Xun Luo 簇，图内与本批早期论文署名一致，2026 年论文署名 Shenzhen University）、Hongying Wang→University College Dublin（经 Robert Bogdan Staszewski 簇，图内署名 University College Dublin/Equal1 Labs）、Hoyeon Cho→Seoul National University（经 Deog-Kyoon Jeong 簇，图内署名一致）、Hsiu-Hsien Ting→MediaTek（图内 RFIC 2023 署名 MediaTek Inc. 一致）、Hu He→Tsinghua University（经 Huaqiang Wu 簇，图内与本批论文署名一致）、Hugh T. Blair→University of California, Los Angeles（经 Jason Cong 簇，图内署名 UCLA 心理学系一致）、Hyongmin Lee→Samsung Electronics（图内署名一致）、Hyungil Chae→Korea Advanced Institute of Science and Technology（经 SeongHwan Cho 簇推定有误，本批论文实际署名 Konkuk University）、Imam Al Razi→University of Arkansas（经 H. Alan Mantooth 簇，图内署名一致）、Ioannis A. Papistas→imec（经 Arindam Mallik/Diederik Verkest 簇，图内署名 imec 一致）、Irina Alam→University of California, Los Angeles（经 Puneet Gupta 簇，图内与本批论文署名一致）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：按同排序（同簇去重规则对下批已选者重新执行）在 Irina Alam 之后续排前列为 Jack Kee Yong、Jae-Young Ko、Jake Whinnery、James A. Greer、Jaro De Roose、Jaykant Timbadiya、Jeongkwang Lee、Jia Xing Sun、Jiangbo Wei、Jiangmin Gu、Jiangwei Zhang、Jianming Tong、Jiaqi Yu、Jim Bartels、Jim Zhou（与本圈 Hugh T. Blair 同篇两篇，下圈若选 Hugh T. Blair 同簇者须按规则跳过并记 deferred）、Jin-Xu Xu、Jingcun Liu、John G. Hayes、Jonathan E. Proesel、Jongbaeg Kim、Joon-Mo Yoo 等（均为 2 篇/2023，当前基线复算）；Jiahui Yuan、Jiajie Tang 已在往圈选过、跳过不重选，Huan Nguyen 为第五十圈 deferred 未重新入队；Gregory Szczeszynski（3 篇/2023）、Debjyoti Bhattacharjee（3 篇/2023）、Diederik Verkest（5 篇/2023）在 2 篇队列之后，Hayk Gevorgyan（3 篇/2026）更后。本圈无同簇 deferred；第五十二至七十二圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Haotian Lan | adc | Xidian University | 2 | 0 | 完整 |
| Haw Yang | rf/rfic | Princeton University | 2 | 0 | 完整 |
| Hazem Mohammed | analog | Shanghai Jiao Tong University | 2 | 0 | 完整 |
| He Zhu | analog | Xidian University | 2 | 3 | 完整 |
| Heiner Bauer | digital/eda/rf/rfic | Technische Universitaet Dresden | 2 | 0 | 部分（机构限定两次 HTTP 500） |
| Heng-Shuang Zhang | device/rf/rfic | Xidian University | 2 | 0 | 完整 |
| Honglong Li | digital/eda | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 0 | 完整 |
| Hongxin Tang | analog | University of Electronic Science and Technology of China | 2 | 5 | 完整 |
| Hongying Wang | analog/device | University College Dublin | 2 | 0 | 完整 |
| Hoyeon Cho | rf/rfic/serdes | Seoul National University | 2 | 0 | 完整 |
| Hsiu-Hsien Ting | pll | MediaTek | 2 | 0 | 完整 |
| Hu He | digital/eda | Tsinghua University | 2 | 1 | 完整 |
| Hugh T. Blair | digital/eda | University of California, Los Angeles | 2 | 0 | 完整 |
| Hyongmin Lee | power | Samsung Electronics | 2 | 0 | 完整 |
| Hyungil Chae | adc | Korea Advanced Institute of Science and Technology | 2 | 11 | 完整 |
| Imam Al Razi | power | University of Arkansas | 2 | 0 | 完整 |
| Ioannis A. Papistas | digital/eda | imec | 2 | 1 | 完整 |
| Irina Alam | digital/eda | University of California, Los Angeles | 2 | 1 | 完整 |

合计净增 **22 篇**（唯一 DOI 22，逐人合计亦 22，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒，与本轮 DOI 逐篇补核串行共用同一 Crossref 预算。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位，共发出 37 次请求（含 Heiner Bauer 机构限定失败后在 DOI 补核完成后重试 1 次），35 次 200、2 次 HTTP 500（均为 Heiner Bauer 机构限定）、0 次 429；35 个成功槽位中 33 个返回满页 1000 条（Hsiu-Hsien Ting 机构限定 64 条、Ioannis A. Papistas 机构限定 23 条为全量）。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十二圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批无 venue 误归。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认、连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk/live demonstration 等非研究条目。本批两处姓名误匹配已人工剔除（见下）：连字符名 Heng-Shuang Zhang 被「Shuang Zhang」误命中、Hyongmin Lee 被首字母「H. C. Lee」误命中，脚本匹配规则的这两处宽松口径不作证据。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 22 篇构成：Hyungil Chae 11 篇——A-SSCC 3、TCAS-II 3、JSSC 2、CICC/ISCAS/TCAS-I 各 1，2021–2026，署名 Konkuk University、ORCID 0000-0002-8550-005X 与其图内 JSSC 2023 一致、合著 Jonghyun Kim/Seungjun Song/Jihyun Baek 簇全程一致。Hongxin Tang 5 篇——TCAS-II 2022、ISSCC 2025、ISSCC 2026、JSSC 2026、TMTT 2026，署名 University of Electronic Science and Technology of China（2026 年两篇署名 Shenzhen University）、ORCID 0000-0001-7225-1309 与其图内 JSSC 2023 一致、合著 Bingzheng Yang/Xun Luo 簇全程一致。He Zhu 3 篇——TCAS-II 2021、TAP 2023、TAP 2025，ORCID 0000-0002-5157-8457 与其图内 EDL 2022 一致、署名 University of Technology Sydney/CSIRO、合著 Y. Jay Guo/Yue-Nian Chen/Can Ding 簇一致。Hu He 1 篇——TVLSI 2025，署名 Tsinghua University、ORCID 0000-0003-3239-430X 与其图内 TCAS-I 2023 一致。Ioannis A. Papistas 1 篇——ISCAS 2021，合著 Debjyoti Bhattacharjee/Stefan Cosemans/Peter Debacker/Diederik Verkest 簇与其图内 DIANA 两篇一致（Crossref 作者表记 Ioannis Papistas、Arindam Maliik，入 CSV 目标作者用 canonical 名、其余按 Crossref 原样）。Irina Alam 1 篇——TCAD 2023，署名 University of California, Los Angeles、ORCID 0000-0002-7927-8405 与其图内 TED 2023 一致、合著 Puneet Gupta 簇一致。
- 同名/存疑/误匹配剔除 12 篇：He Zhu 6 篇（侧扫声呐图像分割 IEEE Sensors Journal 2021 无 ORCID/署名与图内本人无交集、服务器容器系统 TPDS 2025 ORCID 0000-0003-0103-220X 为另一人、超导 Josephson 混频器/MMIC/移相器 IMWS-AMP 2026 三篇署名 CSIRO/Charles Darwin University 但无 ORCID 且合著圈与天线方向本人无交集存疑剔除、Tarim University 的 RIS 安全传输 TVT 2026）；Heng-Shuang Zhang 3 篇（均为「Shuang Zhang」误匹配：Shanghai Jiao Tong University 的 TMC 2024、University of Science and Technology Beijing 的 TAES 2026、Hebei Normal University 的 TIFS 2026，三篇 ORCID 互不相同且均非本人 0000-0003-1989-9020）；Honglong Li 1 篇（Beijing University of Chemical Technology 机械故障诊断 IEEE Sensors Journal 2026，与图内本人方向/合著圈无交集）；Hu He 1 篇（Central South University 的 SiC MOSFET 退化 TED 2026，ORCID 0000-0002-4199-027X 非本人）；Hyongmin Lee 1 篇（Samsung Foundry 的 IEDM 2025 STT-MRAM，作者表仅「H. C. Lee」首字母误匹配、无 Hyongmin Lee 全名）。非研究剔除 2 篇（He Zhu 名下 TED 2021 Corrections、Hongxin Tang 的 JSSC 2026 Corrections）。venue 误归剔除 0 篇，年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–72 各批次）+ `data/graph.json` papers：DOI 集合 9,187、归一标题 9,246（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 65 篇，其中已有重复 29 篇、同名/存疑/误匹配剔除 12 篇、非研究剔除 2 篇、净增逐人合计 22 篇（唯一 DOI 22）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TCAS-II 5、A-SSCC 3、JSSC 3、ISCAS 2、ISSCC 2、TAP 2、CICC 1、TCAD 1、TCAS-I 1、TMTT 1、TVLSI 1。
- 年份：2021 3、2022 3、2023 3、2024 4、2025 5、2026 4。
- topic：ADC/DAC 8、transceiver/RF 8、digital/EDA 6。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 37 次请求（含 1 次重试），35 次 200、2 次 HTTP 500、0 次 429。17 位完整；Heiner Bauer 部分完成——主查询完整但 1000 条内无 given+family 精确匹配（其图内 CICC 2023/TBioCAS 2022 均未召回），机构限定补召回两次 HTTP 500，未完部分如实披露，下圈可优先补查其机构限定一槽。
- 逐 DOI 复核：本批未做抽样复核；22 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Haotian Lan 352、Haw Yang 872、Hazem Mohammed 905、He Zhu 983、Heiner Bauer 无精确匹配、Heng-Shuang Zhang 996、Honglong Li 962、Hongxin Tang 580、Hongying Wang 993、Hoyeon Cho 233、Hsiu-Hsien Ting 456、Hu He 973、Hugh T. Blair 908、Hyongmin Lee 944、Hyungil Chae 28、Imam Al Razi 35、Ioannis A. Papistas 12、Irina Alam 420。Heng-Shuang Zhang 996、Hongying Wang 993、He Zhu 983 接近满页上限，截断风险最高，其净增为下限口径。图内论文召回：He Zhu 的图内 TCAS-I 2023、Heiner Bauer 的图内两篇、Hoyeon Cho 的 ISSCC 2023、Ioannis A. Papistas 的 ISSCC 2022、Irina Alam 的 DAC 2021 未在 venue 候选中出现（Hsiu-Hsien Ting 的 ISSCC 2020 在窗口外），其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 11 位（Haotian Lan、Haw Yang、Hazem Mohammed、Heng-Shuang Zhang、Honglong Li、Hongying Wang、Hoyeon Cho、Hsiu-Hsien Ting、Hugh T. Blair、Hyongmin Lee、Imam Al Razi）候选 1–5 篇全重复或同名/误匹配剔除，不代表无论文，见方法节。
