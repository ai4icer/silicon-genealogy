# 芯谱论文覆盖第四十圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool40.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool40-raw/`（不进公开仓）。

## 选人

按第三十九圈文档「余量供下圈」列出的 18 位顺序（2018 池 8 位 Jin-Hyeok Choi 起至 Akira Matsuzawa 止 + 2017 池前 10 位 Benjamin Busze 起至 Noboru Ishihara 止），机构锚/领域从 `data/graph.json` 查；18 位在图内均有机构锚，无需顺延补位。下表「补前入图篇数」为当前 graph（HEAD d1c6cb9）`paper_count`，与第三十九圈余量标注基本一致，仅 Hiroyuki Ito 因 Expand36 合并 pool39 的 TMTT 2023 合著论文由 6 篇/last_year 2017 变为 7 篇/2023（仍按名单取，不顺延）；其余 17 位篇数/last_year 经当前 graph 复核无变化（Jin-Hyeok Choi/Kwang-Hee Choi/Sang-Sun Yoo/SeongJin Oh 各 2 篇、YoungGun Pu 3 篇、Kathleen Philips 4 篇、Amr Elshazly 17 篇、Akira Matsuzawa 19 篇、Benjamin Busze/Daehyeon Kwon/Juyoung Han/Per Torstein Røine/Takashi Kuramochi/Torjus Kallerud 各 2 篇、Sangsoo Ko 4 篇、Kazuya Masu/Noboru Ishihara 各 6 篇）。

余量供下圈：按第三十四至三十九圈相同的薄覆盖候选口径（有简介、有机构锚、有领域、姓名未在既往 `docs/papers-pool*.md` 全文出现）从当前 graph 复算——last_year ≥2024、入图 ≥2 篇池与 last_year 2014–2023、2–28 篇各池均为 0 位（本圈 18 位已取尽，graph 更新未新增）；下圈先承第三十九圈留下的命名余量 11 位（2017 池余 3 位 Sho Ikeda 6 篇、Mrunmay Talegaonkar 8 篇、Tejasvi Anand 9 篇 + 2016 池 5 位 HongJin Kim、Li Lin、Luns Tee 各 2 篇，Sung-Geun Kim 3 篇，Mark A. Ferriss 12 篇 + 2015 池 1 位 Kun-Seok Lee 6 篇 + 2014 池 2 位 Kwang-Chun Choi 2 篇、Ahmed Musa 4 篇，篇数/last_year 经当前 graph 复核无变化），再顺延 last_year =2013、2–28 篇池 11 位（Hiroyuki Kobayashi、Jongsun Kim、Linus Maurer、Sangwoo Han、Shouhei Kousai、Tatsuya Kamimura 各 2 篇，Chung-Chih Hung、Daibashish Gangopadhyay、Te-Wen Liao 各 4 篇，David J. Allstot 5 篇，I-Ting Lee 6 篇）。以上命名余量 11 位 + 2013 池前 7 位（至 Chung-Chih Hung 止）正好凑满下圈 18 位（按此序、池内按入图篇数/姓名序，篇数为当前 graph 口径）；再余 2013 池 4 位（Daibashish Gangopadhyay 4 篇、Te-Wen Liao 4 篇、David J. Allstot 5 篇、I-Ting Lee 6 篇）+ last_year =2012、2–28 篇池 4 位（Jacques C. Rudell、Ryuichi FUJIMOTO、Subhanshu Gupta 各 2 篇，Hasnain Lakdawala 3 篇）留待其后；last_year =2011/2010 两池为 0 位，薄覆盖候选池至此见底。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Jin-Hyeok Choi | analog/digital/pll | Samsung Electronics | 2 | 0 |
| Kwang-Hee Choi | analog/digital/pll | Samsung Electronics | 2 | 0 |
| Sang-Sun Yoo | analog/pll/rf/rfic/rfid | KAIST | 2 | 0 |
| SeongJin Oh | analog/pll/rf/rfic/trx | Sungkyunkwan University | 2 | 2 |
| YoungGun Pu | analog/pll/power/rf/rfic/trx | Sungkyunkwan University | 3 | 9 |
| Kathleen Philips | adc/analog/pll/rf | Holst Centre | 4 | 0 |
| Amr Elshazly | analog/pll | Oregon State University | 17 | 0 |
| Akira Matsuzawa | adc/analog/pll/rf/rfic | Tokyo Institute of Technology | 19 | 0 |
| Benjamin Busze | adc/digital/pll/rf | Holst Centre | 2 | 0 |
| Daehyeon Kwon | analog/pll/rf/rfic/trx | Samsung Electronics | 2 | 0 |
| Juyoung Han | analog/pll/rf/rfic/trx | Samsung Electronics | 2 | 0 |
| Per Torstein Røine | analog/pll/rf/rfic | Texas Instruments | 2 | 0 |
| Takashi Kuramochi | analog/digital/pll/rf/rfic | Rohm Semiconductor | 2 | 0 |
| Torjus Kallerud | pll/rf/rfic | Texas Instruments | 2 | 0 |
| Sangsoo Ko | pll | Samsung Electronics | 4 | 0 |
| Hiroyuki Ito | analog/pll/rf | Tokyo Institute of Technology | 7 | 8 |
| Kazuya Masu | device/pll | Tokyo Institute of Technology | 6 | 0 |
| Noboru Ishihara | analog/pll | Tokyo Institute of Technology | 6 | 1 |

