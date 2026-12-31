# 芯谱论文覆盖第二十圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool20.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool20-raw/`（不进公开仓）。

## 选人

避开前十九圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 serdes/power/digital/adc/rfic 等领域（候选池 155 位，其中 rfid/trx 各 0 位、serdes 1 位、device/eda 各 2 位为首字母缩写名、Crossref 精确匹配不可靠未选，power 3 位、digital 8 位、adc 9 位，故优先稀有领域；按稀有度排序取至 rfic 首位补满 18 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Xuqiang Zheng | adc/pll/serdes | Institute of Microelectronics of the Chinese Academy of Sciences | 4 | 8 |
| Jie Yang | pll/power | Westlake University | 2 | 54 |
| Wen Yang | pll/power | Hong Kong University of Science and Technology | 4 | 0 |
| Zhiyu Liu | pll/power | Hong Kong University of Science and Technology | 6 | 0 |
| Amr I. Eissa | analog/digital/pll/rf/rfic | University of California, San Diego | 5 | 0 |
| Minseob Lee | analog/digital/pll | Pohang University of Science and Technology | 5 | 4 |
| Chao Tang | digital/pll/rf/rfic | Tsinghua University | 6 | 0 |
| Yiyun Mao | adc/analog/digital/pll/rf | Fudan University | 6 | 0 |
| Stan van der Ven | digital/pll/rf/rfic | imec | 7 | 1 |
| Daxu Zhang | analog/digital/pll/rf/rfic | Institute of Science Tokyo | 13 | 0 |
| Jun Chang | adc/pll/rf/rfic | Xidian University | 8 | 0 |
| Yixiao Luo | adc/analog/pll | Xidian University | 8 | 0 |
| Zihao Zhu | adc/analog/pll/rf | University of Electronic Science and Technology of China | 8 | 0 |
| Yizhuo Wang | adc/analog/pll/rf | Fudan University | 9 | 0 |
| Yu Fu | adc/pll/rf/rfic | Tsinghua University | 9 | 0 |
| Jinhai Xiao | adc/analog/pll/rf | Xidian University | 10 | 0 |
| Hongshuai Zhang | adc/pll/rf | University of Electronic Science and Technology of China | 11 | 0 |
| Jeiyoung Lee | pll/rf/rfic | Samsung Electronics | 3 | 1 |

