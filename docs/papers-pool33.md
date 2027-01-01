# 芯谱论文覆盖第三十三圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool33.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool33-raw/`（不进公开仓）。

## 选人

避开前三十二圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者；第三十二圈余量 Teerachot Siriburanon（58 篇，其名仅在第三十二圈选人说明中作为余量出现）优先纳入候选序。沿用第三十二圈口径（入图论文 2 篇起、有简介、图内 last_year ≥2024、有机构锚、有领域）并按其放宽逻辑继续顺延入图篇数上限：上限放宽至无上限时候选池也只有 3 位（58 篇 Teerachot Siriburanon、74 篇 Yan Zhu、122 篇 Yue Hao），篇数上限维度已穷尽，不足 18 位，故本圈再放宽一维：last_year 由 ≥2024 顺延至 =2023、入图篇数回到薄覆盖 2–28 篇（其余口径不变），该池 20 位，按入图篇数/姓名序取前 15 位与上述 3 位合为 18 位，余 5 位（Kyungmin Lee 7 篇、Luca Avallone 9 篇、Romesh Kumar Nandwana 11 篇、Woo-Seok Choi 11 篇、Alessio Santiccioli 13 篇）留待下圈。本圈前 3 位入图覆盖已厚（尤其 Yue Hao 122 篇），净增主体来自其图内 venue 覆盖缺口（TED/EDL/JEDS 等器件期刊既往各圈以 PLL/电路作者为中心收获、未被覆盖），如实保留；其余 15 位为 2–6 篇薄覆盖、图内 last_year 均为 2023。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Teerachot Siriburanon | pll/rf/rfic/trx | University College Dublin | 58 | 5 |
| Yan Zhu | adc/analog/pll/rf | University of Macau | 74 | 1 |
| Yue Hao | analog/device/rf/rfic | Xidian University | 122 | 141 |
| Ben Eitel | analog/pll/rf | Sony Europe | 2 | 0 |
| Jiajie Tang | pll/rf/rfic | Tsinghua University | 2 | 0 |
| Yann Deval | pll | University of Bordeaux | 3 | 9 |
| Yibo Tian | analog/pll/rf/rfic/trx | University of Electronic Science and Technology of China | 3 | 0 |
| Zhanjun Bai | pll/rf/rfic | Samsung Semiconductor | 3 | 0 |
| Zhi-Heng Kang | analog | National Taiwan University | 3 | 0 |
| Gerd Spalink | analog/pll/rf/rfic | Sony Europe | 4 | 0 |
| Heyi Li | analog/pll/rf/rfic | Peking University | 4 | 8 |
| Luya Zhang | analog/pll/rf/rfic | University of California, Berkeley | 4 | 0 |
| Martin Fritz | analog/pll/rf | Sony Europe | 4 | 0 |
| Onur Memioglu | pll/rf/rfic/serdes/trx | Apple Inc. | 4 | 0 |
| Kejian Shi | analog/pll/rf/rfic/trx | Broadcom | 5 | 0 |
| Dawei Mai | analog/pll/rf | University College Dublin | 6 | 0 |
| Johan Dijkhuis | analog/pll/rf/rfic | imec | 6 | 0 |
| Pei-Yuan Chiang | pll/rf | Samsung Semiconductor | 6 | 0 |

