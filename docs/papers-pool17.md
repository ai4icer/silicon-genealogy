# 芯谱论文覆盖第十七圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool17.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool17-raw/`（不进公开仓）。

## 选人

避开前十六圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 power/device/eda/digital/serdes/adc/trx/rfic/rf/analog/pll 等领域（候选池 197 位，其中 rfid 0 位、power 1 位、device 3 位，故优先稀有领域）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Myeongho Han | pll/power | Seoul National University | 4 | 1 |
| Yan Wang | device/eda/pll/rf/rfic | Tsinghua University | 4 | 61 |
| Yiwen Zhang | digital/eda/pll | Shanghai Jiao Tong University | 3 | 2 |
| Weihao Jie | digital/eda/pll | Shanghai Jiao Tong University | 4 | 2 |
| Haoyuan Gao | digital/eda/pll | Fudan University | 4 | 1 |
| Yidan Zhang | pll/serdes | Institute of Semiconductors, Chinese Academy of Sciences | 3 | 0 |
| Dongjun Park | rf/rfic/serdes | POSTECH | 5 | 0 |
| Hao Luo | adc/pll | Intel | 3 | 0 |
| Chunxiao Liu | adc/pll | University College Dublin | 3 | 1 |
| Shun Nagata | adc/pll | Sony Semiconductor Solutions | 3 | 1 |
| Huizhen Jenny Qian | analog/pll/rf/trx | University of Electronic Science and Technology of China | 5 | 31 |
| Heesung Roh | pll/rf/rfic/trx | POSTECH | 6 | 0 |
| Tomohiro Matsumoto | analog/pll/rf/rfic | Sony Semiconductor Solutions | 2 | 3 |
| Nenad Pavlović | analog/pll/rf/rfic | NXP | 2 | 0 |
| Abhishek Bhat | analog/pll/rf/rfic | IIT Madras | 2 | 1 |
| Jue Huang | analog/pll | ShanghaiTech University | 2 | 0 |
| Yifeng Kuai | analog/pll/rf | Institute of Science Tokyo | 2 | 0 |
| Matthew R. Belz | pll | University of Michigan | 2 | 0 |