合计净增 **18 篇**（唯一 DOI；逐人合计 20 篇，批内合著重复 2 篇：SeongJin Oh 与 YoungGun Pu 的 TPEL 2021 无线功率收发机、Hiroyuki Ito 与 Noboru Ishihara 的 ASP-DAC 2021 电容传感器电路）。净增 0 的 14 位（Jin-Hyeok Choi、Kwang-Hee Choi、Sang-Sun Yoo、Kathleen Philips、Amr Elshazly、Akira Matsuzawa、Benjamin Busze、Daehyeon Kwon、Juyoung Han、Per Torstein Røine、Takashi Kuramochi、Torjus Kallerud、Sangsoo Ko、Kazuya Masu）venue 候选依次 0/0/0/1/0/1/0/4/0/0/0/0/0/0 篇，Kathleen Philips 与 Akira Matsuzawa 候选各 1 篇为非研究剔除、Daehyeon Kwon 候选 4 篇为同名剔除（见下），不代表无论文。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒（与并行批次错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**、无重试。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）。机构补召回返回条数偏少者 3 位（Torjus Kallerud 的 Texas Instruments 仅 1 条、Takashi Kuramochi 的 Rohm Semiconductor 119 条、Per Torstein Røine 的 Texas Instruments 143 条，其净增为下限口径）；其余 15 位机构补召回均返回满页 1000 条。
- venue 口径同第三十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十九圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 4 篇：Kathleen Philips 的 ISSCC 2021 SE3 特别活动座谈、Akira Matsuzawa 的 ISSCC 2023 全会主题演讲「Shape the World with Mixed-Signal Integrated Circuits」、Hiroyuki Ito 的 ISSCC 2021 Session 21 Overview 与 JSSC 2022 Guest Editorial）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 20 篇次中机构署名与上表锚一致 14 篇次（Hiroyuki Ito 8 篇 Tokyo Institute of Technology、YoungGun Pu 4 篇 Sungkyunkwan University、SeongJin Oh 1 篇 Sungkyunkwan University、Noboru Ishihara 1 篇 Tokyo Institute of Technology）。无署名但合著圈一致 2 篇次（YoungGun Pu 的 TIE 2021、TMTT 2021）。异机构署名但合著圈一致 3 篇次（YoungGun Pu 的 TVLSI 2026、ISCAS 2026、TCAS-I 2025，Crossref 署名 SKAIChips Company Ltd.，合著 Kang-Yoon Lee/Keum-Cheol Hwang 等均在图内合著圈）。余 1 篇次为 SeongJin Oh 的 ISSCC 2025（署名 Samsung Electronics、合著圈零命中），保留依据为作者名形「SeongJin Oh」与图内/TPEL 2021 的驼峰拼写完全一致且同为无线功率方向（与 Sungkyunkwan University 时期无线功率收发机工作连续），合并入主表前建议再核。ORCID 一致性：YoungGun Pu 净增 9 篇中 5 篇 ORCID 一致为 0000-0001-5190-4462（余无 ORCID 但机构署名/合著圈一致）；Hiroyuki Ito 净增 8 篇中 4 篇 ORCID 一致为 0000-0002-5687-0019；SeongJin Oh 净增 2 篇中 TPEL 2021 ORCID 为 0000-0001-8879-6661（ISSCC 2025 无 ORCID）。
- 同名/存疑剔除 4 篇：Daehyeon Kwon 4 篇整簇（OJ-SSCS 2025、TBioCAS 2026、ISSCC 2025、JSSC 2025 均为 KAIST Minkyu Je 组医疗植入无线功率/数据传输方向，ORCID 0009-0003-3854-6201，合著圈与图内 Samsung Electronics 的 Daehyeon Kwon（2017 14nm 分数分频数字 PLL）零重叠，机构与方向均不符，整簇剔除）。
- venue 误归剔除 1 篇：SeongJin Oh 的 WSEAS Transactions on Signal Processing 2023 机器视觉论文 1 篇（container 含「Transactions on Signal Processing」误归 IEEE TSP，WSEAS 期刊不在 venue 口径内；且署名 Sungkyunkwan University 智能工厂融合系、合著圈零重叠，同名存疑亦成立）；年份存疑剔除 0 篇；非研究剔除 4 篇（见上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–39 各批次）+ `data/graph.json` papers：DOI 集合 7,732、归一标题 7,793（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 30 篇，其中已有 1 篇剔除（DOI 命中 1、仅标题命中 0，为 Hiroyuki Ito 的 TMTT 2023 已随 pool39 入图）、同名存疑剔除 4 篇、venue 误归剔除 1 篇、非研究剔除 4 篇、年份存疑剔除 0 篇，净增逐人合计 20 篇、唯一 DOI 18 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版 2 组（YoungGun Pu 的 ISCAS 2026 与 TVLSI 2026 电池-less 传感器节点、Hiroyuki Ito 的 VLSI 2023 与 TVLSI 2025 频率分析器），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TPEL 4、IEEE Sensors Journal 3、ASP-DAC 2、TVLSI 2、VLSI 2、ISCAS 1、ISSCC 1、TCAS-I 1、TIE 1、TMTT 1。
- 年份：2026 2、2025 3、2023 4、2022 3、2021 6（2024 年 0 篇）。
- topic：transceiver/RF 6、sensor/reference 4、analog/mixed-signal 4、power 3、VCO/oscillator 1。

