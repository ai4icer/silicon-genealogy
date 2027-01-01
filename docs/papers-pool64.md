# 芯谱论文覆盖第六十四圈（18 位完整，净增 73）

日期：2027-01-02。本批产出 `papers_pool64.csv`（净增 73 篇）与本文件草稿，存私有工作目录待集成；未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand61-papers/`（不进公开仓）。本圈优先补抓第六十三圈 429 截断未抓的 8 位，并续排其后 10 位，18 位全部完成抓取与分析（Renato Negra 机构补召回槽两次 HTTP 500，见下）。

## 选人（当前基线复算队列前 18 位）

基线 `data/graph.json`（学者 23,012）。按第六十三圈口径在当前基线复算（姓名未出现在 pool1–51 文档含早期 batch 文档、且非第五十二至六十三圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 1,991 位），按（last_year 升序、paper_count 升序、姓名升序）排序，均为 2 篇/2022，前 8 位恰为第六十三圈未抓取的 8 位（Po-Hsuan Wei、Pyungwoo Yeon、Qi Li、Remco J. Wiegerink、Renato Negra、Robert Bootsman、Robert Carl Nikolai Pilawa-Podgurski、S.M. Hossein Naghavi），其后为 Sagar R. Kumashi、Sebastian Haesler、Seokchul Lee、Seunghun Bae、Shawn D. Chambers、Shuhan Zhang、Shuliang Wu、Sunghye Park、Swaroop Ghosh、Syed A. Nauroze。贪心同簇去重本批无触发（deferred 0 位）。机构锚（仅作消歧/补召回用，不宣称为其现职）：前 8 位沿用第六十三圈预定锚（Po-Hsuan Wei→Stanford University、Pyungwoo Yeon→Stanford University、Qi Li→Tokyo Institute of Technology、Remco J. Wiegerink→University of Twente、Renato Negra→RWTH Aachen University、Robert Bootsman→Delft University of Technology、Robert Carl Nikolai Pilawa-Podgurski→University of California, Berkeley、S.M. Hossein Naghavi→University of Michigan）；新 10 位为 Sagar R. Kumashi→Georgia Institute of Technology（经 Hua Wang 簇）、Sebastian Haesler→Imec（经 Carolina Mora Lopez/Jan Genoe 簇，其图内 ISSCC/JSSC 2022 署名 imec）、Seokchul Lee→Georgia Institute of Technology（经 John D. Cressler 簇）、Seunghun Bae→Pohang University of Science and Technology（经 Jae-Yoon Sim 簇）、Shawn D. Chambers→IBM（其图内 ISSCC/JSSC 2022 署名 IBM Systems, Rochester, MN）、Shuhan Zhang→University of Texas at Austin（经 David Z. Pan 簇）、Shuliang Wu→Xidian University（经 Yintang Yang/Xiaohua Ma 簇）、Sunghye Park→Pohang University of Science and Technology（经 Jae-Yoon Sim 簇）、Swaroop Ghosh→Pennsylvania State University（其图内 DATE/ICCAD 2022 署名该校）、Syed A. Nauroze→Georgia Institute of Technology（经 Manos M. Tentzeris 簇）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Takuya Fujimura、Tanvi Sharma、Thomas D. Anthopoulos、Tian Yang、Tianao Ding、Troy Beukema、Tsuyoshi Miura、Tugce Kobal、Udit Rawat、Vadim Tsinker、Vladimir Vesely、Weican Wu、Weiqiang Liu、Wesley H. Brigner、Wonho Lee、Xiao Zhang、Xiaoning Zhang、Xiaoran Wang、Xiaoying Wang、Xingchen Shen 等（均为 2 篇/2022）。第五十二至六十三圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Po-Hsuan Wei | analog | Stanford University | 2 | 0 | 完整 |
| Pyungwoo Yeon | power | Stanford University | 2 | 3 | 完整 |
| Qi Li | rf/rfic | Tokyo Institute of Technology | 2 | 1 | 完整 |
| Remco J. Wiegerink | analog | University of Twente | 2 | 1 | 完整 |
| Renato Negra | analog/pll | RWTH Aachen University | 2 | 34 | 主查询完整，机构补召回 500 |
| Robert Bootsman | adc/rf/rfic | Delft University of Technology | 2 | 0 | 完整 |
| Robert Carl Nikolai Pilawa-Podgurski | power | University of California, Berkeley | 2 | 19 | 完整 |
| S.M. Hossein Naghavi | rf/rfic | University of Michigan | 2 | 0 | 完整 |
| Sagar R. Kumashi | analog | Georgia Institute of Technology | 2 | 2 | 完整 |
| Sebastian Haesler | analog | Imec | 2 | 0 | 完整 |
| Seokchul Lee | rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |
| Seunghun Bae | digital/eda | Pohang University of Science and Technology | 2 | 0 | 完整 |
| Shawn D. Chambers | device | IBM | 2 | 0 | 完整 |
| Shuhan Zhang | eda | University of Texas at Austin | 2 | 0 | 完整 |
| Shuliang Wu | analog | Xidian University | 2 | 0 | 完整 |
| Sunghye Park | analog/digital/eda | Pohang University of Science and Technology | 2 | 3 | 完整 |
| Swaroop Ghosh | analog | Pennsylvania State University | 2 | 10 | 完整 |
| Syed A. Nauroze | rf/rfic | Georgia Institute of Technology | 2 | 0 | 完整 |

合计净增 **73 篇**（唯一 DOI 73，逐人合计亦 73，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 37 次请求（含 Renato Negra 机构补召回 500 后补抓 1 次，仍 500），35 次 200、2 次 500、0 次 429；其中 33 个槽位返回满页 1000 条，Sebastian Haesler 机构补召回 45 条、Shawn D. Chambers 机构补召回 8 条。Renato Negra 净增仅主查询口径（其主查询精确匹配末位 183，召回截断风险低）。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第六十三圈。本批新发现并修正四类 container 误归（修正前候选 180 篇，修正后 129 篇，误归 51 篇不入）：APEC/COMPEL 会议与 JESTPE 期刊 container 含 Power Electronics 字样误归 TPEL，改为排除；专题 Transactions 规则收紧为 container 须含 Transactions on（原裸关键词把 ICARM/ICEEMT/APSEC/IGARSS/ISAP 等会议与 IET Power Electronics、Open Journal of Vehicular Technology 等非 Transactions 刊误归 TMECH/TSE/TGRS/TAP/TPEL/TVT）；GLSVLSI container 全称 Great Lakes Symposium on VLSI 不含 GLSVLSI 字样误归 VLSI，改为排除；非 IEEE 的 Wireless Communications/Mobile Computing 裸名刊误归 TWC/TMC，收紧为 Transactions on 全称。后续圈次沿用修正后规则；既有批次若含同类误归，合并时另行审计，本批不回改。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。标题含 Power Factor Correction、Quantum Error Correction 的研究论文不因 correction 字样剔除（本批 1 篇 TPEL 研究论文据此保留；另 1 篇 GLSVLSI 研究论文已随 venue 误归剔除）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 73 篇构成：Renato Negra 34 篇——ESSCIRC/IMS/MWTL/TED/TMTT 2021 起至 SSCL/MWTL 2026，署名 Chair of High Frequency Electronics, RWTH Aachen University 或合著 Muh-Dey Wei/Aniello Franzese/Mohamed Saeed 簇，与其图内 TMTT 2022 署名一致。Robert Carl Nikolai Pilawa-Podgurski 19 篇——IEDM 2021、Nature Electronics 2022、TPEL 2021/2024/2025/2026，ORCID 全程一致、署名 University of California, Berkeley。Swaroop Ghosh 10 篇——DAC 2021、TVLSI 2021 三篇、DATE 2022 两篇、TVLSI 2022、ASP-DAC 2023、TCAD 2023、ASP-DAC 2026，ORCID 一致或署名 Pennsylvania State University、合著 Junde Li/Satwik Kundu 簇。Pyungwoo Yeon 3 篇——IEEE Sensors Journal 2021、TBioCAS 2025/2026，ORCID 与其图内 JSSC 2022 一致，TBioCAS 2025 署名 Stanford University 且合著 Amin Arbabian，TBioCAS 2026 署名 Meta Reality Labs、合著 Amin Arbabian。Sunghye Park 3 篇——DAC 2024 两篇、DATE 2025，均署名 Pohang University of Science and Technology、合著 Dohun Kim/Seokhyeong Kang 簇；其中 DAC 2024 一篇 Crossref ORCID 与另一篇不一致，按署名与合著圈认定同一人，合并时可复核。Sagar R. Kumashi 2 篇——TBioCAS 2021/2022，ORCID 与其图内 JSSC 2021 一致、合著 Hua Wang 簇。Qi Li 1 篇——TMTT 2024 署名 Tokyo Institute of Technology、合著 Jiro Hirokawa/Takashi Tomura，与其图内 JSSC 2022 署名一致。Remco J. Wiegerink 1 篇——IEEE Sensors Journal 2021 无署名信息，合著 Joost C. Lotters 且 Coriolis 主题与其图内 ISSCC/JSSC 一致，据此认定同一人。
- 同名/存疑剔除 9 篇：Qi Li 6 篇（署名 Harbin Institute of Technology (Weihai) 的 TIE 2023、署名 Tsinghua University 的 TNET 2023/2024/2025 与 TIFS 2026、署名 Xi'an Modern Control Technology Research Institute 的 TAES 2026，均非 Tokyo Institute of Technology 本人）；Shuhan Zhang 2 篇（TCAD 2022 合著 Dian Zhou/Xuan Zeng 簇、TMC 2026 署名 Inner Mongolia University，均非 University of Texas at Austin 本人）；Shuliang Wu 1 篇（TGRS 2026 署名 Tongji University，非 Xidian University 本人）。venue 误归剔除 51 篇（规则层，见上）。非研究剔除 4 篇（TPEL Guest Editorial 三篇、ICCAD 2022 Session details 一篇）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–63 各批次）+ `data/graph.json` papers：DOI 集合 8,598、归一标题 8,616（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 129 篇，其中已有重复 43 篇、同名/存疑剔除 9 篇、非研究剔除 4 篇、净增 73 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TPEL 17、TMTT 10、MWTL 8、IMS 7、TBioCAS 4、TVLSI 4、DAC 3、DATE 3、ISCAS 3、ASP-DAC 2、ESSCIRC 2、IEEE Sensors Journal 2、SSCL 2、IEDM 1、JSSC 1、Nature Electronics 1、RFIC 1、TCAD 1、TED 1。
- 年份：2021 18、2022 11、2023 4、2024 17、2025 12、2026 11。
- topic：power 24、transceiver/RF 20、analog/mixed-signal 19、digital/EDA 5、sensor/reference 2、device 2、wireline/optical 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 37 次请求，35 次 200、2 次 500（Renato Negra 机构补召回及补抓）、0 次 429，18 位全部完成分析；Renato Negra 仅主查询口径，机构补召回未成功，其净增为下限口径。
- 逐 DOI 复核：本批未做抽样复核；73 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名，含 Sagar Kumashi、Robert C. N. Pilawa-Podgurski 等变体归一）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Po-Hsuan Wei 635、Pyungwoo Yeon 13、Qi Li 1000、Remco J. Wiegerink 35、Renato Negra 183、Robert Bootsman 13、Robert Carl Nikolai Pilawa-Podgurski 187、S.M. Hossein Naghavi 13、Sagar R. Kumashi 998、Sebastian Haesler 100、Seokchul Lee 7、Seunghun Bae 211、Shawn D. Chambers 19、Shuhan Zhang 981、Shuliang Wu 956、Sunghye Park 51、Swaroop Ghosh 951、Syed A. Nauroze 9。Qi Li 1000 末位顶满、Sagar R. Kumashi 998 与 Shuhan Zhang 981 接近上限，截断风险最高，其净增为下限口径。图内论文召回：15 位图内两篇均在 venue 候选中出现；Qi Li 图内 ISSCC 2021、S.M. Hossein Naghavi 图内 CICC 2021 未在候选中出现（Renato Negra 图内 RFIC 2013 在年份窗外，不计），主查询召回不完备，净增为下限口径。
- 净增 0 的 10 位（Po-Hsuan Wei、Robert Bootsman、S.M. Hossein Naghavi、Sebastian Haesler、Seokchul Lee、Seunghun Bae、Shawn D. Chambers、Shuhan Zhang、Shuliang Wu、Syed A. Nauroze）候选 1–4 篇全重复或同名剔除，不代表无论文；其中 Shuhan Zhang、Shuliang Wu 净增 0 含同名剔除，见方法节。
