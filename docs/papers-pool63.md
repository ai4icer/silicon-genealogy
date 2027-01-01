# 芯谱论文覆盖第六十三圈（18 位选人、10 位完整，净增 19）

日期：2027-01-02。本批写 `data/papers_pool63.csv`（净增 19 篇）、本文件，并把 19 行追加到 `data/papers_extra.csv`（7,407→7,426 行数据，追加前已备份）；未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand60-papers/`（不进公开仓）。**429 截断披露**：Crossref 顺序请求至第 21 次（Po-Hsuan Wei 主查询）返回 429，按硬停口径立即停止、不绕行、不重试，故本批仅完成前 10 位的抓取与分析，净增为 10 位口径；未抓取的 8 位见下，待下圈优先补抓（其姓名未列入本批 deferred，下一圈复算时将重新入队前列）。

## 选人（当前基线复算队列前 18 位）

基线 HEAD aed3eb1（Expand59）的 `data/graph.json`（学者 22,871）。按第六十二圈口径在当前基线复算（姓名未出现在 pool1–51 文档含早期 batch 文档、且非第五十二至六十二圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 2,005 位），按（last_year 升序、paper_count 升序、姓名升序）排序，均为 2 篇/2022，恰为第六十二圈余量队列续排。贪心同簇去重：Paul W. Mola、Prem Sinha 与已选 Paul P. Pan 共享图内论文，跳过并记 deferred（见「余量供下圈」），顺延补位至 S.M. Hossein Naghavi。机构锚（仅作消歧/补召回用，不宣称为其现职）：Moon-Kyu Cho→Georgia Institute of Technology（经 John D. Cressler 簇，其图内 TCAS-II 2022 实际署名 Korea National University of Transportation）；Mustafijur Rahman→Intel（经 Abhishek Agrawal/Stefano Pellerano 簇，其图内 ISSCC/JSSC 2022 实际署名 IIT Delhi）；Nasser Kurd→Intel（图内合著簇多位署名 Intel, Hillsboro, OR）；Naveen Kakarla→Imec（其图内 DATE/TVLSI 2022 署名 imec）；Nick Antipa→University of California, Berkeley（经 Laura Waller/Rikky Muller 簇，其图内 JSSC 2022 实际署名 University of California at San Diego）；Ningmei Yu→Institute of Semiconductors, Chinese Academy of Sciences（经 Nanjian Wu/Liyuan Liu 簇，其图内 TCAS-I 2022 两篇实际署名 Xi'an University of Technology）；Paul P. Pan→Roswell Biotechnologies（其图内 ISSCC/TBioCAS 2022 署名该司）；Pei-Yu Lee→National Taiwan University（经 Iris Hui-Ru Jiang 簇，其图内 ASP-DAC 2021/DAC 2022 实际署名 Maxeda Technology Inc/Cadence Design Systems）；Peter Preyler→Johannes Kepler University Linz（经 Mario Huemer/Andreas Springer 簇）；Peter Schvan→STMicroelectronics（经 Andreia Cathelin/Pascal Chevalier 簇，其图内 SSCL 2022 实际署名 Ciena Corporation）。未抓取 8 位的预定机构锚依次为：Po-Hsuan Wei→Stanford University（经 Boris Murmann 簇）、Pyungwoo Yeon→Stanford University（经 Amin Arbabian 簇）、Qi Li→Tokyo Institute of Technology（经 Kenichi Okada/Atsushi Shirane 簇）、Remco J. Wiegerink→University of Twente、Renato Negra→RWTH Aachen University（经 Stefan Heinen/Ralf Wunderlich 簇）、Robert Bootsman→Delft University of Technology（经 Leo C. N. de Vreede/Morteza S. Alavi 簇）、Robert Carl Nikolai Pilawa-Podgurski→University of California, Berkeley（经 Seth R. Sanders 簇）、S.M. Hossein Naghavi→University of Michigan（经 Ehsan Afshari 簇），供下圈补抓沿用。下表「补前入图篇数」为当前 graph `paper_count`，仅列已完成抓取的 10 位。

余量供下圈：本批未抓取的 8 位（Po-Hsuan Wei、Pyungwoo Yeon、Qi Li、Remco J. Wiegerink、Renato Negra、Robert Bootsman、Robert Carl Nikolai Pilawa-Podgurski、S.M. Hossein Naghavi，均为 2 篇/2022）未列入 deferred，下一圈复算时将按排序重新入队并排在余量队列之前，须优先补抓并逐 DOI 查重。其后队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Sagar R. Kumashi、Sebastian Haesler、Seokchul Lee、Seunghun Bae、Shawn D. Chambers、Shuhan Zhang、Shuliang Wu、Sunghye Park、Swaroop Ghosh、Syed A. Nauroze、Takuya Fujimura、Tanvi Sharma、Thomas D. Anthopoulos、Tian Yang、Tianao Ding、Troy Beukema、Tsuyoshi Miura、Tugce Kobal、Udit Rawat、Vadim Tsinker 等（均为 2 篇/2022）。本批 deferred 1 位（Paul W. Mola），另本批 deferred 1 位（Prem Sinha），均与已选 Paul P. Pan 共享图内论文；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十二至六十二圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Moon-Kyu Cho | digital/eda/rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |
| Mustafijur Rahman | rf/rfic | Intel | 2 | 0 | 完整 |
| Nasser Kurd | pll | Intel | 2 | 4 | 完整 |
| Naveen Kakarla | device/digital/eda | Imec | 2 | 0 | 完整 |
| Nick Antipa | analog/serdes | University of California, Berkeley | 2 | 0 | 完整 |
| Ningmei Yu | serdes | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 11 | 完整 |
| Paul P. Pan | analog | Roswell Biotechnologies | 2 | 0 | 完整 |
| Pei-Yu Lee | analog/digital/eda | National Taiwan University | 2 | 1 | 完整 |
| Peter Preyler | analog/pll | Johannes Kepler University Linz | 2 | 0 | 完整 |
| Peter Schvan | adc/pll | STMicroelectronics | 2 | 3 | 完整 |

合计净增 **19 篇**（唯一 DOI 19，逐人合计亦 19，批内无合著重复；10 位完成口径，未抓取 8 位不计）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表/预定锚），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 21 次请求，20 次 200、1 次 429（Po-Hsuan Wei 主查询，硬停后未重试、未换源，其后 8 位两槽均未抓，Po-Hsuan Wei 本人亦未抓）；其中 15 个槽位返回满页 1000 条，其余为 Mustafijur Rahman 机构补召回 33 条、Nasser Kurd 机构补召回 3 条、Naveen Kakarla 机构补召回 26 条、Paul P. Pan 机构补召回 464 条、Peter Schvan 机构补召回 18 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第六十二圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。本批无 container 误归条目。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 19 篇构成：Nasser Kurd 4 篇——ISSCC 2021、JSSC 2022、ISSCC 2025、JSSC 2026，其中 ISSCC 2025/JSSC 2026 署名 Intel, Hillsboro, OR、合著 Hikmet Seha Ozturk/Julian Arenas/Carlos Tokunaga/Visvesh S. Sathe 簇，JSSC 2022 合著 Visvesh S. Sathe 簇。Ningmei Yu 11 篇——IEEE Sensors Journal 2021/2024、TVLSI 2022、TED 2023/2024/2026、TCAS-I 2024/2026 两篇、MWTL 2025、TCAS-II 2025，除 IEEE Sensors Journal 2021 无署名信息外均署名 Xi'an University of Technology，与其图内 TCAS-I 2022 署名一致，2024 年起多篇 ORCID 一致、合著 Yuan Yang/Fengjuan Wang/Zhaonian Yang 簇；IEEE Sensors Journal 2021 合著 Dian Tian 与其 TCAS-I 2024 合著圈重叠，据此认定同一人。Pei-Yu Lee 1 篇——TCAD 2024 署名 Synopsys Inc., Hsinchu，合著 Kevin Kai-Chun Chang/Chun-Yao Chiang/Iris Hui-Ru Jiang 与其图内 DAC 2022 同簇。Peter Schvan 3 篇——IMS 2025、ESSCIRC 2026、RFIC 2026，均署名 Ciena Corporation、合著 Sorin P. Voinigescu 图内簇。
- 同名/存疑剔除 0 篇；venue 误归剔除 0 篇；非研究剔除 0 篇；年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–62 各批次）+ `data/graph.json` papers：DOI 集合 8,579、归一标题 8,597（去 ISSCC session 编号前缀）；10 位 venue 候选逐人合计 41 篇（Moon-Kyu Cho 3、Mustafijur Rahman 2、Nasser Kurd 7、Naveen Kakarla 2、Nick Antipa 2、Ningmei Yu 13、Paul P. Pan 2、Pei-Yu Lee 3、Peter Preyler 2、Peter Schvan 5），其中已有重复 22 篇、同名/存疑剔除 0 篇、venue 误归剔除 0 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增 19 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复、`papers_extra.csv` 追加后 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TCAS-I 3、TED 3、IEEE Sensors Journal 2、ISSCC 2、JSSC 2、ESSCIRC 1、IMS 1、MWTL 1、RFIC 1、TCAD 1、TCAS-II 1、TVLSI 1。
- 年份：2021 2、2022 2、2023 1、2024 4、2025 4、2026 6。
- topic：analog/mixed-signal 5、power 4、sensor/reference 4、digital/EDA 3、transceiver/RF 2、PLL 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 21 次请求，20 次 200、1 次 429，10 位完整抓取、8 位未抓取（Po-Hsuan Wei、Pyungwoo Yeon、Qi Li、Remco J. Wiegerink、Renato Negra、Robert Bootsman、Robert Carl Nikolai Pilawa-Podgurski、S.M. Hossein Naghavi），本批净增不含其产出，下圈须优先补抓（其机构锚已预定，见选人段）。
- 逐 DOI 复核：本批未做抽样复核；19 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠（JSSC 2026 标题中 Vdd 下标剥离后为「V dd」，合并时可人工校订）。
- 主查询精确匹配末位位置：Moon-Kyu Cho 999、Mustafijur Rahman 87、Nasser Kurd 602、Naveen Kakarla 82、Nick Antipa 57、Ningmei Yu 157、Paul P. Pan 0、Pei-Yu Lee 430、Peter Preyler 2、Peter Schvan 10。Moon-Kyu Cho 999 末位顶近 1000，截断风险最高，其净增为下限口径；Paul P. Pan 主查询精确匹配 0（其图内两篇仅由机构补召回召回），主查询召回不完备。10 位图内论文均在 venue 候选中出现。
- 净增 0 的 6 位（Moon-Kyu Cho、Mustafijur Rahman、Naveen Kakarla、Nick Antipa、Paul P. Pan、Peter Preyler）均为 venue 候选全部重复，不代表无论文。
