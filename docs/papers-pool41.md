# 芯谱论文覆盖第四十一圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool41.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool41-raw/`（不进公开仓）。

## 选人

按第四十圈文档「余量供下圈」列出的 18 位顺序（命名余量 11 位 Sho Ikeda 起至 Ahmed Musa 止 + 2013 池前 7 位 Hiroyuki Kobayashi 起至 Chung-Chih Hung 止），机构锚/领域从 `data/graph.json` 查；18 位在图内均有机构锚，无需顺延补位（2013 池下一位 Daibashish Gangopadhyay 未启用）。下表「补前入图篇数」为当前 graph（HEAD 1e8f22c，Expand37 已合并）`paper_count`，18 位篇数/last_year 经当前 graph 复核与第四十圈余量标注全部一致、无变化（Sho Ikeda 6 篇/2017、Mrunmay Talegaonkar 8 篇/2017、Tejasvi Anand 9 篇/2017、HongJin Kim/Li Lin/Luns Tee 各 2 篇/2016、Sung-Geun Kim 3 篇/2016、Mark A. Ferriss 12 篇/2016、Kun-Seok Lee 6 篇/2015、Kwang-Chun Choi 2 篇/2014、Ahmed Musa 4 篇/2014、Hiroyuki Kobayashi/Jongsun Kim/Linus Maurer/Sangwoo Han/Shouhei Kousai/Tatsuya Kamimura 各 2 篇/2013、Chung-Chih Hung 4 篇/2013）。

余量供下圈：按第三十四至四十圈相同的薄覆盖候选口径（有简介、有机构锚、有领域、姓名未在既往 `docs/papers-pool*.md` 全文出现）从当前 graph 复算——last_year ≥2024、入图 ≥2 篇池与 last_year 2010–2023、2–28 篇各池（逐年）均为 0 位（本圈 18 位已取尽，Expand37 合并未新增）；仅剩第四十圈留下的命名余量 8 位（2013 池余 4 位 Daibashish Gangopadhyay 4 篇、Te-Wen Liao 4 篇、David J. Allstot 5 篇、I-Ting Lee 6 篇 + 2012 池 4 位 Jacques C. Rudell、Ryuichi FUJIMOTO、Subhanshu Gupta 各 2 篇、Hasnain Lakdawala 3 篇，篇数/last_year 经当前 graph 复核无变化），last_year =2011/2010 两池为 0 位，薄覆盖候选池至此见底。下圈候选口径建议（待定，非既定规则）：先取命名余量 8 位，再放宽一档补足——当前 graph 复算的相邻池为「有简介/机构锚/领域、姓名未在既往 pool 文档出现、入图 1 篇且 last_year ≥2021」5 位（Ashish Kumar、Qixian Ye、Ruitao Ma、Shijie Li 各 1 篇/2025，Jia-Rong Chang 1 篇/2022）与「同口径、2–28 篇、last_year <2010」7 位（Jay Maxey 2 篇/2009，Hongyi Chen、Yao-Huang Kao、Yi-Bin Hsieh 各 2 篇/2008，Sang-Heung Lee 3 篇/2008，Adnan Gundel、William N. Carr 各 2 篇/2007），两池合计 12 位，与命名余量 8 位共 20 位，足够再凑一圈 18 位并余 2 位；其余单维放宽（去掉简介要求、去掉领域要求、入图 >28 篇）在姓名未出现口径下均为 0 位新增，「去掉机构锚」则达 1,358 位且失去消歧锚，不建议作为下圈口径。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Sho Ikeda | pll/rf | Tokyo Institute of Technology | 6 | 0 |
| Mrunmay Talegaonkar | pll/serdes | University of Illinois | 8 | 0 |
| Tejasvi Anand | pll/serdes/trx | University of Illinois | 9 | 13 |
| HongJin Kim | analog/pll/power/rf/rfic/trx | Sungkyunkwan University | 2 | 0 |
| Li Lin | analog/pll/power/rf/rfic | Marvell | 2 | 0 |
| Luns Tee | analog/digital/pll/rf/rfic | Marvell | 2 | 0 |
| Sung-Geun Kim | analog/device/pll | Yonsei University | 3 | 0 |
| Mark A. Ferriss | adc/pll/rf | IBM | 12 | 0 |
| Kun-Seok Lee | analog/pll | Marvell | 6 | 0 |
| Kwang-Chun Choi | analog/digital/pll/serdes | Yonsei University | 2 | 0 |
| Ahmed Musa | pll/rf/rfic | Tokyo Institute of Technology | 4 | 0 |
| Hiroyuki Kobayashi | analog/digital/pll | Toshiba | 2 | 1 |
| Jongsun Kim | digital/pll/serdes | Hongik University | 2 | 1 |
| Linus Maurer | analog/pll/rf/rfic | University of the Armed Forces Munich | 2 | 1 |
| Sangwoo Han | analog/digital/pll/serdes/trx | Hongik University | 2 | 0 |
| Shouhei Kousai | analog/pll/rf/rfic/trx | Toshiba | 2 | 0 |
| Tatsuya Kamimura | analog/pll/rf | Tokyo Institute of Technology | 2 | 0 |
| Chung-Chih Hung | adc/analog/power | National Chiao Tung University | 4 | 3 |

