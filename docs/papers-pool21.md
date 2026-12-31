# 芯谱论文覆盖第二十一圈（18 位薄覆盖学者）

日期：2026-12-31。本批只写 `data/papers_pool21.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool21-raw/`（不进公开仓）。

## 选人

避开前二十圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024、有机构锚）选 18 位，覆盖 device/rfic 等领域（候选池 140 位，其中 adc/power/serdes/trx/rfid 各 0 位、digital/eda 各 2 位同为首字母缩写名、Crossref 精确匹配不可靠未选，device 3 位中 2 位为首字母缩写名未选、rfic 36 位，故优先稀有领域；按稀有度排序取 device 1 位 + rfic 前 17 位补满 18 位）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Tian Xia | device/pll | University of Vermont | 2 | 14 |
| Joonhoi Hur | pll/rf/rfic | Samsung Semiconductor | 3 | 4 |
| Ran Li | pll/rf/rfic | imec-Netherlands, Eindhoven | 3 | 0 |
| Shuja Andrabi | analog/pll/rf/rfic | MediaTek | 3 | 0 |
| Su Han | pll/rf/rfic | Tsinghua University | 3 | 0 |
| Weiwei Yan | analog/pll/rf/rfic | Institute of Microelectronics of the Chinese Academy of Sciences | 3 | 1 |
| Zhiping Yu | analog/pll/rf/rfic | Tsinghua University | 3 | 6 |
| Zijing Yuan | pll/rf/rfic | Beijing University of Technology | 3 | 0 |
| Ziyang Jiao | pll/rf/rfic | Fudan University | 3 | 0 |
| Babak Zamanlooy | pll/rf/rfic | TSMC Ottawa | 4 | 0 |
| Chuancheng Wu | pll/rf/rfic | Peking University | 4 | 0 |
| Fei Song | analog/pll/rf/rfic | XINYI Information Technology | 4 | 2 |
| Fengjun Chen | analog/pll/rf/rfic | Hong Kong University of Science and Technology (Guangzhou) | 4 | 0 |
| Junyang Yin | analog/pll/rf/rfic | Tsinghua University | 4 | 0 |
| Zhijie Chen | analog/pll/rf/rfic | Beijing University of Technology | 4 | 6 |
| Bufan Zhu | pll/rf/rfic | Tsinghua University | 5 | 0 |
| Fei Feng | analog/pll/rf/rfic | Zhejiang University | 5 | 0 |
| Lei Chen | analog/pll/rf/rfic | Samsung Semiconductor | 5 | 0 |

