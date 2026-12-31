# 芯谱论文覆盖第二十二圈（18 位薄覆盖学者）

日期：2027-01-01。本批只写 `data/papers_pool22.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool22-raw/`（不进公开仓）。

## 选人

避开前二十一圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 serdes/trx/digital/rfic 等领域（候选池 128 位，其中 adc/power/rfid 各 0 位、serdes 1 位、device/eda 各 2 位同为首字母缩写名、Crossref 精确匹配不可靠未选，digital 3 位中 2 位为首字母缩写名未选、trx 2 位、rfic 22 位，故优先稀有领域；按稀有度排序取 serdes 1 位 + trx 2 位 + digital 1 位 + rfic 前 14 位补满 18 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Vishal Saxena | pll/serdes | University of Idaho | 2 | 8 |
| Yi Tan | analog/pll/rf/rfic/trx | Peking University | 8 | 0 |
| Zexue Liu | analog/pll/rf/rfic/trx | Peking University | 8 | 0 |
| Yan Zhang | analog/digital/pll/rf/rfic | University of California, Los Angeles | 5 | 0 |
| Ali Binaie | pll/rf/rfic | Samsung Semiconductor | 6 | 1 |
| Joonhee Lee | analog/pll/rf/rfic | Samsung Electronics | 6 | 1 |
| Kristof Vaesen | analog/pll/rf/rfic | imec, Leuven | 6 | 6 |
| Pak-Kim Lau | pll/rf/rfic | Samsung Semiconductor | 6 | 0 |
| Peng Luo | pll/rf/rfic | Xidian University | 7 | 0 |
| Seohee Jung | pll/rf/rfic | Seoul National University | 7 | 1 |
| Yixiao Wang | analog/pll/rf/rfic | University of British Columbia | 7 | 0 |
| Hyun-Chul Park | pll/rf/rfic | Samsung Electronics | 8 | 7 |
| Jaeho Kim | pll/rf/rfic | Seoul National University | 8 | 1 |
| Lisheng Chen | rf/rfic | Xidian University | 10 | 6 |
| Yuming He | pll/rf/rfic | imec, Eindhoven | 10 | 4 |
| Zilu Liu | pll/rf/rfic | Hong Kong University of Science and Technology | 10 | 1 |
| Daniele Lodi Rizzini | analog/pll/rf/rfic | Politecnico di Milano | 11 | 0 |
| Eunseok Lee | analog/pll/rf/rfic | Massachusetts Institute of Technology | 11 | 0 |

