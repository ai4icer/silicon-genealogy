# 芯谱论文覆盖第三十二圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool32.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool32-raw/`（不进公开仓）。

## 选人

避开前三十一圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者；第三十一圈余量 Dingxin Xu、Wenqian Wang（均 28 篇，其名仅在第三十一圈选人说明中作为余量出现）优先纳入候选序。沿用第三十一圈口径（入图论文 2–28 篇、有简介、图内 last_year ≥2024、有机构锚）时候选只剩上述余量 2 位，不足 18 位，故按第三十一圈放宽逻辑把入图篇数上限顺延放宽：上限 58 篇时候选池 19 位（28 篇 2 位、29 篇 2 位、31 篇 4 位、33 篇 1 位、37 篇 1 位、38 篇 1 位、42 篇 1 位、46 篇 2 位、48 篇 1 位、49 篇 1 位、50 篇 1 位、58 篇 2 位），按入图篇数/姓名序取前 18 位，余 1 位（Teerachot Siriburanon，58 篇）留待下圈；上限外另有 2 位未入池学者（74 篇、122 篇）未在本文件点名，以免误触发全文姓名排除口径。本圈入选者入图覆盖已不薄，净增主要来自图内 venue 覆盖缺口（如 TBioCAS 期刊、ETH Zurich 圈），如实保留。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Dingxin Xu | pll/trx | Tokyo Institute of Technology | 28 | 1 |
| Wenqian Wang | pll | Tokyo Institute of Technology | 28 | 0 |
| Daniel J. Friedman | analog/pll/rf/rfid/serdes/trx | IBM T. J. Watson Research Center | 29 | 1 |
| Minzhe Tang | rfic/trx | Institute of Science Tokyo | 29 | 3 |
| Francesco Tesolin | analog/pll/rf | Politecnico di Milano | 31 | 0 |
| Luca Bertulessi | adc/analog/pll/rf | Politecnico di Milano | 31 | 1 |
| Morteza S. Alavi | pll/rf/rfic/serdes/trx | Delft University of Technology | 31 | 1 |
| Yi Zhang | pll/power/rfic | Institute of Science Tokyo | 31 | 1 |
| Xiaoteng Zhao | analog/pll/rf | Xidian University | 33 | 0 |
| Nan Qi | pll/rf/serdes/trx | Institute of Semiconductors, Chinese Academy of Sciences | 37 | 2 |
| Hongzhi Liang | adc/analog/pll/rf | Xidian University | 38 | 0 |
| Hao Xu | adc/pll/rf | Fudan University | 42 | 2 |
| Jian Liu | analog/pll | Institute of Semiconductors, Chinese Academy of Sciences | 46 | 2 |
| Yi Shen | adc/analog/pll | Xidian University | 46 | 0 |
| Hanjun Jiang | analog/pll/rf | Tsinghua University | 48 | 15 |
| Yuncheng Zhang | pll | Tokyo Institute of Technology | 49 | 2 |
| Tae-Kwang Jang | adc/analog/pll/power | ETH Zurich | 50 | 11 |
| Liyuan Liu | adc/analog/pll | Institute of Semiconductors, Chinese Academy of Sciences | 58 | 6 |