合计净增 **19 篇**（唯一 DOI；逐人合计亦 19 篇，批内无合著重复）。净增 0 的 13 位（Sho Ikeda、Mrunmay Talegaonkar、HongJin Kim、Li Lin、Luns Tee、Sung-Geun Kim、Mark A. Ferriss、Kun-Seok Lee、Kwang-Chun Choi、Ahmed Musa、Sangwoo Han、Shouhei Kousai、Tatsuya Kamimura）venue 候选依次 0/0/0/2/0/0/0/0/0/1/2/0/0 篇，Li Lin、Ahmed Musa、Sangwoo Han 候选为同名剔除（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 7 位（Mrunmay Talegaonkar 的 University of Illinois 28 条、Li Lin 的 Marvell 18 条、Luns Tee 的 Marvell 0 条、Mark A. Ferriss 的 IBM 145 条、Kun-Seok Lee 的 Marvell 4 条、Hiroyuki Kobayashi 的 Toshiba 82 条、Shouhei Kousai 的 Toshiba 0 条，其净增为下限口径）；其余 11 位机构补召回均返回满页 1000 条。主查询返回偏少者 2 位（Mrunmay Talegaonkar 155 条、Shouhei Kousai 495 条），其余 16 位主查询均满页 1000 条。
- venue 口径同第四十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC，本批 Tejasvi Anand 的 ESSERC 2024 即按此归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊，见 venue 误归剔除）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 3 篇：Chung-Chih Hung 的 TBioCAS 2022/2023/2024 三篇 Guest Editorial，署名 National Yang Ming Chiao Tung University、合著 Mohamed Atef/Vanessa Chen，身份无疑但属非研究条目）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 19 篇中机构署名与上表锚一致 5 篇（Chung-Chih Hung 3 篇 National Yang Ming Chiao Tung University——原 National Chiao Tung University 合并更名，署名含 Chiao Tung；Jongsun Kim 1 篇 Hongik University；Linus Maurer 1 篇 Universität der Bundeswehr München）。异机构署名但合著圈一致 1 篇（Hiroyuki Kobayashi 的 JSSC 2022，Crossref 署名 Kioxia Corporation，合著 Jun Deguchi、Ryuichi Fujimoto 均在图内 Toshiba 时期合著圈）。余 13 篇为 Tejasvi Anand 整簇：署名 Oregon State University 10 篇、无署名 3 篇，与图内 University of Illinois 锚不一致且合著圈与图内零重叠，但其中 4 篇（JSSC 2022 PAM-8、JSSC 2023 能量收集、JSSC 2024 SNRE-8、JSSC 2026 PAM-4）作者 ORCID 一致为 0000-0002-1737-7950、与图内 ORCID 相同，10 篇异机构署名全部一致指向 Oregon State University，无署名 3 篇（JSSC 2021 能量收集、VLSI 2021 两篇 wireline）与该簇合著者（Mohamed Megahed/Yusang Chun/Zhiping Wang）及方向连续，判定为同一人由 University of Illinois 转至 Oregon State University 后产出，整簇保留。ORCID 一致性：Tejasvi Anand 净增 13 篇中 4 篇 ORCID 与图内一致（余无 ORCID 但机构署名/合著簇一致）；Chung-Chih Hung 净增 3 篇 ORCID 一致为 0000-0002-5817-712X；Jongsun Kim 净增 1 篇 ORCID 为 0000-0002-9611-0268（图内无 ORCID 记录）；Hiroyuki Kobayashi、Linus Maurer 净增篇无 ORCID，靠机构署名/合著圈判定。
- 同名/存疑剔除 7 篇：Li Lin 2 篇（TAES 2021、TMECH 2021，作者 given 实为 Li-Gang Lin、控制方向 SDRE，与图内 Marvell 的 Li Lin 无关）；Ahmed Musa 1 篇（IEEE Sensors Journal 2023，署名 Yarmouk University, Jordan，通信网络方向，ORCID 0000-0001-6364-1719）；Sangwoo Han 2 篇整簇剔除（TED 2021 FDSOI 器件、TVLSI 2023 署名 Yonsei University 的 NAND 数据迁移，合著圈与图内 Hongik University 的 Sangwoo Han 零重叠、方向均不符）；Chung-Chih Hung 1 篇（ISCAS 2021 神经网络加速器，合著 Hamza Al Maharmeh/Nabil J. Sarhan/Mohammed Ismail 簇，与台湾 BioCAS/ADC 簇零重叠）；Jongsun Kim 1 篇存疑剔除（ISCAS 2021 全数字 DLL，无机构署名、合著 Taeyeon Kim 不在图内合著圈，虽与图内 DLL 方向连续，但姓名常见、证据不足，按默认规则剔除，合并入主表前可再核）。
- venue 误归剔除 2 篇：Linus Maurer 的 BioCAS 2023 雷达论文与 Chung-Chih Hung 的 BioCAS 2022 EEG 放大器论文（container 均为 Biomedical Circuits and Systems Conference，误归 TBioCAS 期刊；BioCAS 会议不在 venue 口径内。两篇身份本身无疑——前者署名 Universität der Bundeswehr München，后者合著 Chi-Wei Huang/Chung-Yu Wu 与其 TBioCAS/TCAS-I 簇一致——仅因 venue 口径剔除）；年份存疑剔除 0 篇；非研究剔除 3 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–40 各批次）+ `data/graph.json` papers：DOI 集合 7,750、归一标题 7,811（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 31 篇，其中已有 0 篇剔除（DOI 命中 0、仅标题命中 0）、同名/存疑剔除 7 篇、venue 误归剔除 2 篇、非研究剔除 3 篇、年份存疑剔除 0 篇，净增逐人合计 19 篇、唯一 DOI 19 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版至少 3 组（Tejasvi Anand 的 VLSI 2021 PAM-8 与 JSSC 2022 PAM-8、VLSI 2021 两篇 wireline 与 JSSC 2024 SNRE-8、CICC 2025 PAM-4 与 JSSC 2026 PAM-4），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 6、VLSI 4、ISCAS 2、CICC 1、ESSCIRC 1、ISSCC 1、TBioCAS 1、TCAS-I 1、TCAS-II 1、TVLSI 1。
- 年份：2026 2、2025 3、2024 4、2023 4、2022 3、2021 3。
- topic：wireline/optical 7、transceiver/RF 5、power 3、analog/mixed-signal 3、sensor/reference 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成（其中 7 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；19 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Sho Ikeda 344、Mrunmay Talegaonkar 未命中、Tejasvi Anand 536、HongJin Kim 347、Li Lin 980、Luns Tee 未命中、Sung-Geun Kim 672、Mark A. Ferriss 未命中、Kun-Seok Lee 31、Kwang-Chun Choi 未命中、Ahmed Musa 766、Hiroyuki Kobayashi 937、Jongsun Kim 415、Linus Maurer 33、Sangwoo Han 945、Shouhei Kousai 未命中、Tatsuya Kamimura 未命中、Chung-Chih Hung 424。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Li Lin 末位 980、Sangwoo Han 945、Hiroyuki Kobayashi 937 截断风险最高，Mrunmay Talegaonkar、Luns Tee、Mark A. Ferriss、Kwang-Chun Choi、Shouhei Kousai、Tatsuya Kamimura 主查询前 1000 无精确匹配，其净增为下限口径。Kun-Seok Lee、Linus Maurer 精确匹配靠前，净增 0/1 非截断所致。
- 净增 0 的 13 位为 venue 候选为 0 或同名剔除，不代表无论文。
