# 芯谱论文覆盖第十八圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool18.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool18-raw/`（不进公开仓）。

## 选人

避开前十七圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 serdes/eda/trx/adc/rfic/analog/pll/rf 等领域（候选池 181 位，其中 rfid/power 0 位、device 2 位为首字母缩写名、Crossref 精确匹配不可靠未选，serdes 9 位、eda/trx 各 10 位、adc 19 位，故优先稀有领域）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Jian Yang | pll/serdes | Southern University of Science and Technology | 4 | 0 |
| Yuchen Liu | adc/pll/serdes | Fudan University | 4 | 0 |
| Xiaolong Liu | pll/rf/serdes/trx | Southern University of Science and Technology | 6 | 22 |
| Yanchao Liu | analog/pll/serdes/trx | Fudan University | 6 | 0 |
| Peifang Wu | digital/eda/pll | Fudan University | 3 | 0 |
| Deyong Li | digital/eda/pll | Shanghai Jiao Tong University | 5 | 0 |
| Xinyi Lin | digital/eda/pll | Fudan University | 5 | 0 |
| Yanling Zheng | digital/eda/pll | Shanghai Jiao Tong University | 5 | 0 |
| Yaqian Sun | pll/rf/rfic/trx | Tsinghua University | 7 | 0 |
| Yi Liu | analog/digital/eda/pll | Hong Kong University of Science and Technology | 7 | 9 |
| Guoyu Li | adc/pll | Fudan University | 3 | 0 |
| Zeyu Peng | adc/analog/pll | Xidian University | 3 | 0 |
| Zhe Li | adc/pll | Xidian University | 3 | 0 |
| Xuan Guo | adc/pll | Institute of Microelectronics of the Chinese Academy of Sciences | 4 | 9 |
| Shuowei Li | adc/analog/pll | University of Tokyo | 5 | 0 |
| Changhun Song | analog/pll/rf/rfic | Samsung Semiconductor | 2 | 0 |
| Aditya Narayanan | pll/rf/rfic | IIT Madras | 3 | 0 |
| Jaewon Oh | analog/pll/rf/rfic | KAIST | 3 | 0 |

