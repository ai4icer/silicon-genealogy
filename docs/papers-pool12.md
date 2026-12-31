# 芯谱论文覆盖第十二圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool12.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool12-raw/`（不进公开仓）。

## 选人

优先补查第十一圈因 429 未查的 Yintang Yang，再避开前十一圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）补 17 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。18 位全部完成检索，无 429；Munjae Chae、Colin Weltin-Wu、Kyumin Kwon 同口径检索净增为 0（venue 候选 4/2/7 篇全部已入图），如实保留在表中。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Yintang Yang | analog/device/digital | Xidian University | 14 | 68 |
| Gaofeng Jin | analog/pll/rf | Zhejiang University | 3 | 5 |
| Erwin Allebes | pll/power/rf/rfic | imec Netherlands | 3 | 7 |
| Stefano Traferro | digital/pll/rf/rfic | imec Netherlands | 3 | 8 |
| Jon Strange | analog/pll/rf/rfic/trx | MediaTek（UK） | 3 | 1 |
| Munjae Chae | analog/digital/pll/rf | Seoul National University / KAIST | 4 | 0 |
| Feifan Hong | pll/rf/rfic | University College Dublin（曾 Southeast University） | 4 | 4 |
| Jeffrey Prinzie | analog/digital/pll/rf/serdes | KU Leuven | 6 | 1 |
| Enrique Alvarez-Fontecilla | adc/analog/pll | UC San Diego → Analog Devices | 5 | 1 |
| Somnath Kundu | adc/analog/pll/rf/serdes/trx | Intel → AMD/Xilinx | 10 | 1 |
| Dirk Pfaff | analog/pll/serdes | TSMC Design Technology Canada / Synopsys Ottawa | 4 | 3 |
| Herschel A. Ainspan | analog/pll/rf/serdes | IBM T. J. Watson Research Center | 6 | 3 |
| Colin Weltin-Wu | analog/digital/pll/rf | Aeonsemi（曾 Columbia University / University of Pavia） | 9 | 0 |
| Armagan Dascurcu | pll/rf/rfic/trx | IBM T. J. Watson Research Center（曾 Columbia University） | 7 | 1 |
| Kyumin Kwon | eda/pll/rf/rfic/trx | Samsung Semiconductor / University of Michigan | 7 | 0 |
| Heein Yoon | analog/pll/rfic/trx | Ulsan National Institute of Science and Technology（UNIST） | 10 | 8 |
| Harikrishnan Ramiah | analog/power/rfic/rfid | Universiti Malaya | 11 | 10 |
| Guike Li | analog/device/pll | Institute of Semiconductors, Chinese Academy of Sciences | 14 | 5 |

