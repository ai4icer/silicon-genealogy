# 芯谱论文覆盖第二十九圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool29.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool29-raw/`（不进公开仓）。

## 选人

避开前二十八圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 32 位，领域计数 pll 32；按稀有度排序全为 pll 单领域，再按入图篇数/姓名序取前 18 位，其中 3 篇 5 位、4 篇 7 位、5 篇 1 位、6 篇 3 位、8 篇 1 位、9 篇 1 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sumit Dash | pll | University College Dublin | 3 | 0 |
| Xinyu Yang | pll | University of Electronic Science and Technology of China | 3 | 0 |
| Yu-Li Hsueh | pll | MediaTek, Hsinchu | 3 | 0 |
| Yuxiao Zhou | pll | Northwestern Polytechnical University | 3 | 0 |
| Yuxuan Sun | pll | University of Electronic Science and Technology of China | 3 | 0 |
| Chih-Ming Hung | pll | MediaTek, Hsinchu City | 4 | 0 |
| Haojie Xu | pll | Zhejiang University | 4 | 0 |
| James Breslin | pll | Analog Devices | 4 | 1 |
| Mingchao Jian | pll | Guangdong University of Technology | 4 | 1 |
| Stefano Tulisi | pll | Analog Devices | 4 | 0 |
| Xueke Cai | pll | Shanghai Jiao Tong University | 4 | 0 |
| Yongjun He | pll | University of Tokyo | 4 | 0 |
| Xiaodong Zhao | pll | Northwestern Polytechnical University | 5 | 0 |
| Chunbing Guo | pll | Guangdong University of Technology | 6 | 4 |
| Dihang Yang | pll | Broadcom Inc., San Jose, CA | 6 | 0 |
| Yuanyuan Cui | pll | Northwestern Polytechnical University | 6 | 2 |
| Xunying Zhang | pll | Northwestern Polytechnical University | 8 | 2 |
| Haoyun Jiang | pll | Peking University | 9 | 0 |

