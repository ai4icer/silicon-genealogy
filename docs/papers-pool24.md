# 芯谱论文覆盖第二十四圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool24.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool24-raw/`（不进公开仓）。

## 选人

避开前二十三圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 98 位，领域计数 pll 97、analog 49、rf 28，其余领域 0 位；按稀有度排序取 rf 28 位中按入图篇数/姓名序前 18 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Xianghe Meng | analog/pll/rf | Institute of Microelectronics of the Chinese Academy of Sciences | 4 | 0 |
| Yiqing Xu | analog/pll/rf | Institute of Semiconductors, Chinese Academy of Sciences | 4 | 0 |
| Chao-Ching Hung | analog/pll/rf | MediaTek | 5 | 2 |
| Giovanni Steffan | analog/pll/rf | Infineon Technologies | 5 | 0 |
| Keigo Bunsen | analog/pll/rf | Sony Semiconductor Solutions | 5 | 0 |
| Yumeng Yuan | analog/pll/rf | ShanghaiTech University | 5 | 0 |
| Jinge Li | analog/pll/rf | University of Macau | 6 | 0 |
| Sihao Zhang | analog/pll/rf | Peking University | 6 | 0 |
| Yuhao Yang | analog/pll/rf | University of Science and Technology of China | 6 | 0 |
| Agata Iesurum | analog/pll/rf | University of Padova | 7 | 0 |
| Jiawen Chen | analog/pll/rf | University College Dublin | 7 | 4 |
| Rongxin Bao | analog/pll/rf | University of Electronic Science and Technology of China | 7 | 0 |
| Xiangjian Kong | analog/pll/rf | Guangdong University of Technology | 7 | 3 |
| Zhirui Zong | analog/pll/rf | Delft University of Technology（简介另称后转 HKUST (Guangzhou)，见消歧） | 7 | 6 |
| Ningyuan Zhang | analog/pll/rf | Peking University | 8 | 0 |
| Tenghao Zou | analog/pll/rf | Fudan University | 8 | 0 |
| Weidong Zhang | analog/pll/rf | Institute of Microelectronics of the Chinese Academy of Sciences | 8 | 1 |
| Xing Quan | analog/pll/rf | Xidian University | 8 | 4 |

