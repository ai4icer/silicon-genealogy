# 芯谱论文覆盖第五十二圈（选 18 位，429 硬停后完成 11 位）

日期：2027-01-01。本批只写 `data/papers_pool52.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `pool52-raw/`（不进公开仓）。**429 截断披露**：Crossref 顺序请求至第 23 次（Yu-Wei Liu 主查询）返回 429，按硬停口径立即停止、不绕行、不重试，故本批仅完成前 11 位的抓取与分析，净增为 11 位口径；未抓取的 7 位见下，待后续圈次/续跑处理（其姓名未列入本批 deferred，下一圈复算时将重新入队前列）。

## 选人（续第五十一圈余量队列）

按第五十一圈文档「余量供下圈」队列续选，基线 HEAD 747cc93（Expand48）的 `data/graph.json`。复算口径同第五十一圈平移一圈：候选池为姓名未出现在 pool1–49 文档、且非第五十/五十一圈已选各 18 位与 deferred 14/17 位（第五十/五十一圈文档中提及的余量队列姓名不排除，即本批队列来源）、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,185 位）；按（last_year 升序、paper_count 升序、姓名升序）排序。复算队列与第五十一圈保存的 queue_next 基本一致，差异在此披露：Ben Keller（1 篇/2021）新插入队列首位，其在 Expand47 基线 graph 中 paper_count 为 0、last_year 为空，Expand48 合并后入图 1 篇/2021（DATE 2021 MAVIREC，与 Sachin S. Sapatnekar 合著），本圈入队；其余队列顺序不变，因 Ben Keller 插入，本批第 18 位为 Andrea Panigada、Andrei Ardelean 顺延至余量队列首位。贪心同簇去重对本批已选者重新执行：与本批已选者共享任一图内论文者跳过并记为 deferred（本批 deferred 5 位，见「余量供下圈」）。由此取 18 位（Ben Keller 为 1 篇/2021、Adam Izraelevitz 与 Andrea Panigada 为 1 篇/2022，其余均为 2 篇/2021）：Ben Keller、Siddhartha Nath、Tibor Schneider、Tsutomu Yoshimura、Umut Celik、Wei He、Wen Shi、Xiaoyu Sun、Xin Ding、Yoshinori Kusuda、Youngsik Hur、Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan、Adam Izraelevitz、Andrea Panigada。其中前 11 位已完成抓取（下表），后 7 位（Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan、Adam Izraelevitz、Andrea Panigada）因 429 未抓取，其预定机构锚依次为 National Yang Ming Chiao Tung University、Yonsei University、Georgia Institute of Technology、Tsinghua University、Tsinghua University、University of California, Berkeley、University of California, San Diego，供续跑/下圈沿用。下表「补前入图篇数」为当前 graph `paper_count`；11 位图内 institutions 均为空，机构锚取 bio_en 明示机构或图内合著簇机构（锚仅作消歧/补召回用，不宣称为其现职）：Tsutomu Yoshimura 的 Osaka Institute of Technology 出自其 bio（教授，曾任 Mitsubishi Electric）；其余为合著簇机构（Ben Keller→University of California, Berkeley，经其 bio 师承记录 Borivoje Nikolic/Krste Asanovic，其本批净增篇实际署名 NVIDIA；Siddhartha Nath→Georgia Institute of Technology，经 Sung Kyu Lim，其本批净增篇实际署名 NVIDIA；Tibor Schneider→ETH Zurich，经 Luca Benini 簇；Umut Celik→KU Leuven，经 Patrick Reynaert；Wei He→Institute of Semiconductors, Chinese Academy of Sciences，经 Nanjian Wu/Liyuan Liu；Wen Shi→University of Electronic Science and Technology of China，经 Jun Peng/Songbai He 簇且与其净增篇署名一致；Xiaoyu Sun→Georgia Institute of Technology，经 Shimeng Yu；Xin Ding→Nanyang Technological University，经 Chirn Chye Boon；Yoshinori Kusuda→TU Delft，经 Kofi A. A. Makinwa；Youngsik Hur→Samsung Electronics，经 Jongwoo Lee/Daeseok Jang 簇）。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Andrei Ardelean、Babar Hussain、Bart Thijssen、Christoph Studer、Chung-Wei Lin、Dhruv Patel、Fei Ding、Guanhua Wang、Guanrong Hou、Jean Anne Incorvia、Jiahui Yuan、John Bell、Keertana Settaluri、Lin Cong、Marvin Onabajo、Mehmet Meric Isgenc、Michelle E. Chen、Paul Mos、Roger T. Howe、Sameh Ibrahim 等（均为 1 篇/2022）；但本批未抓取的 7 位（Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan 均为 2 篇/2021，Adam Izraelevitz、Andrea Panigada 均为 1 篇/2022）未列入 deferred，下一圈复算时将按排序重新入队并排在上述余量队列之前，须优先处理。本批 deferred 5 位（与本批已选者同簇）：Jason Remple、Jonathan Bachrach、Nayiri Krzysztofowicz（均为 1 篇/2022）、Bohan Lin（2 篇/2022）、Meng Wu（2 篇/2025）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。第五十一圈 deferred 17 位本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Ben Keller | digital | University of California, Berkeley | 1 | 2 |
| Siddhartha Nath | eda | Georgia Institute of Technology | 2 | 4 |
| Tibor Schneider | adc/digital/eda | ETH Zurich | 2 | 0 |
| Tsutomu Yoshimura | analog/pll/serdes | Osaka Institute of Technology | 2 | 2 |
| Umut Celik | rf/rfic | KU Leuven | 2 | 0 |
| Wei He | analog/power | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 0 |
| Wen Shi | rf/rfic | University of Electronic Science and Technology of China | 2 | 2 |
| Xiaoyu Sun | device/digital/eda | Georgia Institute of Technology | 2 | 3 |
| Xin Ding | analog | Nanyang Technological University | 2 | 0 |
| Yoshinori Kusuda | analog | TU Delft | 2 | 0 |
| Youngsik Hur | analog | Samsung Electronics | 2 | 0 |

合计净增 **13 篇**（唯一 DOI，逐人合计亦 13 篇，批内无合著重复；11 位完成口径，未抓取 7 位不计）。净增 0 的 6 位不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 23 次请求（22 个 200、1 个 429），第 23 次 Yu-Wei Liu 主查询返回 429 后硬停，未再发出任何 Crossref 请求；未尝试槽位 13 个（Yu-Wei Liu 机构补召回 + 其余 6 位各 2 槽位）。已完成 22 槽位中机构补召回返回条数偏少者 4 位（Tibor Schneider 826 条、Umut Celik 33 条、Yoshinori Kusuda 5 条、Youngsik Hur 280 条，其净增为下限口径）；其余 18 槽位均返回满页 1000 条。未调用 OpenAlex/Semantic Scholar（429 后不换源绕行）。
- venue 口径同第五十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十一圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 13 篇构成：Ben Keller 2 篇署名 NVIDIA 且合著 Brucek Khailany 图内合著圈。Siddhartha Nath 4 篇署名 NVIDIA，合著 Haoxing Ren/Jiang Hu/Brucek Khailany EDA 簇。Tsutomu Yoshimura 2 篇署名 Osaka Institute of Technology，TCAS-I 2022 的 ORCID 0000-0002-9759-2414 与其图内 TVLSI 2021 相同。Wen Shi 2 篇署名 University of Electronic Science and Technology of China 且合著 Songbai He/Weimin Shi/Chuan Li 图内合著圈，两篇 ORCID 0000-0003-4207-8677 一致。Xiaoyu Sun 3 篇均合著 Shimeng Yu 图内合著圈（ESSCIRC 2021 署名 Georgia Institute of Technology、JSSC 2022 署名 TSMC San Jose、CICC 2021 无署名）。
- 同名/存疑剔除 25 篇：Tibor Schneider 名下 1 篇（ETH Zürich 网络方向 TNET 2026，与其脑机接口电路方向无关）；Wei He 名下 3 篇（Wuhan University 遥感方向 TGRS 2025/2026 两篇 ORCID 0000-0003-3410-0643、Shanghai Institute of Microsystem and Information Technology 声学定位方向 IEEE Sensors Journal 2023 一篇，均无图内合著圈交集）；Wen Shi 名下 4 篇（Ningbo University 电磁方向 TAP 2026/TEMC 2022 两篇 ORCID 0000-0002-4835-433X、Anhui University TAES 2026 一篇、given 为 Wen-Hui 的 UESTC 物理方向天线 TAP 2026 一篇）；Xiaoyu Sun 名下 13 篇（海洋遥感/目标检测/无线通信/软件工程/交通/光纤传感等方向，署名 Ocean University of China、Beijing Institute of Technology、Southeast University、Monash University、Shandong University of Science and Technology 等，均无 Shimeng Yu 合著圈）；Xin Ding 名下 4 篇（Nantong University 图像/天线方向 TCSI 2026 与 TAP 2022 两篇（后者 given 为 Xin-Hao）、无署名无合著圈交集的流水线 ADC 校准 TCAS-II 2021 一篇，均与其 NTU 模拟方向无关或存疑）。venue 误归剔除 2 篇：Xiaoyu Sun 名下 IEICE Transactions on Communications 2024/2026 两篇（container 含 Communications 被误归 TCOM，非 IEEE TCOM 且为同名他人）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–51 各批次）+ `data/graph.json` papers：DOI 集合 8,300、归一标题 8,359（去 ISSCC session 编号前缀）；11 位 venue 候选逐人合计 52 篇，其中已有重复 12 篇（Ben Keller 的 DATE 2021、Siddhartha Nath 的 DAC 2021、Tibor Schneider 的 ISCAS/TBioCAS 2021 各一篇、Tsutomu Yoshimura 的 TVLSI 2021、Umut Celik 的 JSSC/TMTT 2021 各一篇、Xiaoyu Sun 的 TVLSI 2021、Yoshinori Kusuda 的 ISSCC/JSSC 2021 各一篇、Youngsik Hur 的 RFIC/VLSI 2021 各一篇，均为其图内论文、DOI 已在图内）、同名/存疑剔除 25 篇、venue 误归剔除 2 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增逐人合计 13 篇、唯一 DOI 13 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按第五十一圈余量队列确定性续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：DAC 3、ICCAD 2、ASP-DAC 1、CICC 1、ESSCIRC 1、ISCAS 1、JSSC 1、MWTL 1、TCAS-I 1、TCAS-II 1。
- 年份：2026 1、2025 1、2023 2、2022 7、2021 2。
- topic：analog/mixed-signal 4、digital/EDA 3、PLL 2、ADC/DAC 1、sensor/reference 1、transceiver/RF 1、device 1。

## 复核与漏检披露

- **429 硬停**：36 槽位共发出 23 次请求（22 个 200、1 个 429；其中 Tibor Schneider 机构补召回 826 条、Umut Celik 33 条、Yoshinori Kusuda 5 条、Youngsik Hur 280 条，其余满页 1000 条，见上）。429 出现在 Yu-Wei Liu 主查询，硬停后未重试、未换源；Yu-Wei Liu、Yunhong Kim、Yunyi Gong、Zheng Song、Zixiang Wan、Adam Izraelevitz、Andrea Panigada 共 7 位未抓取，本批净增不含其产出，下一圈须优先补抓（其机构锚已预定，见选人段）。
- 逐 DOI 复核：本批未做抽样复核；13 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义，LaTeX 片段按注册原样保留。
- 主查询精确匹配末位位置：Ben Keller 114、Siddhartha Nath 312、Tibor Schneider 12、Tsutomu Yoshimura 8、Umut Celik 8、Wei He 1000、Wen Shi 991、Xiaoyu Sun 995、Xin Ding 1000、Yoshinori Kusuda 15、Youngsik Hur 54。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Wei He 1000、Xin Ding 1000、Xiaoyu Sun 995、Wen Shi 991 截断风险最高（其净增均为下限口径）。Tsutomu Yoshimura、Umut Celik、Tibor Schneider、Yoshinori Kusuda 精确匹配靠前，召回较完整。另 Siddhartha Nath 的图内 ICCAD 2021、Wei He 的图内 TCAS-I/TCAS-II 2021、Wen Shi 的图内 TCAS-II/TMTT 2021、Xiaoyu Sun 的图内 JSSC 2021、Xin Ding 的图内 ISCAS/TVLSI 2021 均未在本次 Crossref 返回的 venue 候选中出现，提示其召回亦非完备，净增为下限口径。
- 净增 0 的 6 位中，3 位为 venue 候选仅图内已有重复（Umut Celik、Yoshinori Kusuda、Youngsik Hur），Tibor Schneider 为图内重复外另有同名剔除 1 篇，Wei He、Xin Ding 为 venue 候选均为同名/存疑他人（图内论文未被召回），均不代表无论文。
