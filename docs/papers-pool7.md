# 芯谱论文覆盖第七圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool7.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。

## 选人

避开前六圈（`docs/papers-pool*.md` 标题名单 + STATE）已补学者；按库内薄覆盖（入图论文 2–16 篇、有简介、2023 年后仍活跃）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Zhangming Zhu | pll/adc | Xidian University | 13 | 312 |
| Patrick P. Mercier | analog/power | UC San Diego | 4 | 62 |
| C. Patrick Yue | rf/trx/serdes | HKUST | 7 | 23 |
| Leo C. N. de Vreede | rfic/trx | TU Delft | 5 | 34 |
| Luca Roselli | rfid/rf | University of Perugia | 3 | 6 |
| Drew Hall | analog/trx | UC San Diego | 3 | 25 |
| Chi-Hang Chan | adc/analog | University of Macau | 9 | 70 |
| Hae-Seung Lee | adc/analog | MIT | 5 | 2 |
| Qiang Li | power | Virginia Tech CPES / University of Hong Kong | 11 | 47 |
| Chih-Kong Ken Yang | serdes/analog | UCLA | 8 | 4 |
| David T. Blaauw | digital/analog | University of Michigan | 6 | 65 |
| Saibal Mukhopadhyay | eda/digital | Georgia Tech | 2 | 35 |
| Edoardo Charbon | device/adc | EPFL | 12 | 29 |
| John D. Cressler | device/rf | Georgia Tech | 2 | 35 |
| Rikky Muller | analog/rf | UC Berkeley | 3 | 16 |
| Euisik Yoon | device/rf | University of Michigan | 3 | 4 |
| Dennis Sylvester | digital/power | University of Michigan | 7 | 73 |
| Anding Zhu | trx/rfic | University College Dublin / CUHK | 16 | 47 |

合计净增 **842 篇**（唯一 DOI；18 人之间合著篇在逐人计数中重复计，逐人合计 889）。其中 Zhangming Zhu（朱樟明，西电模拟大组）312 篇占大头——其 ORCID 公开记录约 300 篇量级、末位作者为主，经外部检索交叉确认高产属实，非同名合并（消歧见下）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto；主查询 18 个（`query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000），间隔约 7 秒；机构限定补召回 10 个（Ken Yang/Hae-Seung Lee/Euisik Yoon/Roselli/Qiang Li/Drew Hall/Chi-Hang Chan/Sylvester/Charbon/Zhangming Zhu，`query.affiliation` 限定，rows=1000）。共 28 请求，**429 共 0 次**，未触发硬停。
- venue 口径 `docs/data-model.md` 六档 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入。container 归一：A-SSCC 先于 ISSCC、ASP-DAC 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal。
- 年份取 published-print（无则 published/online/issued），限 2021–2026。目标作者 given+family 精确匹配（允许中间名/缩写变体，如 Patrick P. Mercier、C. Patrick Yue、Drew A. Hall）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 ISSCC Session Overview 6 篇）。
- 消歧逐篇核机构署名+合著圈：Zhangming Zhu 须 Xidian/Hangzhou Institute of Technology 署名或西电合著圈（Shubin Liu/Maliang Liu/Ruixue Ding 等），同名嫌疑剔除 2 篇（TAP 天线 Tie Jun Cui 圈、TPEL 压电 Xiudeng Wang 圈）；Qiang Li 须 Virginia Tech CPES/University of Hong Kong 署名或 CPES 合著圈，同名剔除 8 篇（UESTC 3、Jilin/Northwestern Polytechnical 各 1、高光谱 Xuelong Li 圈 3）；Anding Zhu 须 UCD/CUHK/MCCI 署名或 DPD/PA 合著圈（Hang Yin/Xiaoyu Wang/Jingzhou Pang/Staszewski 圈）；其余 15 位姓名区分度高，入选篇署名/合著圈与上表机构一致，未发现同名存疑。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 全部既有 `data/papers*.csv`（含 pool1–6 各批次）：DOI 集合 4,354、归一标题 4,424（去 ISSCC session 编号前缀）；候选唯一 DOI 942 篇，其中已有 84 篇剔除、非研究/同名剔除 16 篇，净增 842 篇。另做模糊标题查重（token Jaccard 预筛，≥0.75 命中 0 篇）。批次内 DOI 无重复。
- topic 沿用主表 10 类标题关键词口径。作者名归一仅 3 类（Chi-hang Chan→Chi-Hang Chan、Patrick Mercier→Patrick P. Mercier、R.P. Martins→Rui P. Martins）。
- 未用 Magpie；事实以 Crossref 公开元数据人工核对为准（模型辅助 0，token 0）。

## 分布

- venue：JSSC 122、TCAS-I 67、TMTT 61、ISSCC 55、TCAS-II 55、TPEL 54、ISCAS 48、CICC 46、VLSI 38、TBioCAS 29、ESSCIRC 28、MWTL 26、TED 26、TVLSI 26、IMS 23、SSCL 22、A-SSCC 21、IEEE Sensors Journal 20、EDL 12、RFIC 9、DATE 9、OJ-SSCS 8、TIE 8、TAP 5、TCAD 4、TCSI 4、TIFS 3、DAC 2、JEDS 2、IEDM 2、Nature Electronics 2、TMC 1、ASP-DAC 1、ICCAD 1、TNANO 1、TUFFC 1。
- 年份：2026 207、2025 156、2024 141、2023 121、2022 117、2021 100。
- topic：analog/mixed-signal 165、transceiver/RF 156、ADC/DAC 118、power 100、sensor/reference 98、wireline/optical 72、device 54、digital/EDA 51、PLL 16、VCO/oscillator 12。

## 复核与漏检披露

- 逐 DOI 复核：抽样 18/842（每人 1 篇，`works/{doi}` 标题核对全一致）；其余 824 篇未逐 DOI 复核，字段来自 Crossref 检索 API 同一注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Zhangming Zhu 833、Mercier 846、Yue 273、de Vreede 502、Roselli 320、Drew Hall 924、Chi-Hang Chan 915、Hae-Seung Lee 391、Qiang Li 998、Ken Yang 164（主查询仅召回 3 篇 venue 候选，机构补召回后净增 4 篇，召回仍可能不全）、Blaauw 843、Mukhopadhyay 614、Charbon 957、Cressler 820、Muller 199、Yoon 181、Sylvester 973、Anding Zhu 403。机构补召回末位：Qiang Li 999、Zhangming Zhu 919、Drew Hall 922 仍靠后，三人及 Charbon/Sylvester/Chi-Hang Chan 召回完整性有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Hae-Seung Lee 2、Euisik Yoon 4、Ken Yang 4、Roselli 6）为主力产出不在 T1–T4 venue 或近五年顶会顶刊产出确实较少，不代表无论文；Ken Yang 另有召回不全风险（见上）。
- Zhangming Zhu 2026 年单年入选量大（见年份分布），含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