合计净增 **68 篇**（唯一 DOI；逐人合计亦 68 篇，本批无两人共同署名篇）。Jie Yang 54 篇为图内种子圈（PLL）外的西湖大学 CenBRAIN 神经形态/生物信号顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；其余 13 位净增 0（venue 候选依次 11/8/5/9/6/13/10/16/9/13/13/10/11 篇，其中同名/存疑剔除 7/2/0/3/0/0/2/8/2/4/4/0/0 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Stan van der Ven 按复姓处理，Crossref family 取 van der Ven/Ven 且 given 精确为 Stan）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。
- venue 口径同第十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十九圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 5 篇，均为 Jie Yang：TCAS-II 2022 Tutorial Brief 两篇、IEEE Sensors Journal 2026 Review、ISCAS 2025 Challenges and Trends、TBioCAS 2024 Live Demonstration）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 68 篇中机构署名与上表锚一致 62 篇、无署名但图内合著圈命中 2 篇、其余 4 篇为 Minseob Lee 的 Samsung 署名篇（图内已有其 Samsung 署名 TVLSI 2023（与 POSTECH 合著者 Seongun Bae/Jae-Yoon Sim 共同署名）与 Samsung ISSCC 2026 雷达篇，本批 4 篇合著簇与之大面积重合，判定同一人转入 Samsung 后产出）。Jie Yang 入选 54 篇全部署名 Westlake University、带 ORCID 的 13 篇 ORCID 全为同一值，合著簇以 Mohamad Sawan/Fengshi Tian/Jinbo Chen/Hui Wu 互锁，且与图内已入的西湖大学 ISSCC 2026 采样 PLL 篇共享合著者 Zhao Zhang，判定 CenBRAIN 簇与图内 Jie Yang 为同一人（图内另一篇 LDO 安全 TCAS-I 的合著簇与西湖簇零重合，疑为既有同名合并，合并入主表时建议另行核查拆分，本批未改主表）；Xuqiang Zheng 入选 8 篇带 ORCID 的 3 篇 ORCID 全为同一值，无署名 2 篇为澳门时期 BBCDR/PAM-4 发射机、合著者 Yong Chen/Pui-In Mak 在图内合著圈；Stan van der Ven 入选 1 篇署名 imec 且带 ORCID、合著圈命中；Jeiyoung Lee 入选 1 篇署名 Samsung 且合著者 Xingliang Zhao/Chih-Wei Yao 在图内合著圈。同名/存疑剔除 43 篇：Jie Yang 的海洋声学 TAES 2 篇、Hangzhou Dianzi University 自动化簇 2 篇、Wuhan University of Technology GNSS 簇 3 篇及 Northeastern University SiC VCO、UESTC 腔体滤波器、上海交通大学光流、选择模型各 1 篇；Wen Yang 的南通大学介质天线/滤波器簇 4 篇及三峡大学光互连、GaN TDDB、分布式状态估计各 1 篇（无一篇署名 HKUST）；Zhiyu Liu 的 University of Sheffield TWC 1 篇，及同为 HKUST 署名但属 Patrick Yue 组 GaN 功率放大器方向、无 ORCID 且合著圈与图内 Howard Luong 簇零重合的 VLSI 2026 一篇（判定存疑剔除）；Chao Tang 的合肥大学动作识别、南华理工大学强化学习、西安交通大学 EEG 各 1 篇；Jun Chang 的武汉大学目标检测、云南大学 OTFS 各 1 篇；Yixiao Luo 的华中科技大学 PMSM 电机控制簇 8 篇（ORCID 一致但与图内西电 ADC 簇无关）；Zihao Zhu 的北京邮电大学低空通信、哈尔滨工业大学 MVDC 变换器各 1 篇；Yizhuo Wang 的香港理工大学波束成形、北京理工大学 SpMV 2 篇、西安电子科技大学电离层通信 1 篇；Yu Fu 的湖南师范大学聚类、北京理工大学无线电能传输 2 篇、国防科技大学无线调度 1 篇。拼音同名风险较高者（Jie Yang、Wen Yang、Zhiyu Liu、Chao Tang、Jun Chang、Yixiao Luo、Zihao Zhu、Yizhuo Wang、Yu Fu）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–19 各批次）+ `data/graph.json` papers：DOI 集合 6,926、归一标题 6,989（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 235 篇，其中已有 119 篇剔除（DOI 命中 119、仅标题命中 0）、非研究剔除 5 篇、同名存疑剔除 43 篇，逐人净增 68 篇、唯一 DOI 68 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（如 Minseob Lee 的 ISSCC 2024 与 JSSC 2024 Wi-Fi 收发机、RFIC 2025 与 TMTT 2026 雷达收发机；Jie Yang 的 ISCAS 2022 与 TBioCAS 2023 任务感知压缩、ISCAS 2025 与 TBioCAS 2026 自适应伪电阻、CICC 2024 与 JSSC 2025 稀疏 SNN 加速器），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TBioCAS 21、ISCAS 14、ESSCIRC 7、CICC 4、JSSC 4、TCSI 4、TCAS-I 3、A-SSCC 2、ISSCC 2、TCAS-II 2、DATE 1、IEEE Sensors Journal 1、IMS 1、RFIC 1、TMTT 1。
- 年份：2026 17、2025 16、2024 12、2023 13、2022 7、2021 3。
- topic：digital/EDA 24、transceiver/RF 14、analog/mixed-signal 10、sensor/reference 7、ADC/DAC 5、wireline/optical 3、power 3、VCO/oscillator 2。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；68 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Xuqiang Zheng 667、Jie Yang 999、Wen Yang 988、Zhiyu Liu 987、Amr I. Eissa 949、Minseob Lee 185、Chao Tang 995、Yiyun Mao 773、Stan van der Ven 867、Daxu Zhang 170、Jun Chang 1000、Yixiao Luo 819、Zihao Zhu 985、Yizhuo Wang 1000、Yu Fu 1000、Jinhai Xiao 759、Hongshuai Zhang 909、Jeiyoung Lee 4。除 Minseob Lee、Daxu Zhang、Jeiyoung Lee 外末位均靠后，虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Jun Chang、Yizhuo Wang、Yu Fu 末位 1000，截断风险最高。
- 净增 0 的 13 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 17 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