合计净增 **33 篇**（唯一 DOI；逐人合计亦 33 篇，本批无两人共同署名篇）。Tian Xia 14 篇为图内种子圈（PLL）外的 University of Vermont PUF/传感与水质监测顶会顶刊产出，逐篇署名/ORCID/合著簇一致后保留（见消歧）；其余 12 位净增 0（venue 候选依次 5/2/6/3/3/2/4/6/4/5/7/3 篇，其中同名/存疑剔除 2/0/3/0/0/0/0/2/0/0/3/2 篇、其余全部已入图），如实保留在表中。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 请求，36 个 200、**无 429**，未查 0 位。
- venue 口径同第二十圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第二十圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction/erratum/survey 等非研究条目（本批剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID：逐人入选 33 篇中机构署名与上表锚一致 29 篇、其余 4 篇逐类核对保留——Tian Xia 的 TCAD 2024 署名 Marvell Semiconductor（Burlington, VT），ORCID 与其 University of Vermont 簇一致且合著者 Eric Hunt-Schroeder 与署名簇互锁；Zhiping Yu 的 TCAS-I 2026 两篇署名 Hangzhou Dianzi University，但 ORCID 与图内已入的清华大学 TMTT 两篇及本批清华署名篇全为同一值、且同属功率放大器方向，判定同一人合作/兼职产出，ISCAS 2025 SRAM 存算一体篇署名 Zhejiang University，与 ORCID 核实过的 RLPlanner 系列共享合著者 Xiaolei Zhu，判定同一人。Tian Xia 入选 14 篇带 ORCID 的 10 篇 ORCID 全为同一值，合著簇以 Eric Hunt-Schroeder/Soheyl Faghir Hagh/Parmida Amngostar/Wenzhe Chen 互锁；Zhiping Yu 入选 6 篇带 ORCID 的 4 篇 ORCID 全为同一值；Zhijie Chen 入选 6 篇带 ORCID 的 5 篇 ORCID 全为同一值（含 TED 2023 量子点光电探测器篇，署名同校且 ORCID 一致）；Joonhoi Hur 入选 4 篇全部署名 Samsung 且图内合著圈命中；Weiwei Yan 入选 1 篇 TED 2023 署名中国科学院微电子研究所且合著者 Bo Li 与其图内三篇 PLL 论文共同署名（方向为 SOI 器件，与 PLL 簇同所同合著者，保留并在此披露）；Fei Song 入选 2 篇全部署名 XINYI 且合著者 Jiayoon Ru/Zherui Zhang/Lei Wang 在图内合著圈（图内已入的 CS-Fusion PLL 篇亦署名 XINYI）。同名/存疑剔除 25 篇：Tian Xia 的西安交通大学、南京航空航天大学、澳门大学、国防科技大学、上海交通大学各 1 篇；Ran Li 的负荷预测 TSG、无署名与香港中文大学空间网络 TMC 各 1 篇（无一篇署名 imec）；Su Han 的 Nature Electronics 二维晶体管簇 3 篇（署名方向为 Ye Zhou 组、ORCID 与图内清华 PLL 簇不同，判定同名不同人）；Fei Song 的澳门大学 AC/DC 变换器簇 2 篇（合著者 Shousheng Han/Yan Lu 在图内合著圈，但与 XINYI RF/PLL 簇零重合，疑图内节点合并了 XINYI 与澳门/清华功率变换器两位同名者，合并入主表时建议另行核查拆分，本批按存疑剔除、未改主表）、北京交通大学簇 2 篇、南京理工大学簇 2 篇；Fengjun Chen 的中国工程物理研究院太赫兹簇 2 篇；Zhijie Chen 的卫星视频检测、嫦娥五号雷达各 1 篇；Fei Feng 的重庆大学变换器、SUNY Maritime 虚拟电厂各 1 篇及 EAI 会议 1 篇；Lei Chen 的图像密码、AI 生成图像检测各 1 篇。拼音同名风险较高者（Tian Xia、Ran Li、Su Han、Weiwei Yan、Zhiping Yu、Fei Song、Zhijie Chen、Fei Feng、Lei Chen）入选篇署名、ORCID 或合著簇逐篇一致后保留。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–20 各批次）+ `data/graph.json` papers：DOI 集合 6,994、归一标题 7,057（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 108 篇，其中已有 50 篇剔除（DOI 命中 50、仅标题命中 0）、非研究剔除 0 篇、同名存疑剔除 25 篇，逐人净增 33 篇、唯一 DOI 33 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版多组（如 Tian Xia 的 ISSCC 2024 与 TVLSI 2023/TCAD 2024/TCAS-I 2026 PUF 系列；Zhijie Chen 的 ISCAS 2024 与 TPEL 2026 无电容 LDO；Zhiping Yu 的 DATE 2024 与 TCSI 2026 RLPlanner），不同 DOI/venue，保留并在此披露。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 未用 Magpie：选人按候选池稀有领域确定性排序，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 5、IEEE Sensors Journal 4、TCAS-I 4、ISSCC 2、RFIC 2、TBioCAS 2、TED 2、TVLSI 2、DATE 1、IMS 1、TCAD 1、TCAS-II 1、TCSI 1、TGRS 1、TITS 1、TMTT 1、TPEL 1、VLSI 1。
- 年份：2026 9、2025 7、2024 9、2023 6、2022 2。
- topic：analog/mixed-signal 13、transceiver/RF 11、power 3、digital/EDA 2、wireline/optical 1、PLL 1、sensor/reference 1、ADC/DAC 1。

## 复核与漏检披露

- **无 429，未查 0 位**；18 位主查询与机构补召回全部完成（36/36 个 200）。
- 逐 DOI 复核：本批未做抽样复核；33 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- 主查询精确匹配末位位置：Tian Xia 999、Joonhoi Hur 365、Ran Li 1000、Shuja Andrabi 157、Su Han 932、Weiwei Yan 589、Zhiping Yu 974、Zijing Yuan 446、Ziyang Jiao 810、Babak Zamanlooy 主查询无精确匹配（前列为 Behnoosh Zamanlooy，机构补召回得 2 篇、均已入图）、Chuancheng Wu 376、Fei Song 997、Fengjun Chen 828、Junyang Yin 698、Zhijie Chen 997、Bufan Zhu 328、Fei Feng 972、Lei Chen 997。末位靠后者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Ran Li 末位 1000，截断风险最高。
- venue 归一误判 3 篇均在同名剔除内、未入选：TrustCom 会议误归 TCOM、Telecommunications and Signal Processing 会议误归 TSP、EAI 的 IEDM 2024（Informatization Economic Development and Management）误归 IEDM，合并时勿按候选计数引用。
- 净增 0 的 12 位为已入图占比较高或同名存疑剔除，不代表无论文。
- 2026 年入选 9 篇含 Crossref published-print 年份口径的 2026 刊期/会议篇；合并时如需与 online 年份对齐须另行披露。
