# 芯谱论文覆盖第十九圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool19.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool19-raw/`（不进公开仓）。

## 选人

避开前十八圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 power/eda/serdes/trx/adc 等领域（候选池 166 位，其中 rfid 0 位、power 1 位、device 2 位为首字母缩写名、Crossref 精确匹配不可靠未选，eda/serdes 各 5 位、trx 7 位、adc 13 位，故优先稀有领域）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Yichen Liu | pll/power/rf/rfic | Tsinghua University | 8 | 0 |
| Li Li | eda/pll/rf/trx | University of Michigan | 4 | 0 |
| Yang Li | analog/eda/pll/rf | Fudan University | 8 | 0 |
| Honglan Jiang | analog/digital/eda/pll | Shanghai Jiao Tong University | 9 | 27 |
| Long Kong | pll/rf/serdes/trx | Apple Inc. / Fudan University | 9 | 2 |
| Tianyu Wang | analog/pll/serdes/trx | University of Illinois Urbana-Champaign | 11 | 0 |
| Yu Zhao | analog/pll/serdes | University of California, Los Angeles | 11 | 0 |
| Quan Pan | pll/rf/rfic/serdes | Southern University of Science and Technology | 13 | 43 |
| Yongxin Li | analog/pll/serdes | University of Illinois Urbana-Champaign | 13 | 0 |
| Zhong Gao | pll/rf/trx | Delft University of Technology | 7 | 0 |
| Seunghyun Oh | pll/trx | Samsung Electronics | 8 | 17 |
| Jongwoo Lee | analog/pll/rf/trx | Samsung Electronics | 9 | 43 |
| Yumeng Yang | pll/rf/rfic/trx | Tsinghua University | 9 | 0 |
| Jiaxin Liu (UESTC) | adc/pll | University of Electronic Science and Technology of China | 5 | 6 |
| Suoping Hu | adc/pll/rf/rfic | Samsung Semiconductor | 5 | 0 |
| Chenghao Zhang | adc/pll | Xidian University | 6 | 1 |
| Shuai Liu | adc/pll/rf | Fudan University | 6 | 0 |
| Yueduo Liu | adc/analog/pll/rf | University of Electronic Science and Technology of China | 7 | 2 |

