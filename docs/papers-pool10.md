# 芯谱论文覆盖第十圈（18 位薄覆盖学者，429 硬停未查 4 位）

日期：2026-12-31。本批只写 `data/papers_pool10.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。

## 选人

避开前九圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者；按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。**Crossref 在查到第 15 位时返回 429，按硬停口径立即停止全部 Crossref 查询、不绕**（见方法），故实际完成检索 14 位、未查 4 位（Pratap Tumkur Renukaswamy、Saurabh Saxena、Fujiang Lin、Xufeng Kou，留待下一轮优先补查）；Richard C. Ruby 同口径检索净增为 0（venue 候选 2 篇全部已入图），429 硬停后无法换人补位，如实保留在表中。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Yan Lu | analog/pll/power/rf | University of Macau → Tsinghua University | 15 | 25 |
| Xiaohua Ma | rfic/device | Xidian University（宽禁带半导体实验室） | 5 | 147 |
| Nanjian Wu | analog/pll | Institute of Semiconductors, CAS | 16 | 44 |
| Bangan Liu | pll | Tokyo Institute of Technology / Institute of Science Tokyo | 13 | 5 |
| Seon-Kyoo Lee | adc/analog/digital/pll/serdes | POSTECH（曾 Samsung） | 9 | 3 |
| Yiyu Shen | analog/digital/pll/trx | TU Delft → imec NL | 16 | 3 |
| Qiaochu Zhang | adc/analog/eda/pll | University of Virginia | 13 | 4 |
| Tetsuya Iizuka | adc/eda/pll/rf | University of Tokyo | 11 | 27 |
| Sudipto Chakraborty | analog/pll/rfic | IBM T. J. Watson Research Center | 13 | 13 |
| Stefano Pellerano | analog/pll/rf/rfic/trx | Intel Labs | 7 | 14 |
| Richard C. Ruby | device/pll/rf | Broadcom | 7 | 0 |
| Ronghua Ni | analog/pll/rfid/serdes/trx | Fudan University / Samsung Semiconductor | 8 | 10 |
| Wanghua Wu | pll/rf/trx | Samsung Semiconductor | 12 | 6 |
| Yunbo Huang | analog/pll | University of Macau | 15 | 6 |
| Pratap Tumkur Renukaswamy | adc/analog/pll/rf | imec Leuven | 6 | 未查（429） |
| Saurabh Saxena | adc/pll/serdes/trx | UIUC → IIT Madras | 10 | 未查（429） |
| Fujiang Lin | analog/device/pll/rf/rfic | University of Science and Technology of China | 8 | 未查（429） |
| Xufeng Kou | adc/analog/device/eda/pll | ShanghaiTech University | 2 | 未查（429） |

合计净增 **307 篇**（唯一 DOI；14 位已查学者之间无合著重复，逐人合计亦 307）。Xiaohua Ma 147 篇为西电宽禁带大组高产末位/通讯作者（TED 55、EDL 32、IMS 31 为主），经逐篇机构署名核对属实（见消歧），非同名合并；与第七圈 Zhangming Zhu 大组同类。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔约 5.5–6 秒。请求账目如实披露：首轮因 `select` 字段含非法项 36 请求全 400（无数据返回）+ 修正后探针 1 请求 200；随后 30 请求 200 的原始结果因 VM 替换丢失，按相同口径重跑 28 请求 200（14 人 × 主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation`，均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）；第 15 位 Pratap Tumkur Renukaswamy 主查询返回 **429，立即硬停**，其余 4 位未查、未做逐 DOI 抽样复核，未换 IP/通道绕行。本任务 Crossref 请求合计 96 个（400×36、200×59、429×1），429 疑为同 IP 累计（含并行批次）触发。
- venue 口径同第九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序：A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次写法）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（允许中间名/缩写变体，如 Richard C. Ruby、Seon-Kyoo Lee）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 10 篇，含 ISSCC Session 32 Overview 1 篇在消歧阶段补剔）。
- 消歧逐篇核机构署名+合著圈（合著圈 = 该学者图内全部合著者）：307 篇中机构署名与上表锚一致 287 篇、无署名但合著圈命中 16 篇、其余 4 篇逐篇人工裁定保留——Yiyu Shen 1 篇署名 imec NL Eindhoven（TU Delft 迁移轨迹、合著 Yao-Hong Liu 为 imec 圈）、Tetsuya Iizuka 1 篇无署名 TCAS-I（合著 Masahiro Fujita 为东京大学圈、主题亚奈奎斯特采样与本人 ADC 线一致）、Sudipto Chakraborty 1 篇无署名 ISSCC SRAM（合著 Rajiv Joshi 等 IBM 圈）、Stefano Pellerano 1 篇无署名 TMTT 73-GHz 收发封装（Intel Labs 合著圈）。剔除存疑/同名 2 篇：Xiaohua Ma 无署名 MWTL 双频振荡器 1 篇（合著圈与西电组无关、无法证实）、Wanghua Wu 署名 Taiwan Semiconductor Research Institute 的 Ge CFET VLSI 1 篇（同名不同人）。Yan Lu、Xiaohua Ma、Nanjian Wu、Yunbo Huang 拼音同名风险最高，入选篇署名（Tsinghua/Macau、Xidian 宽禁带实验室、CAS 半导体所、Macau）逐篇一致后保留；Yan Lu 澳门期与清华期署名均在锚内。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 全部既有 `data/papers*.csv`（含 pool1–9 各批次）：DOI 集合 5,863、归一标题 5,929（去 ISSCC session 编号前缀）；14 人 venue 候选逐人合计 429 篇，其中已有 110 篇剔除、非研究剔除 10 篇、同名/存疑剔除 2 篇，净增 307 篇。写盘前按当时全部 `papers*.csv`+graph 复查 DOI 重叠 0。另做模糊标题查重（token Jaccard 预筛，≥0.75 命中 1 篇：Xiaohua Ma 19.4-fs Cryo-CMOS CP-PLL 的 RFIC 2025 版与已入图 JSSC 2026 版同题、DOI/venue 不同，属同题会议版/期刊版，两版均保留）。批次内 DOI 无重复、无同标题重复。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 2,538；提示 Yan Lu 同名风险最高且有澳门→清华迁移，已按上条逐篇署名+合著圈复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：TED 55、EDL 32、IMS 31、JSSC 21、TCAS-II 18、ISCAS 17、ISSCC 16、TCAS-I 16、MWTL 14、VLSI 11、CICC 10、ESSCIRC 9、RFIC 9、SSCL 7、A-SSCC 6、IEDM 6、TMTT 6、TVLSI 5、JEDS 4、OJ-SSCS 3、ASP-DAC 2、DAC 2、TBioCAS 2、ICCAD 1、IEEE Sensors Journal 1、TCAD 1、TCOM 1、TCSI 1。
- 年份：2026 88、2025 49、2024 57、2023 51、2022 53、2021 11。
- topic：device 94、transceiver/RF 47、analog/mixed-signal 37、wireline/optical 24、digital/EDA 24、ADC/DAC 20、PLL 17、sensor/reference 15、power 15、VCO/oscillator 14。

## 复核与漏检披露

- **429 硬停未查 4 位**：Pratap Tumkur Renukaswamy、Saurabh Saxena、Fujiang Lin、Xufeng Kou 本批零数据（非零净增），下一轮应优先补查这 4 位再选新人；Richard C. Ruby 已查净增 0（候选 2 篇全已入图）。
- 逐 DOI 复核：因 429 硬停本批未做抽样复核（第九圈曾抽 18/168）；307 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Yan Lu 998、Xiaohua Ma 995、Nanjian Wu 685、Bangan Liu 346、Seon-Kyoo Lee 992、Yiyu Shen 825、Qiaochu Zhang 999、Tetsuya Iizuka 586、Sudipto Chakraborty 682、Stefano Pellerano 76、Richard C. Ruby 780、Ronghua Ni 231、Wanghua Wu 349、Yunbo Huang 992。Yan Lu/Xiaohua Ma/Qiaochu Zhang/Seon-Kyoo Lee/Yunbo Huang 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断；2021 年仅入选 11 篇，明显受截断影响），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Seon-Kyoo Lee 3、Yiyu Shen 3、Qiaochu Zhang 4、Bangan Liu 5）为已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文。
- 2026 年入选 88 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