合计净增 **40 篇**（唯一 DOI，逐人合计同为 40，本批目标学者间无合著重复）。Xiaolong Liu 22 篇为图内种子圈（PLL）外的 VCO/LO/LNA 顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；其余 15 位净增 0（venue 候选依次 14/8/9/3/6/5/6/8/8/4/13/5/1/3/3 篇，Jian Yang 11 篇、Yuchen Liu 5 篇、Yanchao Liu 3 篇、Deyong Li 1 篇、Yanling Zheng 1 篇、Guoyu Li 5 篇、Zeyu Peng 1 篇、Zhe Li 11 篇为同名簇剔除，Yaqian Sun 1 篇 Correction 非研究剔除，其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，35 个 200、**无 429**；Aditya Narayanan 机构补召回返回 500，间隔后重试 1 次仍 500，未再重试、未绕行（其主查询 200 已完成，未查 0 位，机构补召回完整性有残余风险）。
- venue 口径同第十七圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十七圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum 等非研究条目（本批剔除 2 篇：Yaqian Sun 的 TCAS-II 2024 Correction、Xiaolong Liu 的 TCAS-II 2024 Tutorial）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：入选 40 篇中机构署名与上表锚一致 38 篇、无署名但图内合著圈命中 1 篇（Xiaolong Liu 的 JSSC 2021，ORCID 与其署名篇一致）、其余 1 篇逐类核对保留——Xuan Guo 的 JSSC 2025 署名语序为「Chinese Academy of Sciences, Institute of Microelectronics」，与锚为同一机构，ORCID 与其余入选篇一致。Xiaolong Liu 入选 22 篇带 ORCID 的 14 篇 ORCID 全为同一值，合著簇以 Kaitian Yang/Shuo Tian/Hanzhang Cao/Howard C. Luong 互锁；Yi Liu 入选 9 篇全部署名 HKUST（电子及计算机工程学系），带 ORCID 的 3 篇 ORCID 全为同一值，合著簇以 Zixi Jing/Hanlin Yang/Howard C. Luong 互锁（其中 TMTT 2026 MAPES 合著圈零重合，靠署名+ORCID 一致保留）；Xuan Guo 入选 9 篇带 ORCID 的 8 篇 ORCID 全为同一值，合著簇以 Xinyu Liu/Hanbo Jia 互锁。同名/存疑剔除 48 篇：Jian Yang 的清华大学 SAR 簇 6 篇（ORCID 一致但与图内微电子学院篇目 ORCID 不同）、火箭军工程大学、北京理工大学、南京理工大学署名各 1 篇，及同为南方科技大学署名但属机器人/无人机方向、合著圈零重合的 2 篇（其中 1 篇 ORCID 与图内篇目不同）；Yuchen Liu 的苏州大学、浙江大学、NC State 等簇 5 篇；Xiaolong Liu 的北京交通大学/北京建筑大学深度伪造簇 2 篇（ORCID 不同）与无署名形状记忆合金簇 1 篇（ORCID 不同）；Yanchao Liu 的湖南大学、福建福清核电署名与无署名无人机簇 3 篇；Deyong Li 的安徽理工大学署名 1 篇；Yanling Zheng 的桂林航天工业学院署名 1 篇；Yi Liu 的香港理工大学（ORCID 不同）2 篇、波鸿鲁尔大学、中国民航管理干部学院署名与无署名系统簇各 1 篇；Guoyu Li 的复旦大学 FPGA 簇 3 篇（署名同校但合著圈与图内微电子所 ADC/PLL 簇零重合，判定为同校同名不同人）及电子科技大学、哈尔滨工业大学署名 2 篇；Zeyu Peng 的华中科技大学署名 1 篇；Zhe Li 的西安电子科技大学 Ga₂O₃ 器件簇 3 篇（署名同校但合著圈与图内模拟集成电路实验室簇零重合，判定为同校同名不同人）及天津大学、山东科技大学、合肥工业大学、国防科技大学等簇 8 篇；Xuan Guo 的清华大学、天津大学署名 2 篇。拼音同名风险较高者（Jian Yang、Yuchen Liu、Xiaolong Liu、Yanchao Liu、Yi Liu、Guoyu Li、Zhe Li、Xuan Guo）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–17 各批次）+ `data/graph.json` papers：DOI 集合 6,762、归一标题 6,827（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 153 篇，其中已有 63 篇剔除（DOI 命中 63、仅标题命中 0）、非研究剔除 2 篇、同名存疑剔除 48 篇，逐人净增 40 篇、唯一 DOI 40 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（Xiaolong Liu 的 69.2–85.6GHz LO RFIC 2026 与 TMTT 2026、Trifilar VCO A-SSCC 2023 与 TVLSI 2025、Quad-Core Class-F₂₃ ISSCC 2025 与 TCAS-I 2026；Yi Liu 的 FMCW Synthesizer RFIC 2024 与 TCAS-I 2026；Xuan Guo 的 PAM4 Retimer ESSCIRC 2024 与 JSSC 2025），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 1,902；返回 finish_reason=length、正文为空（截断），未获可用线索，按纪律不重试，选人/消歧全靠人工逐篇核 Crossref 原始响应。模型线索不作证据。

## 分布

- venue：RFIC 8、TVLSI 6、TCAS-I 5、ESSCIRC 4、MWTL 4、TCAS-II 4、JSSC 3、TMTT 3、A-SSCC 1、ISCAS 1、ISSCC 1。
- 年份：2026 14、2025 13、2024 6、2023 4、2022 2、2021 1。
- topic：VCO/oscillator 17、analog/mixed-signal 6、power 4、transceiver/RF 4、ADC/DAC 4、PLL 3、wireline/optical 2。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询全部完成，Aditya Narayanan 机构补召回 500 两次（初查+重试 1 次）未完成，如实披露。
- 逐 DOI 复核：本批未做抽样复核；40 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Jian Yang 999、Yuchen Liu 999、Xiaolong Liu 978、Yanchao Liu 969、Peifang Wu 381、Deyong Li 960、Xinyi Lin 603、Yanling Zheng 1000、Yaqian Sun 975、Yi Liu 998、Guoyu Li 996、Zeyu Peng 985、Zhe Li 997、Xuan Guo 995、Shuowei Li 182、Changhun Song 786、Aditya Narayanan 936、Jaewon Oh 963。除 Peifang Wu、Xinyi Lin、Shuowei Li 外末位均靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yanling Zheng 末位 1000，截断风险最高。
- 净增 0 的 15 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 14 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