合计净增 **164 篇**（唯一 DOI，逐人合计同为 164 篇，批内无合著重复）。净增 0 的 13 位（Ben Eitel、Jiajie Tang、Yibo Tian、Zhanjun Bai、Zhi-Heng Kang、Gerd Spalink、Luya Zhang、Martin Fritz、Onur Memioglu、Kejian Shi、Dawei Mai、Johan Dijkhuis、Pei-Yuan Chiang）venue 候选依次 2/2/3/3/1/4/4/4/4/5/6/5/4 篇，其中已入图 2/2/2/3/1/4/4/4/4/5/6/5/4 篇，Yibo Tian 另有同名存疑剔除 1 篇（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥7.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex。
- venue 口径同第三十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十二圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 1 篇，见下；期刊 tutorial 论文如 Teerachot Siriburanon 的 TCAS-II 两篇「A Tutorial」与图内既有 tutorial 论文同例，入选）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 164 篇中机构署名与上表锚一致 158 篇（Yue Hao 141 篇全为 Xidian University 署名、其中 124 篇 Crossref ORCID 一致为 0000-0002-8081-2919，余 17 篇无 ORCID 但署名与合著圈（Jincheng Zhang、Genquan Han、Yan Liu 等）一致；Yann Deval 8 篇 Bordeaux IMS 署名、6 篇 ORCID 一致为 0000-0002-7358-8904；Heyi Li 5 篇 Peking University 署名、ORCID 一致为 0000-0001-5930-6731；Teerachot Siriburanon 3 篇 University College Dublin 署名、2 篇 ORCID 与图内记录 0000-0003-1658-9596 一致；Yan Zhu 1 篇 University of Macau 署名）。余 6 篇：Teerachot Siriburanon 的 IMS 2021 无署名、ISCAS 2025 署名作「University College,Dublin」逗号形式，两篇合著者均为其 UCD 合著圈；Yann Deval 的 TCAS-II 2021 无署名，合著者为 Bordeaux IMS 圈；Heyi Li 的 ISSCC 2021、JSSC 2021、TCAS-I 2021 无署名，后两篇 ORCID 与其 Peking University 署名篇一致、ISSCC 2021 与 JSSC 2021 作者集相同，证据链闭合。
- 同名/存疑剔除 8 篇：Yan Zhu 3 篇（南京理工大学自动化学院 TCAS-II 2024 切换系统控制 1、西安电子科技大学 TCOM 2025 卫星网络时延 1、南京农业大学 TGRS 2025 作物蛋白预测 1，后两篇与首篇 ORCID 互不相同）；Yue Hao 1 篇（北京理工大学集成电路学院 TCAS-II 2024 Barrett 模乘，ORCID 与 Xidian 篇不同）；Yibo Tian 1 篇（南京工业大学计算机学院 TMC 2024 车联网任务卸载）；Heyi Li 3 篇（南京邮电大学 TVT 2026 RIS 感知与 NOMA 2 篇同一 ORCID、MIT Auto-ID 实验室 IEEE Sensors Journal 2023 RFID 材料识别 1 篇，两组 ORCID 均与其 Peking University 篇不同）。
- venue 误归剔除 2 篇：Yan Zhu 的 TrustCom 2025 一篇（container 含 Trust, Security and Privacy，缩写误归 TCOM）；Yan Zhu 的 Research in Psychotherapy 2025 心理治疗论文一篇（container 中 "Outcome" 含 "tcom" 子串误归 TCOM）。年份存疑剔除 0 篇。
- 非研究剔除 1 篇：Yue Hao 的 TVLSI 2025「Corrections to GNN-Based Hardware Trojan Detection…」更正条目（署名 Xidian University、ORCID 一致，但按 correction 口径剔除）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–32 各批次）+ `data/graph.json` papers：DOI 集合 7,338、归一标题 7,401（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 423 篇，其中已有 248 篇剔除（DOI 命中 248、仅标题命中 0）、非研究剔除 1 篇、同名存疑剔除 8 篇、venue 误归剔除 2 篇、年份存疑剔除 0 篇，净增逐人合计 164 篇、唯一 DOI 164 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TED 70、EDL 50、TCAS-II 8、JEDS 6、MWTL 6、ISCAS 3、ISSCC 3、TCAS-I 3、TIE 3、JSSC 2、TPEL 2、CICC 1、IEDM 1、IEEE Sensors Journal 1、IMS 1、OJ-SSCS 1、TCOM 1、TMTT 1、TVLSI 1。
- 年份：2026 51、2025 35、2024 29、2023 21、2022 21、2021 7。
- topic：device 70、analog/mixed-signal 24、power 16、sensor/reference 16、transceiver/RF 13、digital/EDA 9、VCO/oscillator 7、ADC/DAC 4、PLL 4、wireline/optical 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；164 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Teerachot Siriburanon 58、Yan Zhu 997、Yue Hao 1000、Ben Eitel 414、Jiajie Tang 995、Yann Deval 72、Yibo Tian 953、Zhanjun Bai 466、Zhi-Heng Kang 17、Gerd Spalink 52、Heyi Li 835、Luya Zhang 224、Martin Fritz 722、Onur Memioglu 4、Kejian Shi 846、Dawei Mai 12、Johan Dijkhuis 61、Pei-Yuan Chiang 936。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yue Hao 末位 1000、Yan Zhu 997，截断风险最高，其净增为下限口径。
- 净增 0 的 13 位为已入图占比较高或同名存疑剔除，不代表无论文。
