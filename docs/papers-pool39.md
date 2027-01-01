# 芯谱论文覆盖第三十九圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool39.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool39-raw/`（不进公开仓）。

## 选人

按第三十八圈文档「余量供下圈」列出的 18 位顺序（Hong-June Park 起至 Tsung-Hsien Lin 止），机构锚/领域从 `data/graph.json` 查；18 位在图内均有机构锚，无需顺延补位。下表「补前入图篇数」为当前 graph（HEAD 3dae117）`paper_count`，与第三十八圈余量标注一致（Hong-June Park 14、Priya Wali 3、Savyasaachi Keshava Murthy 2、Raleigh Smith/Shahaboddin Moazzeni/Xin-Jie Wang 各 2、Changhua Cao 3、Brian P. Otis 7、Dhon-Gue Lee/Jeong-Woo Lee 各 2、Yongping Han 3、Kunal Godbole/Shi-Yu Huang/Yongrong Zuo 各 4、Frank Herzel/Sangyeop Lee/Shinwoong Kim 各 5、Tsung-Hsien Lin 13）。

余量供下圈：按第三十四至三十八圈相同的薄覆盖候选口径（有简介、有机构锚、有领域、姓名未在既往 `docs/papers-pool*.md` 全文出现）从当前 graph 复算——last_year ≥2024、入图 ≥2 篇池与 last_year 2019–2023、2–28 篇各池均为 0 位（本圈 18 位已取尽，graph 更新未新增）；下圈先承第三十八圈留下的 last_year =2018、2–28 篇池 8 位（Jin-Hyeok Choi、Kwang-Hee Choi、Sang-Sun Yoo、SeongJin Oh 各 2 篇，YoungGun Pu 3 篇，Kathleen Philips 4 篇，Amr Elshazly 17 篇，Akira Matsuzawa 19 篇，篇数/last_year 经当前 graph 复核无变化），再顺延 last_year =2017、2–28 篇池 13 位（Benjamin Busze、Daehyeon Kwon、Juyoung Han、Per Torstein Røine、Takashi Kuramochi、Torjus Kallerud 各 2 篇，Sangsoo Ko 4 篇，Hiroyuki Ito、Kazuya Masu、Noboru Ishihara、Sho Ikeda 各 6 篇，Mrunmay Talegaonkar 8 篇，Tejasvi Anand 9 篇）。以上 2018 池 8 位 + 2017 池前 10 位（至 Noboru Ishihara 止）正好凑满下圈 18 位（按此序、池内按入图篇数/姓名序，篇数为当前 graph 口径）；再余 2017 池 3 位（Sho Ikeda 6 篇、Mrunmay Talegaonkar 8 篇、Tejasvi Anand 9 篇）+ last_year =2016、2–28 篇池 5 位（HongJin Kim、Li Lin、Luns Tee 各 2 篇，Sung-Geun Kim 3 篇，Mark A. Ferriss 12 篇）+ last_year =2015 池 1 位（Kun-Seok Lee 6 篇）+ last_year =2014 池 2 位（Kwang-Chun Choi 2 篇、Ahmed Musa 4 篇）+ last_year =2013 池 11 位留待其后。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Hong-June Park | analog/pll | Pohang University of Science and Technology | 14 | 2 |
| Priya Wali | pll/serdes | Intel Corporation | 3 | 2 |
| Savyasaachi Keshava Murthy | pll/serdes | Intel Corporation | 2 | 1 |
| Raleigh Smith | analog/digital/pll/serdes | TSMC | 2 | 0 |
| Shahaboddin Moazzeni | pll/serdes | TSMC | 2 | 0 |
| Xin-Jie Wang | analog/pll/serdes | TSMC | 2 | 0 |
| Changhua Cao | analog/pll/rf/rfic | MediaTek | 3 | 0 |
| Brian P. Otis | analog/pll/rf/rfic | University of Washington | 7 | 0 |
| Dhon-Gue Lee | analog/pll/rf/rfic/trx | University of California, San Diego | 2 | 0 |
| Jeong-Woo Lee | pll/rf/rfic | Nplanic | 2 | 0 |
| Yongping Han | analog/pll/rf/rfic | Samsung | 3 | 0 |
| Kunal Godbole | pll | Samsung | 4 | 0 |
| Shi-Yu Huang | digital/eda/pll | National Tsing Hua University | 4 | 9 |
| Yongrong Zuo | pll | Samsung | 4 | 0 |
| Frank Herzel | pll/rf | IHP | 5 | 0 |
| Sangyeop Lee | analog/pll/rf | Tokyo Institute of Technology | 5 | 6 |
| Shinwoong Kim | pll/rf | Samsung Electronics | 5 | 0 |
| Tsung-Hsien Lin | adc/analog/pll/rf/rfic/trx | National Taiwan University | 13 | 12 |