合计净增 **35 篇**（唯一 DOI；逐人合计 36 篇，Seohee Jung 与 Jaeho Kim 共同署名 SSCL 2023 一篇）。Vishal Saxena 8 篇为图内机构锚（University of Idaho）外的 University of Delaware 硅光/RRAM 顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；其余 8 位净增 0（venue 候选依次 7/7/3/6/4/9/9/11 篇，其中同名/存疑剔除 6/0/2/0/0/5/0/0 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。
- venue 口径同第二十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十一圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Daniele Lodi Rizzini 另接受 family=Lodi Rizzini 变体）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 1 篇：Vishal Saxena 的 ISCAS 2025 单作者「Electronic Photonic Integrated Circuits (EPICs): Fundamentals and Applications」，按 tutorial 剔除）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 36 篇中机构署名与上表锚一致 17 篇、其余 19 篇逐类核对保留——Vishal Saxena 入选 8 篇中 6 篇署名 University of Delaware、2 篇无署名单作者，带 ORCID 的 2 篇 ORCID 全为同一值，合著簇以 Shubham Mishra（图内合著圈命中）/Md Jubayer Shawon/Anuar Dorzhigulov 互锁且与图内 TCAS-II 2024 光互连篇同方向，判定同一人迁至 Delaware 后的产出（图内机构锚 Idaho 为旧署名，合并时建议更新机构轨迹）；Ali Binaie 入选 1 篇 OJ-SSCS 2021 无署名，合著者 Sohail Ahasan/Harish Krishnaswamy 均在图内合著圈；Kristof Vaesen 入选 6 篇中 3 篇署名 imec、1 篇署名 Interuniversitair Micro-Elektronica Centrum（imec 荷兰语全称）、2 篇无署名但合著者 Anirudh Kankuppe/Siddhartha Sinha/Piet Wambacq 在图内合著圈，带 ORCID 的 2 篇 ORCID 全为同一值；Hyun-Chul Park 入选 7 篇中 5 篇署名 Samsung、2 篇 RFIC 2021 无署名但合著者 Seokhyeon Kim/Daehyun Kang/Sung-Gi Yang 与其 JSSC 2022 Samsung 署名篇同簇，带 ORCID 的 2 篇 ORCID 全为同一值；Lisheng Chen 入选 6 篇中 1 篇署名 Xidian University、3 篇署名 University of Technology Sydney、2 篇无署名，带 ORCID 的 5 篇 ORCID 全为同一值且合著簇以 Lang Chen/Zeyu Ge/Xi Zhu 互锁，判定同一人跨机构产出；Joonhee Lee、Seohee Jung、Jaeho Kim、Yuming He、Zilu Liu 入选篇全部署名与锚一致（Seohee Jung/Jaeho Kim 的 SSCL 2023 署名 KAIST，与图内第二机构锚一致且合著者 Jooeun Bang/Jaehyouk Choi 在图内合著圈；Zilu Liu 的 TMTT 2025 ORCID 与图内记录一致）。同名/存疑剔除 19 篇：Yi Tan 的庆应义塾大学 DC-DC 变换器簇 4 篇（ORCID 与图内北大 RF 簇无交集）、WHOQOL 健康量表 1 篇、中国科学院光电所传感器 1 篇（无一篇署名北京大学）；Yan Zhang 的北京航空航天大学 Butler 矩阵、车联网数字孪生各 1 篇；Yixiao Wang 的华中科技大学 PIM、天津大学 ISAC、中南大学电网、北河南医学院护理雷达各 1 篇，及 UBC 署名的 ISCAS 2023 光场视频数据集 1 篇（同校但合著簇与图内 ADPLL 簇零重合、方向为视频处理，按存疑剔除）；Jaeho Kim 的世宗大学雷达材料识别簇 2 篇、韩国航空大学 BNN 处理器 1 篇、KAIST 等离子体电源调制器 1 篇（署名 KAIST 但 ORCID 与其 SSCL 2023 PLL 篇不同、合著簇为功率电子组，判定同名不同人）；Lisheng Chen 的深圳大学紫外光电探测器 1 篇（ORCID 不同）；Zilu Liu 的河南师范大学光纤传感器 1 篇（ORCID 不同）。拼音/韩文同名风险较高者（Yi Tan、Yan Zhang、Yixiao Wang、Jaeho Kim、Lisheng Chen、Zilu Liu、Joonhee Lee、Hyun-Chul Park）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–21 各批次）+ `data/graph.json` papers：DOI 集合 7,027、归一标题 7,090（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 160 篇，其中已有 104 篇剔除（DOI 命中 104、仅标题命中 0）、非研究剔除 1 篇、同名存疑剔除 19 篇，逐人净增 36 篇、唯一 DOI 35 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（如 Hyun-Chul Park 的 RFIC 2021 与 JSSC 2022 Doherty PA；Yuming He 的 ISSCC 2024/2026 超声供能 TX 系列），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 5、ISSCC 4、RFIC 4、TCAS-I 4、TMTT 4、JSSC 3、SSCL 3、EDL 2、MWTL 1、OJ-SSCS 1、TAP 1、TBioCAS 1、TCAS-II 1、VLSI 1。
- 年份：2026 5、2025 4、2024 5、2023 7、2022 5、2021 9。
- topic：transceiver/RF 14、analog/mixed-signal 9、wireline/optical 6、power 3、digital/EDA 2、PLL 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；35 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Vishal Saxena 500、Yi Tan 994、Zexue Liu 136、Yan Zhang 1000、Ali Binaie 9、Joonhee Lee 356、Kristof Vaesen 44、Pak-Kim Lau 750、Peng Luo 995、Seohee Jung 525、Yixiao Wang 993、Hyun-Chul Park 681、Jaeho Kim 911、Lisheng Chen 956、Yuming He 997、Zilu Liu 981、Daniele Lodi Rizzini 67、Eunseok Lee 367。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yan Zhang 末位 1000，截断风险最高。
- venue 归一误判 1 篇在同名剔除内、未入选：Health and Quality of Life Outcomes 因含子串「tcom」误归 TCOM，合并时勿按候选计数引用。
- 净增 0 的 8 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 5 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