合计净增 **45 篇**（唯一 DOI；逐人合计 48 篇，批内合著重复 3 篇：Dingxin Xu 与 Yuncheng Zhang 共著 OJ-SSCS 2024、Minzhe Tang 与 Yuncheng Zhang 共著 ESSCIRC 2026、Minzhe Tang 与 Yi Zhang 共著 SSCL 2023）。净增 0 的 5 位（Wenqian Wang、Francesco Tesolin、Xiaoteng Zhao、Hongzhi Liang、Yi Shen）venue 候选依次 28/28/33/38/43 篇，其中已入图 26/28/33/38/36 篇，余为同名存疑或非研究剔除（见下），不代表无论文。Hanjun Jiang 图内机构仅记 Institute of Microelectronics，消歧锚按其简介现职取 Tsinghua University。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥7.5 秒（与并行 DOI 复核错开）。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求 + Tae-Kwang Jang 机构补召回重试 2 次 = 38 请求，其中 36 个 200、2 个 500、**无 429**；500 为 Crossref 服务端 ContentTooLongException（机构锚 "ETH Zurich" 两次均 500），第二次重试改机构锚为 "Swiss Federal Institute of Technology Zurich" 后 200。未调用 OpenAlex。
- venue 口径同第三十一圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第三十一圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC，本批 Minzhe Tang/Yuncheng Zhang 与 Hanjun Jiang 的 ESSCIRC 2026 container 均为 ESSERC 已按此归一）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（Tae-Kwang Jang 在 Crossref 中 given 作 "Taekwang"，按连写等价匹配，入 CSV 用图内 canonical 名）；排除 editorial/guest editorial/short course/tutorial/session overview/correction/erratum/survey/review 等非研究条目（本批非研究剔除 12 篇，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。逐人净增 48 篇中机构署名与上表锚一致 44 篇（多篇 ORCID 与图内记录一致：Dingxin Xu、Luca Bertulessi、Yi Zhang 的 SSCL 2023、Nan Qi、Jian Liu、Liyuan Liu、Tae-Kwang Jang 等）。余 4 篇均为 Hanjun Jiang：CICC 2025 署名拼写为 "Tsinqhua University"，合著者 Shousheng Han、Xiaoming Wu、Tianling Ren 均在其图内合著圈；TBioCAS 2021 两篇与 TCAS-II 2021 一篇无署名，但 Crossref ORCID 与其机构署名一致的入选篇相同、合著者含 Zhihua Wang 等图内合著圈，证据链闭合。
- 同名/存疑剔除 41 篇：Wenqian Wang 2 篇（新加坡科技设计大学 TCSI 2026 视频动作识别 1、南洋理工大学 Continental-NTU 实验室 TCSI 2025 目标检测综述 1）；Yi Zhang 21 篇（清华大学自动化系/TNList 与清华-伯克利深圳研究院 TITS 电动公交调度 2、四川大学计算机学院 TAES 2022 LiDAR-IMU SLAM 1、Yi-Wen Zhang 的 TCAD 2021/2022 实时调度 2、Yi-Ming Zhang 的 TMTT 2021 天线阵列 1、Aalborg University/香港理工大学 TPEL/TIE 电力电子 3、清华大学软件学院 TMC 2023 Wi-Fi 跌倒检测 1、新加坡 A*STAR/I2R TITS 交通 4、广东工业大学 TKDE 2022 低秩学习 1、CPSS TPEL 2024 无署名 1、武汉大学测绘学院 IEEE Sensors Journal 2022 LiDAR 配准 1、中国电力科学研究院 TGRS 2023 红外小目标 1；另 TSP 2023 一篇虽署名 Tokyo Institute of Technology，但为信息与通信工程系、ORCID 与图内记录不同、合著圈零重合，为同校同名，剔除；TSP 2026 Weizmann Institute 一篇与前者同一 ORCID 亦剔除）；Nan Qi 2 篇（南京航空航天大学 TMC 2022/TVT 2024 无人机数据收集与友好干扰，同一 ORCID）；Hao Xu 4 篇（sEMG 意图识别综述 IEEE Sensors Journal 2021 无署名 1、西安理工大学自动化学院 TAP 2026 天线 1、伦敦大学学院 TCOM 2024 MIMO 协作干扰 1、TVT 2021 六相电机驱动无署名 1，四篇 ORCID 互不相同）；Jian Liu 6 篇（弗吉尼亚理工土木工程系 TITS 2022 路面裂缝 1、弗吉尼亚理工电力电子中心 TPEL 2022/TIE 2023 模块化多电平变换器 2、中国电力科学研究院 IEEE Sensors Journal 2026 电力信号参数估计 1、广东工业大学集成电路学院 MWTL 2025 整流器 1、中国科学院长春应用化学研究所 IEEE Sensors Journal 2026 纳米纤维 OECT 生物传感器 1）；Yi Shen 6 篇（中国石油大学（华东）地球科学系 TGRS 2024 CO2 封存 1、哈尔滨工业大学控制科学与工程系 TGRS 2021/2023/2023/2025 高光谱遥感 4、TSP 2021 线性正则变换无署名 1）。
- venue 误归剔除 13 篇：Daniel J. Friedman 的 The Review of Metaphysics 2025 书评 1 篇（container 含 "tap" 子串误归 TAP）；Nan Qi 的 MeditCom 2026 两篇（container 含 "tcom" 子串误归 TCOM）；Hanjun Jiang 的 BioCAS 会议 9 篇（2022/2024/2026 年 Biomedical Circuits and Systems Conference，container 含 "Biomedical Circuits and Systems" 误归 TBioCAS 期刊，会议本身不在 venue 口径内）；Liyuan Liu 的 TrustCom 2024 一篇（container 含 Trust, Security and Privacy，缩写误归 TCOM）。年份存疑剔除 0 篇。附带发现：既有 `data/papers_extra.csv` 中有一篇 BioCAS 2022 会议论文被标为 TBioCAS，合并/维护时可顺手修正，本批未改主表。
- 非研究剔除 12 篇：Daniel J. Friedman 的 ISSCC Short Course 4 篇（2021 PLL/时钟、2022 数据转换器、2023 量子计算、2024 机器学习硬件）；Morteza S. Alavi 的 ISSCC 2025 Short Course 1 篇；Nan Qi 的 JSSC 2026 Guest Editorial 1 篇；Hanjun Jiang 的 Guest Editorial 4 篇（TBioCAS 2024/2025/2026、TCAS-I 2025 MWSCAS 专刊）；Yi Shen 的 TCAS-I 2022 SAR ADC 综述 1 篇（署名 Xidian University 杭州研究院，ORCID 与合著圈指向本人，但按 survey 口径剔除，如后续口径放宽可补入）；Tae-Kwang Jang 的 OJ-SSCS 2025 频率生成综述 1 篇（同上）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–31 各批次）+ `data/graph.json` papers：DOI 集合 7,293、归一标题 7,356（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 686 篇，其中已有 572 篇剔除（DOI 命中 570、仅标题命中 2）、非研究剔除 12 篇、同名存疑剔除 41 篇、venue 误归剔除 13 篇、年份存疑剔除 0 篇，净增逐人合计 48 篇、唯一 DOI 45 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 1 篇，为 Liyuan Liu 的 TBioCAS 2025 MorphBungee 与已入图 A-SSCC 2023 同名会议版（DOI 不同，期刊扩展版，按独立论文入选）。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按候选池确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TBioCAS 8、SSCL 7、CICC 4、ESSCIRC 3、ISCAS 3、TCAS-II 3、IMS 2、MWTL 2、TMTT 2、VLSI 2、EDL 1、IEEE Sensors Journal 1、ISSCC 1、JEDS 1、JSSC 1、OJ-SSCS 1、TCSI 1、TED 1、TVLSI 1。
- 年份：2026 15、2025 10、2024 6、2023 7、2022 4、2021 3。
- topic：digital/EDA 9、transceiver/RF 9、analog/mixed-signal 6、sensor/reference 5、power 5、ADC/DAC 5、PLL 4、device 1、wireline/optical 1。

## 复核与漏检披露

- **无 429**；38 请求中 36 个 200、2 个 500（Tae-Kwang Jang 机构补召回，改锚重试后成功，见上），18 位主查询与机构补召回全部完成。
- 逐 DOI 复核：本批未做抽样复核；45 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Dingxin Xu 778、Wenqian Wang 994、Daniel J. Friedman 859、Minzhe Tang 914、Francesco Tesolin 61、Luca Bertulessi 44、Morteza S. Alavi 953、Yi Zhang 997、Xiaoteng Zhao 819、Nan Qi 988、Hongzhi Liang 724、Hao Xu 1000、Jian Liu 997、Yi Shen 996、Hanjun Jiang 879、Yuncheng Zhang 980、Tae-Kwang Jang 无（主查询 1000 条中无 given 精确匹配，本批候选全靠机构补召回）、Liyuan Liu 992。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Hao Xu 末位 1000、Tae-Kwang Jang 主查询零命中，截断风险最高。
- 净增 0 的 5 位为已入图占比较高或同名存疑/综述剔除，不代表无论文。