## 复核与漏检披露

- **无 429**；36 请求全部 200，18 位主查询与机构补召回全部完成（其中 3 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；18 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Jin-Hyeok Choi 995、Kwang-Hee Choi 639、Sang-Sun Yoo 844、SeongJin Oh 215、YoungGun Pu 810、Kathleen Philips 615、Amr Elshazly 65、Akira Matsuzawa 12、Benjamin Busze 未命中、Daehyeon Kwon 54、Juyoung Han 767、Per Torstein Røine 未命中、Takashi Kuramochi 12、Torjus Kallerud 未命中、Sangsoo Ko 72、Hiroyuki Ito 901、Kazuya Masu 437、Noboru Ishihara 406。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jin-Hyeok Choi 末位 995、Hiroyuki Ito 901、Sang-Sun Yoo 844、YoungGun Pu 810 截断风险最高，Benjamin Busze、Per Torstein Røine、Torjus Kallerud 主查询前 1000 无精确匹配（各自原始响应中亦无同名作者条目，非姓名变体漏检），其净增为下限口径。Amr Elshazly、Akira Matsuzawa、Takashi Kuramochi、Sangsoo Ko、Daehyeon Kwon 精确匹配靠前但 venue 候选为 0 或全被剔除（2021–2026 命中多为 IEEE Internet of Things Journal 等口径外 venue），非截断所致。
- 净增 0 的 14 位为 venue 候选为 0、非研究剔除或同名剔除，不代表无论文。