合计净增 **32 篇**（唯一 DOI；逐人合计亦 32 篇，批内无合著重复）。净增 0 的 12 位（Raleigh Smith、Shahaboddin Moazzeni、Xin-Jie Wang、Changhua Cao、Brian P. Otis、Dhon-Gue Lee、Jeong-Woo Lee、Yongping Han、Kunal Godbole、Yongrong Zuo、Frank Herzel、Shinwoong Kim）venue 候选依次 0/0/0/0/1/0/0/0/0/0/0/0 篇，Brian P. Otis 候选 1 篇为非研究剔除（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回 0 条者 3 位（Raleigh Smith、Shahaboddin Moazzeni 的 TSMC 与 Jeong-Woo Lee 的 Nplanic，Crossref affiliation 索引无命中，其净增为下限口径）。
- venue 口径同第三十八圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十八圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 1 篇：Brian P. Otis 的 JSSC 2021 Erratum）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 32 篇中机构署名与上表锚一致 23 篇次（Shi-Yu Huang 9 篇 National Tsing Hua University、Tsung-Hsien Lin 10 篇 National Taiwan University、Sangyeop Lee 2 篇 Tokyo Institute of Technology、Hong-June Park 1 篇 Pohang University of Science and Technology、Priya Wali 1 篇 Intel Corporation）。无署名但合著圈一致 7 篇次（Priya Wali 的 VLSI 2021、Savyasaachi Keshava Murthy 的 JSSC 2022、Sangyeop Lee 的 MWTL 2021/ESSCIRC 2021/IMS 2021、Tsung-Hsien Lin 的 A-SSCC 2021/ISSCC 2021）。异机构署名但合著圈一致 1 篇次（Sangyeop Lee 的 A-SSCC 2021，Crossref 署名 Hiroshima University，合著 Shinsuke Hara、Ruibing Dong、Kyoya Takano、Takeshi Yoshida、Shuhei Amakawa、Minoru Fujishima 等均在图内合著圈，且与 JSSC 2022 机构署名版同题）。余 1 篇为 Hong-June Park 无署名无合著圈命中（TCAS-II 2021），其 ORCID 与机构署名论文一致为 0000-0001-8144-9165。ORCID 一致性：Shi-Yu Huang 净增 9 篇 ORCID 全一致为 0000-0002-3721-987X；Tsung-Hsien Lin 净增 12 篇中 6 篇 ORCID 一致为 0000-0002-1733-5945（余无 ORCID 但机构署名/合著圈一致）；Sangyeop Lee 净增 6 篇中 3 篇 ORCID 一致为 0000-0003-0266-9982；Hong-June Park 净增 2 篇 ORCID 全一致。
- 同名/存疑剔除 2 篇：Sangyeop Lee 1 篇（TVT 2024 轮毂电机车辆横向动力学，署名 Kookmin University 汽车工程、ORCID 0000-0002-0686-7057 与东京工业大学 Sangyeop Lee 的 0000-0003-0266-9982 不同，合著圈零重叠）；Tsung-Hsien Lin 1 篇（TIFS 2023 对抗训练方向，署名 National Taiwan University 通信工程研究所、ORCID 0000-0003-4193-6916 与电机系/电子工程学研究所 Tsung-Hsien Lin 的 0000-0002-1733-5945 不同，合著圈零重叠，同校同名整簇剔除）。
- venue 误归剔除 2 篇：Tsung-Hsien Lin 的 BioCAS 会议论文 2 篇（2022/2023 IEEE Biomedical Circuits and Systems Conference，container 含「Biomedical Circuits and Systems」误归 TBioCAS 期刊，会议本身属专题会 T5 不在 venue 口径内，沿第十三/十五/三十二圈先例）；年份存疑剔除 0 篇；非研究剔除 1 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–38 各批次）+ `data/graph.json` papers：DOI 集合 7,700、归一标题 7,761（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 43 篇，其中已有 6 篇剔除（DOI 命中 6、仅标题命中 0）、同名存疑剔除 2 篇、venue 误归剔除 2 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增逐人合计 32 篇、唯一 DOI 32 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（Sangyeop Lee 的 A-SSCC 2021 与 JSSC 2022 265-GHz 接收机、Tsung-Hsien Lin 的 ISSCC 2021 与 JSSC 2024 分频器、ESSCIRC 2023 与 JSSC 2025 Buck 变换器、A-SSCC 2024 与 JSSC 2026 TCXO），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 5、TCAD 5、A-SSCC 4、TVLSI 4、TCAS-II 3、ESSCIRC 2、MWTL 2、CICC 1、IMS 1、ISCAS 1、ISSCC 1、TCAS-I 1、TMTT 1、VLSI 1。
- 年份：2026 2、2025 3、2024 7、2023 6、2022 6、2021 8。
- topic：analog/mixed-signal 10、transceiver/RF 7、sensor/reference 4、power 4、wireline/optical 3、digital/EDA 2、PLL 1、ADC/DAC 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成（其中 3 位机构补召回返回 0 条，见上）。
- 逐 DOI 复核：本批未做抽样复核；32 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义（Tsung-Hsien Lin 的 ISSCC 2021 标题剥离后为「0.008mm2」「120fsrms」）。
- 主查询精确匹配末位位置：Hong-June Park 251、Priya Wali 707、Savyasaachi Keshava Murthy 230、Raleigh Smith 未命中、Shahaboddin Moazzeni 未命中、Xin-Jie Wang 377、Changhua Cao 625、Brian P. Otis 5、Dhon-Gue Lee 未命中、Jeong-Woo Lee 895、Yongping Han 662、Kunal Godbole 未命中、Shi-Yu Huang 636、Yongrong Zuo 未命中、Frank Herzel 19、Sangyeop Lee 244、Shinwoong Kim 42、Tsung-Hsien Lin 990。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Tsung-Hsien Lin 末位 990、Jeong-Woo Lee 895 截断风险最高，Raleigh Smith、Shahaboddin Moazzeni、Dhon-Gue Lee、Kunal Godbole、Yongrong Zuo 主查询前 1000 无精确匹配、机构补召回亦未召回其已入图论文（Raleigh Smith/Shahaboddin Moazzeni 机构补召回返回 0 条），其净增为下限口径。Frank Herzel、Shinwoong Kim 精确匹配靠前但 venue 候选为 0（2021–2026 命中均为 NEWCAS/NorCAS、Journal of Semiconductor Technology and Science/Electronics 等 T5/T6 venue），非截断所致。
- 净增 0 的 12 位为 venue 候选为 0 或非研究剔除，不代表无论文。
