# 芯谱论文覆盖第二十六圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool26.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool26-raw/`（不进公开仓）。

## 选人

避开前二十五圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位（候选池 80 位，领域计数 pll 80、analog 20、device 4、digital 1、eda 1、adc 1；按稀有度排序取 digital/eda 与 adc 各 1 位、device 4 位全取，再取 analog 中按入图篇数/姓名序前 12 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Baekmin Lim | digital/eda/pll | Samsung Electronics | 2 | 0 |
| Seung-Chul Lee | adc/pll | Electronics and Telecommunications Research Institute | 2 | 1 |
| C. Baks | device/pll | IBM T. J. Watson Research Center | 2 | 3 |
| D. Frolov | device/pll | IBM T. J. Watson Research Center | 2 | 0 |
| D. Underwood | device/pll | IBM T. J. Watson Research Center | 2 | 1 |
| P. Rosno | device/pll | IBM Systems | 2 | 1 |
| Seungjae Lee | analog/pll | Seoul National University | 3 | 0 |
| Huanyu Ren | analog/pll | University of Tokyo | 5 | 0 |
| Junseok Lee | analog/pll | Korea Advanced Institute of Science and Technology | 5 | 0 |
| Zhaoyu Zhang | analog/pll | Institute of Semiconductors, Chinese Academy of Sciences | 5 | 0 |
| Damiano Fagotti | analog/pll | Politecnico di Milano | 6 | 0 |
| Kaihang Wang | analog/pll | Fudan University | 6 | 0 |
| Yixi Li | analog/pll | Institute of Semiconductors, Chinese Academy of Sciences | 6 | 0 |
| Yongqi Hu | analog/pll | ShanghaiTech University | 6 | 0 |
| Tongde Huang | analog/pll | Nanjing University of Science and Technology | 7 | 9 |
| Wen Wu | analog/pll | Nanjing University of Science and Technology | 7 | 82 |
| Suneui Park | analog/pll | Korea Advanced Institute of Science and Technology | 9 | 0 |
| Yang Zhao | analog/pll | Shanghai Jiao Tong University | 10 | 18 |