合计净增 **121 篇**（唯一 DOI；逐人合计 126，差额 5 篇为 Erwin Allebes 与 Stefano Traferro 的合著重复）。Yintang Yang 68 篇为 Xidian University 多组末位作者（TED 21、IEEE Sensors Journal/TUFFC 各 7 为主），经逐篇机构署名+合著簇核对属实（见消歧），非同名合并。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，其中 35 个 200、Harikrishnan Ramiah 机构补召回 1 个 500（Crossref `ContentTooLongException`，其后同参数与 rows=200 各重试 1 次仍 500，未再重试）；该学者仅以主查询入选，机构补召回缺失如实披露。本任务 Crossref 请求合计 38 个（200×35、500×3），无 429。
- venue 口径同第十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序：A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次写法）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配：连字符名须全对（Enrique Alvarez-Fontecilla、Colin Weltin-Wu 不收同姓他人，连字符拆写与合并写法等价，如 Munjae/Mun-Jae）；中间名缩写不得矛盾（Herschel A. Ainspan）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 2 篇 guest editorial：Heein Yoon 的 JSSC 2026 特刊导言、Harikrishnan Ramiah 的 TCAS-I 2022 APCCAS guest editorial）。
- 消歧逐篇核机构署名+合著圈（合著圈 = 该学者图内全部合著者，另以本批机构署名已证实篇的合著者作二度簇核对）：121 篇中机构署名与上表锚一致 86 篇、无署名但图内合著圈命中 4 篇、其余 31 篇逐篇核对保留——其中 Yintang Yang 22 篇无署名，合著者全部落入其 Xidian 署名篇的二度簇（功率器件 Baoxing Duan 组、超声 Dongdong Chen/Chunlong Fei/Di Li 组、单粒子 Xinfang Liao 组、密码 Kai Fan/Hui Li 组、Bio-AFE Yani Li 组）；Feifan Hong 4 篇署名 Southeast University 或无署名，与其现职 University College Dublin 不同，公开 ORCID 记录（0000-0001-7461-1945）同号串联两机构阶段后保留；Jon Strange 1 篇无署名 RFIC 2021，姓名独特、合著圈为 MediaTek UK 的 RF 发射机组，人工裁定保留；Gaofeng Jin 1 篇署名 Shanghai Formula Microelectronics，合著 Xiang Gao/Bao Luo 与其 Zhejiang University 署名篇重合；Herschel A. Ainspan 1 篇署名 Nubis Communications，合著簇与 IBM 署名篇重合 7 人；Armagan Dascurcu 1 篇署名 Columbia University，合著 Harish Krishnaswamy/Nusrat Jahan 均在图内合著圈；Heein Yoon 1 篇署名作「Ulsan Institute of Science and Technology」（UNIST 全称变体），合著 Sungjin Kim 与其 UNIST 署名篇重合。拼音同名风险较高者（Gaofeng Jin、Feifan Hong、Guike Li）入选篇署名或合著簇逐篇一致后保留；同名存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–11 各批次）+ `data/graph.json` papers：DOI 集合 6,357、归一标题 6,423（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 223 篇，其中已有 95 篇剔除（DOI 命中 95、仅标题命中 0）、非研究剔除 2 篇，净增逐人合计 126 篇、唯一 DOI 121 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.75）命中 0。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 5,024；提示 Jon Strange 的 Jon/Jonathan 变体、Somnath Kundu 同名、机构迁移（Feifan Hong、Enrique Alvarez-Fontecilla、Somnath Kundu、Dirk Pfaff）等风险，已按上条逐篇署名+合著圈复核。模型线索不作证据，事实以 Crossref 公开元数据与公开 ORCID 记录人工核对为准。

## 分布

- venue：TED 21、JSSC 11、TCAS-II 8、SSCL 7、IEEE Sensors Journal 7、TUFFC 7、EDL 5、TCAS-I 5、VLSI 5、TCAD 4、TVLSI 4、A-SSCC 3、CICC 3、ISCAS 3、ISSCC 3、JEDS 3、MWTL 3、RFIC 3、ESSCIRC 2、TMTT 2、TPEL 2、IMS 1、OJ-SSCS 1、TAES 1、TBioCAS 1、TCOM 1、TCSI 1、TIE 1、TII 1、TNET 1、TPDS 1。
- 年份：2026 26、2025 21、2024 16、2023 14、2022 24、2021 20。
- topic：analog/mixed-signal 41、transceiver/RF 14、device 12、ADC/DAC 11、power 10、wireline/optical 8、PLL 7、VCO/oscillator 7、digital/EDA 6、sensor/reference 5。

## 复核与漏检披露

- **无 429，未查 0 位**；Harikrishnan Ramiah 机构限定补召回 500 三次（含 rows=200 重试）后放弃，该学者召回完整性弱于其余 17 位，主查询末位位置 885，合并时可再以 ORCID/OpenAlex author id 复查。Munjae Chae、Colin Weltin-Wu、Kyumin Kwon 已查净增 0（候选 4/2/7 篇全已入图）。
- 逐 DOI 复核：本批未做抽样复核；121 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Yintang Yang 627、Gaofeng Jin 702、Erwin Allebes 190、Stefano Traferro 37、Jon Strange 320、Munjae Chae 7、Feifan Hong 861、Jeffrey Prinzie 91、Enrique Alvarez-Fontecilla 7、Somnath Kundu 370、Dirk Pfaff 8、Herschel A. Ainspan 315、Colin Weltin-Wu 2、Armagan Dascurcu 10、Kyumin Kwon 266、Heein Yoon 186、Harikrishnan Ramiah 885、Guike Li 116。Feifan Hong/Harikrishnan Ramiah/Gaofeng Jin/Yintang Yang 主查询末位靠后，虽已做机构限定补召回（Harikrishnan Ramiah 除外，见上），召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Jon Strange 1、Jeffrey Prinzie 1、Enrique Alvarez-Fontecilla 1、Somnath Kundu 1、Armagan Dascurcu 1）为已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文。
- 2026 年入选 26 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
