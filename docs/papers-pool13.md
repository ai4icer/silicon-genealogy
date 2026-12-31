# 芯谱论文覆盖第十三圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool13.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool13-raw/`（不进公开仓）。

## 选人

避开前十二圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。18 位全部完成检索，无 429；Longhao Kuang、Robert Abbott、Mahdi Forghani、Seheon Jang、Paolo Mezzanotte、Yoonseo Cho 同口径检索净增为 0（venue 候选 8/2/5/4/7/6 篇全部已入图），如实保留在表中。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sina Arjmandpour | analog/pll/rf | ETH Zürich | 6 | 5 |
| Angelo Parisi | analog/pll/rf | Politecnico di Milano | 9 | 1 |
| Weichen Tao | analog/pll/rf | University of Science and Technology of China | 7 | 4 |
| Xuansheng Ji | pll/rf/rfic/trx | Tsinghua University | 7 | 1 |
| Zhengqi Xu | adc/rf/rfic | University of Michigan | 5 | 1 |
| David Murphy | pll/rf/trx | Broadcom | 10 | 1 |
| Waleed Madany | pll/trx | Tokyo Institute of Technology / Institute of Science Tokyo | 13 | 1 |
| Longhao Kuang | power/rf/rfic/trx | Tsinghua University | 8 | 0 |
| Cheol So | power/rf/rfic | University of California, Santa Barbara（曾 KAIST） | 8 | 1 |
| Robert Abbott | analog/pll/serdes | TSMC Design Technology Canada / Synopsys Ottawa | 4 | 0 |
| Mahdi Forghani | pll/rf/rfic/serdes | University of California, Los Angeles | 4 | 0 |
| Seheon Jang | analog/digital/pll/rf/rfic | Seoul National University / KAIST | 4 | 0 |
| Hsiang-Chun Cheng | analog/digital/eda | University of Southern California | 7 | 1 |
| Paolo Mezzanotte | rf/rfid | University of Perugia | 7 | 0 |
| Patchara Sawakewang | analog/pll/rf/rfic | University College Dublin | 7 | 1 |
| Paul Mateman | analog/pll/rf/rfic | imec-Netherlands | 7 | 4 |
| Eugenio Cantatore | adc/device/rf/rfic | Eindhoven University of Technology (TU/e) | 6 | 35 |
| Yoonseo Cho | analog/pll/rf | KAIST | 8 | 0 |

合计净增 **56 篇**（唯一 DOI，逐人合计同为 56，本批目标学者间无合著重复）。Eugenio Cantatore 35 篇为 TU/e 资深组末位/通讯作者（JSSC 6、ESSCIRC 4、TCAS-II 4、ISCAS 4、IEEE Sensors Journal 3 为主），经逐篇机构署名+合著簇核对属实（见消歧），非同名合并。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，全部 200，无 429、无 500。
- venue 口径同第十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序：A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI（沿用既有批次写法）。本批另剔除 1 篇 BioCAS 会议论文（container 为 IEEE Biomedical Circuits and Systems Conference，属专题会 T5，不计 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配：连字符名须全对（Hsiang-Chun Cheng 不收同姓他人，连字符拆写与合并写法等价）；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批剔除 3 篇：Eugenio Cantatore 的 OJ-SSCS 2021 Editorial、David Murphy 的 TCAS-I 2021 Reply to Comments、Eugenio Cantatore 的 DATE 2025 Multi-Partner Project 项目概述）。
- 消歧逐篇核机构署名+合著圈（合著圈 = 该学者图内全部合著者）：56 篇中机构署名与上表锚一致 44 篇、无署名但图内合著圈命中 9 篇、其余 3 篇逐篇核对保留——Weichen Tao 1 篇 ESSCIRC 2026 署名 Hefei University of Technology，合著 Shaoqi Yang/Liheng Lou/Yizhe Hu 与其 USTC 署名篇重合；Xuansheng Ji 1 篇 OJ-SSCS 2026 署名 CETC 第 58 研究所，合著 Liqun Feng/Woogeun Rhee 均在图内合著圈；Eugenio Cantatore 1 篇 TCAS-I 2021 无署名，合著 Peter G. M. Baltus/Pieter J. A. Harpe 为其 TU/e 组核心成员（姓名缩写形未被合著圈自动匹配，人工核对保留）。同名/存疑剔除 6 篇：Hsiang-Chun Cheng 的台湾同名者 4 篇（署名 National Tsing Hua University / Academia Sinica / AUO Corporation，合著圈零重合，与 USC 本人无关）；David Murphy 的 JPL 原子钟 TUFFC 2021 1 篇（同名他人）；Zhengqi Xu 的 ISCAS 2021 Ka 波段 LNA 1 篇（无署名、合著圈零重合，存疑不收）。拼音同名风险较高者（Weichen Tao、Xuansheng Ji、Zhengqi Xu、Cheol So）入选篇署名或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–12 各批次）+ `data/graph.json` papers：DOI 集合 6,478、归一标题 6,544（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 177 篇，其中已有 111 篇剔除（DOI 命中 111、仅标题命中 0）、非研究/venue 口径剔除 4 篇、同名存疑剔除 6 篇，净增 56 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.75）命中 0。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 4,978；提示 David Murphy、Zhengqi Xu、Hsiang-Chun Cheng 等同名风险（模型对 Zhengqi Xu 的机构路径判断与图内本人不符，未采信），已按上条逐篇署名+合著圈复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：JSSC 11、ESSCIRC 5、OJ-SSCS 5、VLSI 5、ISCAS 4、ISSCC 4、SSCL 4、TCAS-II 4、CICC 3、IEEE Sensors Journal 3、TCAS-I 3、A-SSCC 1、MWTL 1、TBioCAS 1、TED 1、TUFFC 1。
- 年份：2026 12、2025 6、2024 10、2023 9、2022 12、2021 7。
- topic：ADC/DAC 15、transceiver/RF 13、sensor/reference 9、analog/mixed-signal 8、PLL 3、digital/EDA 3、power 3、VCO/oscillator 2。

## 复核与漏检披露

- **无 429，未查 0 位**。Longhao Kuang、Robert Abbott、Mahdi Forghani、Seheon Jang、Paolo Mezzanotte、Yoonseo Cho 已查净增 0（候选 8/2/5/4/7/6 篇全已入图）。
- 逐 DOI 复核：本批未做抽样复核；56 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Sina Arjmandpour 12、Angelo Parisi 734、Weichen Tao 976、Xuansheng Ji 40、Zhengqi Xu 942、David Murphy 568、Waleed Madany 972、Longhao Kuang 112、Cheol So 140、Robert Abbott 685、Mahdi Forghani 28、Seheon Jang 5、Hsiang-Chun Cheng 977、Paolo Mezzanotte 238、Patchara Sawakewang 21、Paul Mateman 30、Eugenio Cantatore 635、Yoonseo Cho 129。Weichen Tao/Hsiang-Chun Cheng/Waleed Madany/Zhengqi Xu 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查。
- 低净增者（Angelo Parisi 1、Xuansheng Ji 1、Zhengqi Xu 1、David Murphy 1、Waleed Madany 1、Cheol So 1、Hsiang-Chun Cheng 1、Patchara Sawakewang 1）为已入图占比较高或近五年顶会顶刊产出确实较少，不代表无论文。
- 2026 年入选 12 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
