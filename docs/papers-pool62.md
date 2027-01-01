# 芯谱论文覆盖第六十二圈（18 位完整，净增 23）

日期：2027-01-02。本批写 `data/papers_pool62.csv`（净增 23 篇）、本文件，并把 23 行追加到 `data/papers_extra.csv`（7,384→7,407 行数据，追加前已备份）；未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand59-papers/`（不进公开仓）。18 位两槽全部抓取完整，未触发 429。

## 选人（当前基线复算队列前 18 位）

基线 HEAD 61fd0b4（Expand58）的 `data/graph.json`（学者 22,694）。按第六十一圈口径在当前基线复算（姓名未出现在 pool1–51 文档含早期 batch 文档、且非第五十二至六十一圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池 2,024 位），按（last_year 升序、paper_count 升序、姓名升序）排序，均为 2 篇/2022。第六十一圈余量队列续排：Junyi Qiu 为第六十一圈 deferred，本圈未重新入队（其入图篇数现已达 5 篇）；Liang Qiu 经第六十一圈论文入图后已达 3 篇，不再属薄覆盖，自动退出队列。贪心同簇去重：本批 18 位彼此不共享任一图内论文，无 deferred、无顺延补位。机构锚（仅作消歧/补召回用，不宣称为其现职）：Lain-Jong Li→University of Hong Kong（本批候选篇实际署名 National University of Singapore/Nexstrom Pte. Ltd.）；Laura Isabel Galindez Olascoaga→KU Leuven（图内 JSSC 2022 署名该校）；Laura Waller→University of California, Berkeley（图内 JSSC 2022 署名该校）；Le Zheng→Roswell Biotechnologies（图内 ISSCC/TBioCAS 2022 署名该司）；Li-Yang Chen→University of California, Los Angeles（图内 JSSC 2022 署名该校）；Lingyu Hong→Princeton University（图内 IEEE Sensors Journal 2022 署名该校）；Luca Petruzzi→Northeastern University（图内 TCAS-I 2022 署名该校）；Lutong Wang→University of California, San Diego（图内 TCAD 2021 署名该校，TCAD 2022 实际署名 Cadence Design Systems）；Mahmoud A. A. Ibrahim→Northeastern University（图内 TCAS-I 2022 署名该校）；Mandovi Mukherjee→Georgia Institute of Technology（图内 IEEE Sensors Journal/IMS 2022 署名该校）；Maolong Yang→Xidian University（图内 TED 2022 署名该校）；Mario Huemer→Johannes Kepler University Linz（本批候选篇多篇署名该校）；Miaofeng Li→Institute of Semiconductors, Chinese Academy of Sciences（经 Jian Liu/Nanjian Wu 簇，其图内 TCAS-I 2022 实际署名 Alibaba Cloud）；Michael Hoffmann→Technische Universitaet Dresden（铁电 FET 簇锚，其图内 EDL 2022 两篇本批未被召回）；Michael I. Jordan→University of California, Berkeley（图内 JSSC 2022 署名该校）；Minchang Cho→University of Michigan（经 David T. Blaauw/Dennis Sylvester 簇，其图内 JSSC 2022 实际署名 Apple Inc.）；Mohamed Baker Alawieh→University of Texas at Austin（图内 ASP-DAC 2022 署名该校）；Mohsen Hashemi→Delft University of Technology（经 Leo C. N. de Vreede/Morteza S. Alavi 簇，其图内 TMTT 2022 实际署名 ItoM Company）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Moon-Kyu Cho、Mustafijur Rahman、Nasser Kurd、Naveen Kakarla、Nick Antipa、Ningmei Yu、Paul P. Pan、Paul W. Mola、Pei-Yu Lee、Peter Preyler、Peter Schvan、Po-Hsuan Wei、Prem Sinha、Pyungwoo Yeon、Qi Li、Remco J. Wiegerink、Renato Negra、Robert Bootsman、Robert Carl Nikolai Pilawa-Podgurski、S.M. Hossein Naghavi 等（均为 2 篇/2022）。本批 deferred 0 位。第五十二至六十一圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Lain-Jong Li | device | University of Hong Kong | 2 | 6 | 完整 |
| Laura Isabel Galindez Olascoaga | digital/eda | KU Leuven | 2 | 0 | 完整 |
| Laura Waller | analog/serdes | University of California, Berkeley | 2 | 0 | 完整 |
| Le Zheng | analog | Roswell Biotechnologies | 2 | 0 | 完整 |
| Li-Yang Chen | adc/serdes | University of California, Los Angeles | 2 | 0 | 完整 |
| Lingyu Hong | analog/rf/rfic | Princeton University | 2 | 0 | 完整 |
| Luca Petruzzi | analog/power | Northeastern University | 2 | 0 | 完整 |
| Lutong Wang | eda | University of California, San Diego | 2 | 0 | 完整 |
| Mahmoud A. A. Ibrahim | power/rf/rfic | Northeastern University | 2 | 0 | 完整 |
| Mandovi Mukherjee | analog | Georgia Institute of Technology | 2 | 0 | 完整 |
| Maolong Yang | analog/device | Xidian University | 2 | 1 | 完整 |
| Mario Huemer | analog/pll | Johannes Kepler University Linz | 2 | 15 | 完整 |
| Miaofeng Li | serdes | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 0 | 完整 |
| Michael Hoffmann | device | Technische Universitaet Dresden | 2 | 0 | 完整 |
| Michael I. Jordan | analog | University of California, Berkeley | 2 | 0 | 完整 |
| Minchang Cho | analog | University of Michigan | 2 | 0 | 完整 |
| Mohamed Baker Alawieh | eda | University of Texas at Austin | 2 | 1 | 完整 |
| Mohsen Hashemi | rf/rfic | Delft University of Technology | 2 | 0 | 完整 |

合计净增 **23 篇**（唯一 DOI 23，逐人合计亦 23，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 35 个槽位返回满页 1000 条，其余为 Le Zheng 机构补召回 221 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第六十一圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为其他会议/期刊/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 23 篇构成：Lain-Jong Li 6 篇——TED 2021、IEDM 2025 两篇、Nature Electronics 2026、VLSI 2026 两篇，署名 National University of Singapore/Nexstrom Pte. Ltd.，Nature Electronics 篇 ORCID 与其二维材料工作一致、合著 Lin-Yun Huang/Kah-Wee Ang/Lingqi Li 簇。Maolong Yang 1 篇——TED 2023 署名 Xidian University、合著 Ningning Zhang/Maliang Liu/Huiyong Hu/Liming Wang 图内簇。Mario Huemer 15 篇——ISCAS 2021/2023、TCAS-II 2021/2022/2023、TMTT 2021 两篇、TSP 2021、TVT 2021/2022/2023/2024 两篇/2025、IEEE Sensors Journal 2023，ORCID 与图内 TCAS-I/TCAS-II 一致、多篇署名 Johannes Kepler University Linz、合著 Oliver Lang/Thomas Paireder/Christian Motz/Matthias Wagner 簇。Mohamed Baker Alawieh 1 篇——TED 2021，ORCID 与图内 TCAD 2021 一致、合著 David Z. Pan 图内簇。
- 同名/存疑剔除 22 篇：Le Zheng 名下 21 篇（TAES/TGRS/TSP/TCOM/TVT/TWC/TITS 与 IEEE Sensors Journal guest editorial 署名 Beijing Institute of Technology 的雷达/ISAC 工作、TII 2 篇署名 North China Electric Power University 的智能电网工作，ORCID 与合著圈与其 Roswell Biotechnologies 分子电子簇无交集；其中 guest editorial 1 篇按同名计、未重复计入非研究）；Minchang Cho 名下 1 篇（IEEE Sensors Journal 2026 署名 Korea Aerospace University、ORCID 不一致、合著圈与其 Michigan/Apple 模拟前端簇无交集）。venue 误归剔除 17 篇：Lain-Jong Li 名下 3 篇（Nature Nanotechnology 期刊误归 TNANO，为本人二维材料工作，仅因 venue 不在白名单剔除）；Le Zheng 名下 3 篇（WCNC 会议误归 TWC、ACM MobiCom 会议误归 TMC、Advanced Mechatronics 期刊误归 TMECH，亦为同名）；Mahmoud A. A. Ibrahim 名下 11 篇（PEMC 会议 7 篇、CPE-POWERENG 会议 2 篇与 Handbook of Power Electronics 书章误归 TPEL、IEEE Open Journal of Vehicular Technology 误归 TVT，作者为 Tallinn University of Technology 的 Mahmoud Ibrahim，与 Northeastern University 的 Mahmoud A. A. Ibrahim 非同一人）。非研究剔除 1 篇：Mario Huemer 名下 TCAS-II 2021 survey 1 篇。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–61 各批次）+ `data/graph.json` papers：DOI 集合 8,556、归一标题 8,574（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 93 篇（Lain-Jong Li 9、Laura Isabel Galindez Olascoaga 2、Laura Waller 1、Le Zheng 26、Li-Yang Chen 2、Lingyu Hong 2、Luca Petruzzi 2、Lutong Wang 2、Mahmoud A. A. Ibrahim 12、Mandovi Mukherjee 2、Maolong Yang 3、Mario Huemer 18、Miaofeng Li 2、Michael Hoffmann 0、Michael I. Jordan 2、Minchang Cho 3、Mohamed Baker Alawieh 3、Mohsen Hashemi 2），其中已有重复 30 篇、同名/存疑剔除 22 篇、venue 误归剔除 17 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增 23 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复、`papers_extra.csv` 追加后 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TVT 6、TCAS-II 3、TED 3、IEDM 2、ISCAS 2、TMTT 2、VLSI 2、IEEE Sensors Journal 1、Nature Electronics 1、TSP 1。
- 年份：2021 8、2022 2、2023 5、2024 2、2025 3、2026 3。
- topic：transceiver/RF 10、analog/mixed-signal 5、digital/EDA 4、power 2、wireline/optical 1、device 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完整抓取。
- 逐 DOI 复核：本批未做抽样复核；23 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Lain-Jong Li 736、Laura Isabel Galindez Olascoaga 14、Laura Waller 839、Le Zheng 990、Li-Yang Chen 587、Lingyu Hong 404、Luca Petruzzi 7、Lutong Wang 612、Mahmoud A. A. Ibrahim 993、Mandovi Mukherjee 6、Maolong Yang 459、Mario Huemer 388、Miaofeng Li 96、Michael Hoffmann 369、Michael I. Jordan 569、Minchang Cho 89、Mohamed Baker Alawieh 84、Mohsen Hashemi 552。Mahmoud A. A. Ibrahim 993、Le Zheng 990 末位顶近 1000，截断风险最高，其净增为下限口径。图内论文未被 venue 候选召回者：Lain-Jong Li 的 VLSI 2022 与 Nature Electronics 2021、Laura Waller 的 ISSCC 2021、Mahmoud A. A. Ibrahim 的 TMTT 2021、Michael Hoffmann 的 EDL 2022 两篇（其 venue 候选为 0）。其余已抓者图内论文均在候选中出现。
- 净增 0 的 14 位（Laura Isabel Galindez Olascoaga、Laura Waller、Le Zheng、Li-Yang Chen、Lingyu Hong、Luca Petruzzi、Lutong Wang、Mahmoud A. A. Ibrahim、Mandovi Mukherjee、Miaofeng Li、Michael Hoffmann、Michael I. Jordan、Minchang Cho、Mohsen Hashemi）均为 venue 候选全部重复或同名/venue 误归剔除（Michael Hoffmann 为 venue 候选 0），不代表无论文。