合计净增 **102 篇**（唯一 DOI；逐人合计 104，本批目标学者间合著重复 2 篇：Yiwen Zhang/Weihao Jie 共著 JSSC 2026 RC 频率参考、Shun Nagata/Tomohiro Matsumoto 共著 ISSCC 2026 TI-ADC）。Yan Wang 61 篇与 Huizhen Jenny Qian 31 篇为图内种子圈（PLL）外的大量顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；Yidan Zhang、Dongjun Park、Hao Luo、Heesung Roh、Nenad Pavlović、Jue Huang、Yifeng Kuai、Matthew R. Belz 净增 0（venue 候选 16/5/14/6/1/2/2/2 篇，Yidan Zhang 13 篇与 Hao Luo 13 篇为同名簇剔除、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，35 个 200、**无 429**；Abhishek Bhat 机构补召回返回 500，间隔后重试 1 次仍 500，未再重试、未绕行（其主查询 200 已完成，未查 0 位，机构补召回完整性有残余风险）。
- venue 口径同第十六圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十六圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum 等非研究条目（本批剔除 1 篇：Yan Wang 的 JSSC 2026 Erratum）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人净增 104 篇中机构署名与上表锚一致 86 篇、无署名但图内合著圈命中 17 篇（Huizhen Jenny Qian，合著均含 Xun Luo，带 ORCID 的 18 篇 ORCID 全为同一值且与署名篇一致）、其余 1 篇逐类核对保留——Abhishek Bhat 的 TCAS-II 2022 署名 Cisco Systems，作者 ORCID 与其图内 IIT Madras 篇目 ORCID 完全一致，判定同一人后保留。Yan Wang 61 篇全部署名 Tsinghua University（集成电路学院/微电子所/BNRist），带 ORCID 的 31 篇 ORCID 全为同一值，合著簇以 Ruitao Wang/Wei Zhu/Jian Zhang/Xiaosen Liu/Lei Zhang 互锁，与图内合著圈一致。同名/存疑剔除 44 篇：Yan Wang 的无署名 2 篇与西安建筑科技大学署名 1 篇（ORCID 不同）；Yiwen Zhang 的安徽大学（ORCID 一致的推荐系统簇 7 篇）、CentraleSupélec、北京交通大学、华北电力大学等簇 12 篇；Yidan Zhang 的中国科学院空天信息创新研究院遥感簇 11 篇（ORCID 与图内半导体研究所篇目 ORCID 不同）及 Clarke Energy/UESTC 署名 2 篇；Hao Luo 的哈尔滨工业大学控制簇（ORCID 一致 10 篇）、华中科技大学、亚利桑那州立大学、西安工程大学等簇 13 篇（图内本人为 Intel 署名，合著圈零重合；其中 1 篇因机构名含 Intelligent 被 Intel 子串误判 affil_match，人工复核剔除）；Chunxiao Liu 的浙江工商大学（ORCID 不同）与河北科技大学署名 3 篇。拼音同名风险较高者（Yan Wang、Yiwen Zhang、Yidan Zhang、Hao Luo、Chunxiao Liu）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–16 各批次）+ `data/graph.json` papers：DOI 集合 6,660、归一标题 6,726（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 202 篇，其中已有 53 篇剔除（DOI 命中 53、仅标题命中 0）、非研究剔除 1 篇、同名存疑剔除 44 篇，逐人净增 104 篇、唯一 DOI 102 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇，为 Myeongho Han 的 SSCL 2025 D-Band PLL 与图内 A-SSCC 2024 同题会议版的期刊扩展版（不同 DOI/venue，保留并在此披露）。批次内另有 1 组同题不同 DOI/venue（Yan Wang 的 3D-IC Chiplet 供电 CICC 2025 与 SSCL 2025）及 1 组会议→期刊扩展版（Huizhen Jenny Qian 的 Watt-Level SCPA ISSCC 2021 与 JSSC 2021），保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 2,841；提示 Yan Wang 同名风险最高、须以机构+合著圈+ORCID 消歧，已按上条逐篇复核。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布

- venue：JSSC 15、MWTL 15、CICC 11、ESSCIRC 7、ISSCC 7、TMTT 7、ISCAS 5、RFIC 5、SSCL 5、TCAS-II 5、TED 4、VLSI 4、A-SSCC 3、TCAD 3、ASP-DAC 2、DATE 1、IMS 1、OJ-SSCS 1、TCAS-I 1。
- 年份：2026 23、2025 12、2024 11、2023 13、2022 22、2021 21。
- topic：transceiver/RF 38、analog/mixed-signal 25、power 24、digital/EDA 4、ADC/DAC 3、PLL 3、device 3、wireline/optical 1、VCO/oscillator 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询全部完成，Abhishek Bhat 机构补召回 500 两次（初查+重试 1 次）未完成，如实披露。
- 逐 DOI 复核：本批未做抽样复核；102 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Myeongho Han 16、Yan Wang 999、Yiwen Zhang 990、Weihao Jie 354、Haoyuan Gao 904、Yidan Zhang 996、Dongjun Park 907、Hao Luo 999、Chunxiao Liu 977、Shun Nagata 981、Huizhen Jenny Qian 100、Heesung Roh 134、Tomohiro Matsumoto 806、Nenad Pavlović 926、Abhishek Bhat 858、Jue Huang 993、Yifeng Kuai 主查询无精确匹配（候选来自机构补召回）、Matthew R. Belz 153。Yan Wang、Yiwen Zhang、Haoyuan Gao、Yidan Zhang、Dongjun Park、Hao Luo、Chunxiao Liu、Shun Nagata、Tomohiro Matsumoto、Nenad Pavlović、Abhishek Bhat、Jue Huang 主查询末位靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Yan Wang、Hao Luo 末位 999，截断风险最高。
- 净增 0 的 8 位为已入图占比较高或同名存疑剔除（Yidan Zhang、Hao Luo），不代表无论文。
- 2026 年入选 23 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