合计净增 **124 篇**（唯一 DOI；逐人合计 141 篇，差额 17 篇为 Seunghyun Oh 与 Jongwoo Lee 的共同署名篇）。Quan Pan 43 篇、Jongwoo Lee 43 篇、Honglan Jiang 27 篇为图内种子圈（PLL）外的 serdes/收发机/近似计算顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；其余 10 位净增 0（venue 候选依次 13/10/11/20/12/18/6/8/5/13 篇，其中同名簇剔除 5/10/3/12/2/7/0/1/0/7 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Long Kong 机构补召回用 Apple Inc.，Jiaxin Liu (UESTC) 查询名用 Jiaxin Liu、入 CSV 用图内 canonical 名）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。
- venue 口径同第十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十八圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 3 篇：Jongwoo Lee 的 ISSCC 2021 Session Overview、Jiaxin Liu (UESTC) 的 TCAS-II 2024 Tutorial Brief、Honglan Jiang 的 TNANO 2023 Survey）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 141 篇中机构署名与上表锚一致 124 篇、无署名但图内合著圈命中 8 篇、其余 9 篇逐类核对保留——Honglan Jiang 的 TCAS-I 2021 署名清华大学（ORCID 与其上海交大簇一致）与无署名 TNANO 2022（合著簇与署名篇互锁）；Quan Pan 无署名 4 篇中 3 篇 ORCID 与其署名簇一致、1 篇 ISCAS 2021 LDO 与署名簇共享合著者；Jongwoo Lee 的 ESSCIRC 2022 署名拼写为「Samsuug Electronics」且图内合著圈命中，无署名 RFIC 2021 / VLSI 2021 两篇 RF 发射机与署名簇共享合著者。Honglan Jiang 入选 27 篇带 ORCID 的 15 篇 ORCID 全为同一值，合著簇以 Siting Liu/Hui Wang/Xiaolu Hu/Zhigang Mao 互锁；Quan Pan 入选 43 篇带 ORCID 的 24 篇 ORCID 全为同一值，合著簇以 Zhenghao Li/Qiyao Jiang 及单端 PAM 收发机作者群互锁；Jongwoo Lee 入选 43 篇带 ORCID 的 6 篇 ORCID 全为同一值，Seunghyun Oh 入选 17 篇全部与 Jongwoo Lee 共同署名、署名 Samsung 或图内合著圈命中；Jiaxin Liu (UESTC) 入选 6 篇带 ORCID 的 5 篇 ORCID 全为同一值，余 1 篇 ISSCC 2025 合著簇与署名篇互锁。同名/存疑剔除 99 篇：Yichen Liu 的江苏大学、吉林大学、Kansas State、西安科技大学等簇 5 篇；Li Li 的中国科学技术大学视频编码簇、清华大学交通簇、四川师范大学等 10 篇（无一篇署名 Michigan）；Yang Li 的复旦大学心肺耦合深度学习 1 篇（署名同校但合著圈与图内微电子 PLL/VCO 簇零重合，判定为同校同名不同人）及中国科学院信息工程研究所、河北工业大学 2 篇；Long Kong 的 TVT 2021 光通信/车联网簇 2 篇（ORCID 一致但与图内簇无关）；Tianyu Wang 的南京大学无线资源簇、山东大学忆阻器簇、香港中文大学存储簇、天津大学/西安电子科技大学控制簇等 12 篇；Yu Zhao 的中国工程物理研究院、University of Cincinnati 2 篇；Quan Pan 的西北工业大学目标跟踪簇 27 篇（ORCID 与南科大微电子簇不同）及同为南方科技大学署名但属功率变换器方向、合著圈与微电子簇零重合且无 ORCID 的 CICC 2026 两篇（判定存疑剔除）；Yongxin Li 的南京信息工程大学混沌神经网络簇 6 篇与西南民族大学 1 篇；Seunghyun Oh 的 Kyung Hee University、Korea University、KAIST 器件簇 3 篇；Jongwoo Lee 的 Kreemo 天线 1 篇与 Hanyang University IEDM 2025 铁电簇 2 篇；Yumeng Yang 的西南交通大学编码簇 1 篇；Jiaxin Liu (UESTC) 的同为电子科技大学署名但属计算机学院空间众包方向、ORCID 不同的 TKDE 2 篇，及华中科技大学、中国民航飞行学院、南京航空航天大学、河海大学、三峡大学、北京航空航天大学等簇 9 篇；Chenghao Zhang 的浙江大学、中国科学院自动化研究所、西南电子设备研究所等 4 篇；Shuai Liu 的山东大学控制簇 5 篇、Beihang University 1 篇与无署名 TPEL 2021 电容簇 1 篇。拼音同名风险较高者（Li Li、Yang Li、Tianyu Wang、Yu Zhao、Yongxin Li、Jiaxin Liu、Chenghao Zhang、Shuai Liu）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–18 各批次）+ `data/graph.json` papers：DOI 集合 6,802、归一标题 6,867（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 369 篇，其中已有 126 篇剔除（DOI 命中 126、仅标题命中 0）、非研究剔除 3 篇、同名存疑剔除 99 篇，逐人净增 141 篇、唯一 DOI 124 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（如 Quan Pan 的 RFIC 2021 与 JSSC 2022 分频器、A-SSCC 2023 与 JSSC 2025 单端收发机、ISSCC 2024 与 JSSC 2025 PAM-4 发射机；Seunghyun Oh/Jongwoo Lee 的 ISSCC 2024 与 JSSC 2024 Pipelined-SAR ADC、VLSI 2022 与 SSCL 2022 SAR ADC、A-SSCC 2022 与 SSCL 2023 直接采样接收机；Jongwoo Lee 的 VLSI 2024 与 SSCL 2024 PAM-4 收发机、ISSCC 2023 与 JSSC 2024 PAM-4 收发机；Honglan Jiang 的 DATE 2026 与 DAC 2026 HAP 量化），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISSCC 21、JSSC 17、TCAS-I 12、VLSI 11、DATE 8、A-SSCC 7、DAC 6、TCAS-II 6、ESSCIRC 5、ISCAS 5、SSCL 5、CICC 3、RFIC 3、TCAD 3、TVLSI 3、MWTL 2、TMTT 2、TNANO 2、IEEE Sensors Journal 1、OJ-SSCS 1、TPEL 1。
- 年份：2026 31、2025 19、2024 27、2023 12、2022 21、2021 14。
- topic：transceiver/RF 28、wireline/optical 28、analog/mixed-signal 20、digital/EDA 15、ADC/DAC 14、power 11、PLL 4、sensor/reference 2、device 1、VCO/oscillator 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；124 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Yichen Liu 999、Li Li 999、Yang Li 1000、Honglan Jiang 627、Long Kong 718、Tianyu Wang 975、Yu Zhao 996、Quan Pan 969、Yongxin Li 995、Zhong Gao 947、Seunghyun Oh 779、Jongwoo Lee 881、Yumeng Yang 996、Jiaxin Liu 999、Suoping Hu 72、Chenghao Zhang 999、Shuai Liu 999、Yueduo Liu 22。除 Suoping Hu、Yueduo Liu 外末位均靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yang Li 末位 1000，截断风险最高。
- 净增 0 的 10 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 31 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