合计净增 **20 篇**（唯一 DOI，逐人合计亦 20 篇）。其余 12 位净增 0（venue 候选依次 Xianghe Meng 5、Yiqing Xu 5、Giovanni Steffan 5、Keigo Bunsen 4、Yumeng Yuan 6、Jinge Li 11、Sihao Zhang 6、Yuhao Yang 19、Agata Iesurum 8、Rongxin Bao 8、Ningyuan Zhang 8、Tenghao Zou 8 篇，其中同名/存疑剔除 1/1/0/0/1/5/0/13/0/1/0/0 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。未调用 OpenAlex（共享额度为 0、无免费 key）。
- venue 口径同第二十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十三圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 1 篇：Xiangjian Kong 的 TCAS-II 2024「RFIC Reuse Techniques to Enable Ultra-Low-Power IoT: A Tutorial」，署名与 ORCID 均与本人一致，仅按 tutorial 口径剔除）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 20 篇中机构署名与上表锚一致 14 篇、其余 6 篇逐类核对保留——Jiawen Chen 入选 4 篇中 2 篇署名 South China University of Technology（ESSCIRC 2023、TCAS-I 2024），其中 TCAS-I 篇 ORCID 与其 University College Dublin 署名 JSSC 2026（图内已入图）及入选 TMTT 2025 篇全为同一值，判定同一人迁至都柏林前的产出（合并时建议更新机构轨迹）；Zhirui Zong 入选 6 篇均署名 Hong Kong University of Science and Technology (Guangzhou)（图内机构锚 Delft University of Technology 为旧署名，图内简介已载其后转 HKUST (Guangzhou)），其中 JSSC 2025 篇 ORCID 与其图内已入图 OJ-SSCS 2026（HKUST (Guangzhou) 署名）及 TCAS-II 2021 篇全为同一值，CICC 2026 篇合著者 Renxu Yang 在图内合著圈，判定同一人。同名/存疑剔除 49 篇：Xianghe Meng 的 TIE 2022 Kelvin 探针显微镜 1 篇（无署名、合著簇与图内微电子所 PLL 簇零重合）；Yiqing Xu 的 IEEE Sensors Journal 2026 STAP 深度网络 1 篇（署名 Beijing Sankuai Technology）；Yumeng Yuan 的水下声学信道 1 篇（署名 Harbin Engineering University）；Jinge Li 的西安电子科技大学天线簇 3 篇（ORCID 与图内澳门大学簇 JSSC 2026 篇不同）与华东师范大学频率综合器/VCO 簇 2 篇（合著簇零重合）；Yuhao Yang 的北京邮电大学滤波器/耦合器簇 13 篇（无一篇署名中国科学技术大学）；Jiawen Chen 的 TMC 2021 车载视频簇 1 篇（ORCID 与本人不同）；Rongxin Bao 的 ISCAS 2023 分支预测器 1 篇（署名同为电子科技大学集成电路与系统研究所，但合著簇与图内簇零重合、无 ORCID 佐证，按存疑剔除）；Weidong Zhang 的上海交通大学/海南大学无人船控制簇、河南/郑州遥感簇、吉林大学传感器网络、NAND Flash、北京超弦存储器 IEDM 等 26 篇（多个 ORCID 互异、无一篇署名微电子所）。拼音同名风险较高者（Jinge Li、Yuhao Yang、Jiawen Chen、Rongxin Bao、Weidong Zhang、Xing Quan）入选篇署名、ORCID 或合著簇逐篇一致后保留（Xing Quan 入选 4 篇 ORCID 全同且与图内已入图篇一致，含 TCOM 2026 MIMO 检测 1 篇）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–23 各批次）+ `data/graph.json` papers：DOI 集合 7,077、归一标题 7,140（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 173 篇，其中已有 103 篇剔除（DOI 命中 103、仅标题命中 0）、非研究剔除 1 篇、同名存疑剔除 49 篇，逐人净增 20 篇、唯一 DOI 20 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版关系（Jiawen Chen 的 RFIC 2024 与 TMTT 2025 同为双模双频功放系列；Zhirui Zong 的 RFIC 2024 与 JSSC 2025 同为 E 波段 FMCW 雷达接收机系列），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：RFIC 4、TCAS-I 3、MWTL 2、TMTT 2、A-SSCC 1、CICC 1、ESSCIRC 1、ISCAS 1、JSSC 1、TCAS-II 1、TCOM 1、TVLSI 1、VLSI 1。
- 年份：2026 6、2025 4、2024 6、2023 4。
- topic：transceiver/RF 6、power 4、analog/mixed-signal 4、PLL 2、VCO/oscillator 2、digital/EDA 2。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；20 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Xianghe Meng 658、Yiqing Xu 997、Chao-Ching Hung 420、Giovanni Steffan 66、Keigo Bunsen 381、Yumeng Yuan 782、Jinge Li 947、Sihao Zhang 929、Yuhao Yang 999、Agata Iesurum 69、Jiawen Chen 962、Rongxin Bao 578、Xiangjian Kong 168、Zhirui Zong 289、Ningyuan Zhang 937、Tenghao Zou 101、Weidong Zhang 998、Xing Quan 926。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yuhao Yang、Weidong Zhang、Yiqing Xu 末位 ≥997，截断风险最高。
- venue 归一误判 1 篇在同名剔除内、未入选：Yumeng Yuan 的 SCOUT 2024 会议因 container 含子串「tcom」（Outcomes）误归 TCOM，合并时勿按候选计数引用。
- 净增 0 的 12 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 6 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