合计净增 **105 篇**（唯一 DOI；逐人合计 115 篇，差额为 IBM 三人共著 DATE 2022 一篇计 3 次、Tongde Huang 与 Wen Wu 共著 8 篇各计一次）。其余 10 位净增 0（venue 候选依次 Baekmin Lim 3、D. Frolov 10、Seungjae Lee 5、Huanyu Ren 6、Junseok Lee 6、Zhaoyu Zhang 8、Damiano Fagotti 5、Kaihang Wang 6、Yixi Li 6、Suneui Park 8 篇，其中已入图 3/6/3/5/5/5/5/6/6/8 篇、同名存疑剔除 0/3/1/1/1/3/0/0/0/0 篇、venue 误归剔除 0/1/1/0/0/0/0/0/0/0 篇），如实保留在表中。Wen Wu 净增 82 篇为本批主体：图内仅 7 篇（PLL/VCO 簇），Crossref 核出其南京理工大学微波/天线方向同 ORCID 大批顶刊产出，见消歧。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试（首轮进程在 14 个请求后被终止，其后分批续跑剩余 22 个、已完成查询未重复发出）；18 位主查询与机构补召回全部完成。未调用 OpenAlex。
- venue 口径同第二十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十五圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批候选 container 逐一核对，子串误归 11 篇已剔除（见下），未入选。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；图内仅首字母者（C. Baks、D. Frolov、D. Underwood、P. Rosno）given 按首字母匹配、再逐篇核机构署名与合著圈；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批非研究剔除 0 篇；Yang Zhao 的 BioCAS 2025 Review 一篇已按 venue 误归剔除、未重复计数）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。入选 115 篇（逐人计）中机构署名与上表锚一致 112 篇，其余 3 篇逐类核对保留：Seung-Chul Lee 的 SSCL 2026 篇署名 Shanghai Formula Microelectronics，合著者 Jiazhen Ni、Minqing Cai、Chen Chen、Xiang Gao 4 人均为其图内直接合著者，判定同一人（合并时建议补机构轨迹）；Tongde Huang 的 MWTL 2021 篇无署名信息，ORCID 与其图内已入图篇同一值且合著者 Hanzhang Cao、Wen Wu 在图内合著圈；Wen Wu 的 TSP 2022 篇无署名信息，ORCID 与其图内已入图篇同一值。Wen Wu 入选 82 篇中 76 篇 ORCID 与图内已入图 4 篇全为同一值（0000-0001-6942-0589），余 6 篇无 ORCID 但署名南京理工大学且合著者含图内合著圈成员（Tongde Huang/Jin Jin/Hanzhang Cao）或与 ORCID 篇合著者重合（Wei Kang、Ruoyu Zhang、Guangyi Chen）。Yang Zhao 入选 18 篇全署名上海交通大学，其中 16 篇合著者含 Yong Lian/Yongfu Li/Qiao Cai/Xinzi Xu 等图内合著圈成员，余 2 篇中 1 篇 TCAS-II 2024 的 ORCID 与图内已入图篇同一值、1 篇 ISCAS 2024 带隙基准署名微纳电子学系（与其图内机构同系）保留并在此披露。IBM 三人入选篇 given 分别为 Chris/Christian（C. Baks）、Devin（D. Underwood）、Pat（P. Rosno），均署名 IBM 且合著圈与图内 cryo-CMOS 簇一致。
- 同名/存疑剔除 39 篇：D. Frolov 的 Intel GaN 簇 3 篇（署名 Intel、合著簇零重合）；Seungjae Lee 的 JSSC 2021 NAND Flash 1 篇（无署名、合著簇零重合）；Huanyu Ren 的 IEEE Sensors Journal 2025 荧光适体传感器 1 篇（署名牡丹江医学院）；Junseok Lee 的 TAES 2025 O-RAN/NTN 1 篇（署名韩国大学）；Zhaoyu Zhang 的北航编队控制簇 2 篇与空军工程大学 UAV 簇 1 篇；Yongqi Hu 的 TAP 2026 微带天线 1 篇（署名中山大学深圳校区）；Wen Wu 的 Wen-Jing Wu 杭州簇 19 篇（given 为 Wen-Jing、ORCID 不同）、哈尔滨工业大学（深圳）/鹏城实验室簇 5 篇、南京邮电大学 GPU 密码簇 2 篇、Wen-Chun Wu（成功大学）1 篇、Wen-Rong Wu（阳明交通大学）1 篇；Yang Zhao 的 TAES 2025 四旋翼控制 1 篇（署名青岛大学、ORCID 不同）。
- venue 误归剔除 11 篇：Yang Zhao 的 BioCAS 会议论文 8 篇（container 为 IEEE Biomedical Circuits and Systems Conference，属专题会 T5，不计 TBioCAS 期刊，含 Review 1 篇）；Wen Wu 与 Seungjae Lee 的 IEICE Transactions on Communications 各 1 篇（非 IEEE TCOM）；D. Frolov 的俄文文学期刊 1 篇（container 含子串「tii」误归 TII）。年份存疑剔除 1 篇：Tongde Huang 的 JEDS 频率三倍器（DOI 后缀 2016、Crossref published-print 记 2024，疑注册库年份错误，按存疑剔除，合并时勿按 2024 引用）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–25 各批次）+ `data/graph.json` papers：DOI 集合 7,105、归一标题 7,168（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 280 篇，其中已有 114 篇剔除（DOI 命中 114、仅标题命中 0）、非研究剔除 0 篇、同名存疑剔除 39 篇、venue 误归剔除 11 篇、年份存疑剔除 1 篇，逐人净增 115 篇、唯一 DOI 105 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订；Wen Wu 天线/微波篇多落 transceiver/RF 与 analog/mixed-signal。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TAP 26、MWTL 17、TCAS-II 12、ISCAS 11、TMTT 8、IEEE Sensors Journal 5、CICC 4、JSSC 3、TAES 3、TVT 3、TBioCAS 2、TCAS-I 2、TWC 2、A-SSCC 1、DATE 1、RFIC 1、SSCL 1、TCOM 1、TSP 1、VLSI 1。
- 年份：2026 25、2025 17、2024 22、2023 22、2022 18、2021 1。
- topic：analog/mixed-signal 40、transceiver/RF 34、power 12、sensor/reference 7、ADC/DAC 5、VCO/oscillator 3、digital/EDA 2、wireline/optical 2。

## 复核与漏检披露

- **无 429**；36 请求全 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；105 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名，如 C. Baks、D. Underwood、P. Rosno）。
- 主查询精确匹配末位位置：Baekmin Lim 14、Seung-Chul Lee 685、C. Baks 189、D. Frolov 986、D. Underwood 997、P. Rosno 17、Seungjae Lee 992、Huanyu Ren 768、Junseok Lee 996、Zhaoyu Zhang 958、Damiano Fagotti 362、Kaihang Wang 983、Yixi Li 997、Yongqi Hu 962、Tongde Huang 109、Wen Wu 994、Suneui Park 10、Yang Zhao 991。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Seung-Chul Lee 图内 2 篇本批候选 0 篇已入图命中（2026 ESSCIRC 篇两查均未召回），截断风险最高。
- 净增 0 的 10 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 25 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