合计净增 **8 篇**（唯一 DOI；逐人合计 10 篇，Yuanyuan Cui 与 Xunying Zhang 共著 TVLSI 2 篇批内重复计）。其余 13 位净增 0（venue 候选依次 Sumit Dash 4、Xinyu Yang 7、Yu-Li Hsueh 3、Yuxiao Zhou 3、Yuxuan Sun 20、Chih-Ming Hung 3、Haojie Xu 4、Stefano Tulisi 3、Xueke Cai 4、Yongjun He 11、Xiaodong Zhao 10、Dihang Yang 5、Haoyun Jiang 7 篇，其中已入图 3/3/3/3/3/2/3/3/4/4/5/5/7 篇、同名存疑剔除 1/4/0/0/15/0/1/0/0/7/4/0/0 篇、venue 误归剔除 0/0/0/0/2/0/0/0/0/0/1/0/0 篇、非研究剔除 0/0/0/0/0/1/0/0/0/0/0/0/0 篇），如实保留在表中。Chunbing Guo 净增 4 篇为本批主体，均为广东工业大学天线/整流方向产出（证据链见消歧）；Mingchao Jian 净增 1 篇署名海南大学、ORCID 与图内一致，合并时机构归属将新增海南大学历史署名。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试；18 位主查询与机构补召回全部完成。未调用 OpenAlex。
- venue 口径同第二十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十八圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Yu-Li Hsueh、Chih-Ming Hung 的连字符 given 须两段全对）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 2 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选逐人 10 篇中机构署名与上表锚一致 5 篇（Chunbing Guo 的 MWTL 2025 与 TAP 2023/2022 署名广东工业大学，其中 MWTL/TAP 2023 两篇 ORCID 与图内一致；Yuanyuan Cui 与 Xunying Zhang 共著 TVLSI 2026 两篇署名西北工业大学且合著者 Haijin Zhang 等为其图内合著圈）。余 5 篇：James Breslin 的 SSCL 2021 无署名，合著者 Michael Keaveney 为其图内直接合著者、作者组含 Robert Bogdan Staszewski 与其图内 UCD/Analog Devices 圈一致；Mingchao Jian 的 TCAS-II 2026 署名海南大学（与锚不同），但 Crossref ORCID 与图内记录完全一致、方向为 TI-ADC 失配校正，按 ORCID 证据入选；Chunbing Guo 的 TAP 2021 无署名，合著者 Gary Zhang 同时出现在其机构署名一致的 TAP 2022/2023 两篇中，证据链闭合。
- 同名/存疑剔除 32 篇：Sumit Dash 的 TCAS-II 2021 微带滤波器 1 篇（无署名，合著者 Ramanand Sagar Sangam、Rakhesh Singh Kshetrimayum 不在图内合著圈，与图内 UCD 振荡器圈无证据链，按存疑剔除，合并时勿直接归入）；Xinyu Yang 4 篇（西安交通大学 TCSVT 2026 姿态估计 1、南京邮电大学 IEEE Sensors Journal 2024 压电俘能 1、中国汽车创新公司 TITS 2025 目标检测 1、长沙理工大学 TGRS 2025 矿体反演 1）；Yuxuan Sun 15 篇（北京交通大学/清华大学通信网络簇 11 篇多带同一 ORCID、西安交通大学 TMECH 2026 触觉传感 1、同济大学 TITS 2025 拥堵检测 1、华中科技大学 TMECH 2026 磁泵 1；另其 TGRS 2023 SAR 目标识别 1 篇虽署名电子科技大学但为信息与通信工程学院、合著者与图内 PLL 圈零重合，同校不同学院按存疑剔除）；Haojie Xu 的 TGRS 2024 遥感视觉定位 1 篇（署名西安电子科技大学）；Yongjun He 7 篇（湖南师范大学/吉首大学零化神经网络 TII 6 篇、哈尔滨工业大学 TCSVT 2026 抑郁估计 1 篇）；Xiaodong Zhao 4 篇（哈尔滨工业大学电力电子 TIE 2024/TPEL 2022 共 2、杭州电子科技大学 TCAS-II 2024 共识控制 1、北方工业大学 TCOM 2026 波束成形 1）。
- venue 误归剔除 5 篇（逐人计）：BioCAS 2025 会议论文 1 篇（container 为 IEEE Biomedical Circuits and Systems Conference，属专题会 T5，不计 TBioCAS 期刊，沿 pool26/27 口径；该篇为 Xiaodong Zhao、Yuanyuan Cui、Xunying Zhang 三人共著，逐人计 3）；Yuxuan Sun 的 IEICE Transactions on Communications 2022 一篇（非 IEEE TCOM）与 IEEE Transactions on Computational Social Systems 2024 一篇（非 TCSI 期刊口径）各 1。年份存疑剔除 0 篇。
- 非研究剔除 2 篇：James Breslin 的 SSCL 2021 Correction 条目 1 篇；Chih-Ming Hung 的 A-SSCC 2023 单作者「Semiconductor Chip Design in a Legoland」1 篇（署名 MediaTek 本人无疑，但为主题演讲式条目、非研究论文，沿 keynote/tutorial 排除口径剔除）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–28 各批次）+ `data/graph.json` papers：DOI 集合 7,225、归一标题 7,288（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 124 篇，其中已有 75 篇剔除（DOI 命中 75、仅标题命中 0）、非研究剔除 2 篇、同名存疑剔除 32 篇、venue 误归剔除 5 篇、年份存疑剔除 0 篇，逐人净增 10 篇、唯一 DOI 8 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订；Mingchao Jian 的 TI-ADC 校正篇因标题含 Timing 落 digital/EDA、TVLSI 两篇容错架构落 analog/mixed-signal，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TAP 3、TVLSI 2、MWTL 1、SSCL 1、TCAS-II 1。
- 年份：2026 3、2025 1、2023 1、2022 1、2021 2。
- topic：analog/mixed-signal 3、transceiver/RF 3、power 1、digital/EDA 1。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；8 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）。
- 主查询精确匹配末位位置：Sumit Dash 117、Xinyu Yang 1000、Yu-Li Hsueh 561、Yuxiao Zhou 984、Yuxuan Sun 978、Chih-Ming Hung 972、Haojie Xu 1000、James Breslin 562、Mingchao Jian 138、Stefano Tulisi 3、Xueke Cai 480、Yongjun He 973、Xiaodong Zhao 999、Chunbing Guo 124、Dihang Yang 29、Yuanyuan Cui 996、Xunying Zhang 58、Haoyun Jiang 822。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Xinyu Yang、Haojie Xu 末位均为 1000，截断风险最高。
- 净增 0 的 13 位为已入图占比较高、同名存疑剔除或非研究剔除，不代表无论文。
