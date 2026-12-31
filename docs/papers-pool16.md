# 芯谱论文覆盖第十六圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool16.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool16-raw/`（不进公开仓）。

## 选人

避开前十五圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 power/device/eda/digital/serdes/adc/trx/analog/pll/rf/rfic 等领域（候选池 198 位，其中 rfid 0 位、power/device 各 4 位，故优先稀有领域）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Christopher Chen | power/rf/rfic | UCLA | 11 | 1 |
| Kai Xu | power/rf/rfic/trx | King's College London | 9 | 5 |
| Xiangyu Mao | adc/pll/power/rf | UESTC（曾 University of Macau） | 7 | 18 |
| Yan Chen | device/pll/rf/rfic | Zhejiang University | 6 | 1 |
| Hyeonjun Nam | digital/eda/pll | UNIST | 5 | 0 |
| Changmin An | adc/digital/eda/pll | UNIST | 5 | 0 |
| Valerio Mazzaro | analog/digital/pll | University College Dublin | 6 | 0 |
| Depeng Sun | pll/serdes | Xidian University | 16 | 1 |
| Ruhao Xia | analog/pll/serdes | University of Illinois Urbana-Champaign | 15 | 2 |
| David Dolt | analog/pll/serdes | Texas A&M University | 9 | 0 |
| Abhishek Agrawal | adc/pll/rf/rfic | Intel | 10 | 0 |
| Hsiang-Wen Chen | analog | University of Michigan | 8 | 0 |
| Chawin Khongprasongsiri | analog/pll/rf | University College Dublin | 9 | 0 |
| Riccardo Moleri | analog/pll | Politecnico di Milano | 14 | 0 |
| Dae-Woong Park | pll/rf/rfic | imec（Heverlee） | 15 | 0 |
| Chanwoong Hwang | analog/pll | KAIST | 13 | 0 |
| Jiahao Zhao | pll/rfic/trx | Tsinghua University | 10 | 0 |
| Duo Li | analog/pll/rf/rfic/trx | Institute of Science Tokyo | 12 | 2 |

合计净增 **30 篇**（唯一 DOI，逐人合计同为 30，本批目标学者间无合著重复）。Xiangyu Mao 18 篇为其 University of Macau（Yan Lu/Rui P. Martins 组电源管理）→ UESTC（ADC）轨迹产出，Crossref 作者 ORCID 跨机构一致（见消歧），非同名合并；Hyeonjun Nam、Changmin An、Valerio Mazzaro、David Dolt、Abhishek Agrawal、Hsiang-Wen Chen、Chawin Khongprasongsiri、Riccardo Moleri、Dae-Woong Park、Chanwoong Hwang、Jiahao Zhao 净增 0（venue 候选 5/5/6/9/9/8/6/12/15/10/14 篇，Jiahao Zhao 4 篇同名/存疑剔除、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，全部 200，**无 429、无 500，未查 0 位**，未重试、未绕行。
- venue 口径同第十五圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十五圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。本批另剔除 1 篇 ITNET 会议论文（container 为 International Conference on Intelligent Transportation and New Energy Technology，被缩写子串误映射 TNET，属专题会 T5，不计 IEEE Transactions on Networking）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 1 篇：Kai Xu 的 TCAS-II 2024 Tutorial 文章）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：30 篇中机构署名与上表锚一致 14 篇、无署名但图内合著圈命中 1 篇（Xiangyu Mao CICC 2021，合著 Yan Lu/Rui P. Martins）、其余 15 篇逐类核对保留——Kai Xu 1 篇 JSSC 2026 署名 Fudan University，作者 ORCID 与图内本人 ORCID 一致且合著 Bowen Yu/Hongtao Xu 在图内合著圈；Xiangyu Mao 14 篇署名 University of Macau，合著以 Yan Lu/Rui P. Martins/Junwei Huang/Zhiguo Tong 为核心，带 ORCID 的篇目 ORCID 全为同一值且与 UESTC 署名篇一致，图内已有其澳门组 hybrid DC-DC 篇，判定同一人跨机构轨迹后保留。同名/存疑剔除 25 篇：Christopher Chen 的 UCLA ISCAS 2022 1 篇（署名同校但合著圈零重合、无 ORCID 链接，存疑不收）；Kai Xu 的西安交通大学/UESTC/Heriot-Watt/浙江大学等簇 13 篇（各簇 ORCID 与本人均不同、合著圈零重合）；Yan Chen 的浙江大学控制学院 TSG 2026 及 Nanning University/Civil Aviation University of China/Northwestern University 署名共 3 篇；Jiahao Zhao 的西安邮电大学/Wisconsin-Madison 署名 2 篇，及清华精密仪器系 MEMS Sensors Journal 2026 与清华集成电路学院 MRAM ISCAS 2026 共 2 篇（同校但与图内 BLE/PLL 簇合著圈零重合、方向迥异，存疑不收）；Duo Li 的 Cambridge/Huazhong University of Science and Technology 交通簇 4 篇（同一异 ORCID）。拼音同名风险较高者（Kai Xu、Yan Chen、Jiahao Zhao、Duo Li、Christopher Chen）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–15 各批次）+ `data/graph.json` papers：DOI 集合 6,630、归一标题 6,696（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 223 篇，其中已有 166 篇剔除（DOI 命中 166、仅标题命中 0）、非研究/venue 口径剔除 2 篇、同名存疑剔除 25 篇，净增 30 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0。批次内有 2 组会议→期刊扩展版同题不同 DOI/venue，保留并在此披露：Kai Xu 的 Colpitts DCO-PA A-SSCC 2024 与 JSSC 2026、Xiangyu Mao 的 Fast-Slow Two-Module CICC 2024 与 JSSC 2026。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 4,446；提示 Yan Chen、Christopher Chen 同名风险最高、Duo Li 机构更名（Tokyo Institute of Technology → Institute of Science Tokyo）轨迹须注意，已按上条逐篇署名+合著圈+ORCID 复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：JSSC 7、CICC 5、OJ-SSCS 3、TCAS-II 3、ESSCIRC 2、MWTL 2、TCAS-I 2、A-SSCC 1、ISCAS 1、ISSCC 1、RFIC 1、SSCL 1、TVLSI 1。
- 年份：2026 10、2025 7、2024 7、2023 2、2022 3、2021 1。
- topic：power 15、PLL 4、VCO/oscillator 3、ADC/DAC 2、analog/mixed-signal 2、wireline/optical 2、sensor/reference 1、device 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；30 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Christopher Chen 957、Kai Xu 998、Xiangyu Mao 666、Yan Chen 999、Hyeonjun Nam 149、Changmin An 635、Valerio Mazzaro 23、Depeng Sun 884、Ruhao Xia 358、David Dolt 21、Abhishek Agrawal 691、Hsiang-Wen Chen 995、Chawin Khongprasongsiri 8、Riccardo Moleri 54、Dae-Woong Park 868、Chanwoong Hwang 33、Jiahao Zhao 998、Duo Li 999。Christopher Chen、Kai Xu、Yan Chen、Depeng Sun、Abhishek Agrawal、Hsiang-Wen Chen、Dae-Woong Park、Jiahao Zhao、Duo Li 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yan Chen、Duo Li 末位 999，截断风险最高。
- 净增 0 的 11 位为已入图占比较高或同名存疑剔除（Jiahao Zhao），不代表无论文。
- 2026 年入选 10 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
