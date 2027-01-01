# 芯谱论文覆盖第四十三圈（18 位学者）

日期：2027-01-01。本批只写 `data/papers_pool43.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool43-raw/`（不进公开仓）。

## 选人（新口径）

第四十二圈文档指出旧薄覆盖候选池（bio+机构+领域、2–28 篇等分层）基本见底、仅余 5 位。本圈新口径（可复现，基线 HEAD d990879 的 `data/graph.json`）：余量 5 位（Adnan Gundel、William N. Carr、Anuranjan Jha、Dae Young Lee、Shih-Han Ku）+ 新口径队列前 13 位。新口径队列定义：姓名未出现在任何既有 `docs/papers-pool*.md`、有简介（bio_zh 或 bio_en）、领域标签（fields）非空、入图 1–2 篇、last_year ≥2018（候选池 2,287 位）；按（last_year 升序、paper_count 升序、姓名升序）排序，即图内最久未更新、篇数最薄者优先；贪心同簇去重——与本批已选者（含余量 5 位）共享任一图内论文者跳过并记为 deferred（本批跳过 11 位，见「余量供下圈」）。由此取前 13 位：Che-Wei Tien、Jahnavi Sharma、Niccolò Lacaita、Sunmin Jang、Ying Cao、Zhihong Luo（以上 1 篇/2018）、Ahmed I. Hussein、Andreas Springer、Ao Ba、Bo Chen、Chin-Yang Wu、Jabeom Koo、Lan-Chou Cho（以上 2 篇/2018）。下表「补前入图篇数」为当前 graph `paper_count`；机构锚取图内 institutions（余量 5 位）或 bio_en 明示机构、或图内合著簇机构（新口径 13 位多数无 institutions 记录，锚仅作消歧/补召回用，不宣称为其现职）：Che-Wei Tien 的 National Taiwan University 出自其 bio（NTU 硕士），Bo Chen 的 Nanyang Technological University、Chin-Yang Wu 与 Lan-Chou Cho 的 TSMC、Jabeom Koo 的 Cooper Union 出自各自 bio，其余为合著簇机构（Jahnavi Sharma→Columbia University，经 Harish Krishnaswamy；Niccolò Lacaita→University of Pavia，经 Andrea Mazzanti；Sunmin Jang→University of Michigan，经 Michael P. Flynn；Ying Cao→Xilinx，经 Parag Upadhyaya/Yohan Frans；Zhihong Luo→National University of Singapore，经 Chun-Huat Heng；Ahmed I. Hussein→Carnegie Mellon University，经 Jeyanandh Paramesh；Andreas Springer→FAU Erlangen，经 Robert Weigel；Ao Ba→imec，经 Yao-Hong Liu/Kathleen Philips）。

余量供下圈：新口径队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Qi Wang、Syed Feruz Syed Farooq（与 Qi Wang 共享图内论文，下批若选 Qi Wang 则按规则跳过 Syed）、Weixin Gai、Youngwoo Jo（以上 2 篇/2018），其后 Biying Xu、Chio-In Ieong、Gautam R. Gangasani（1 篇/2019），再后 Ahmad Sharkia、Ang Hu、Christian Mayr、Dongsheng Liu、Fahim ur Rahman、Fanyi Meng、Gerasimos Vlachogiannakis、Gian Nicola Angotzi、Herbert Knapp、Holger Eisenreich、Junyoung Song、Kefeng Zhang、Luca Berdondini 等（2 篇/2019）。本批 deferred 11 位（与本批已选者同簇）：Christian Wicpalek、Didem Turker、Mehmet Batuhan Dayanik、Sriharsha Vasadi、Stefan Tertinek、Thomas Bauernfeind、Thomas Mayer、Thomas Ussmueller、Tobias Buckel、Yohan Frans（2 篇/2018）、Daniel Weyer（2 篇/2021）；其 2021–2026 产出多半已随同簇已选者入批或与之重叠，后续圈次如再选须先逐 DOI 查重。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） |
|---|---|---|---:|---:|
| Adnan Gundel | analog/pll | New Jersey Institute of Technology | 2 | 0 |
| William N. Carr | analog/device/pll | New Jersey Institute of Technology | 2 | 0 |
| Anuranjan Jha | pll | Marvell | 1 | 0 |
| Dae Young Lee | trx | Samsung Electronics | 1 | 5 |
| Shih-Han Ku | analog | National Taiwan University | 1 | 0 |
| Che-Wei Tien | analog | National Taiwan University | 1 | 0 |
| Jahnavi Sharma | rf/rfic | Columbia University | 1 | 5 |
| Niccolò Lacaita | trx | University of Pavia | 1 | 0 |
| Sunmin Jang | adc | University of Michigan | 1 | 0 |
| Ying Cao | adc/analog | Xilinx | 1 | 1 |
| Zhihong Luo | pll | National University of Singapore | 1 | 1 |
| Ahmed I. Hussein | analog/digital/pll/rf/rfic | Carnegie Mellon University | 2 | 0 |
| Andreas Springer | pll | FAU Erlangen | 2 | 3 |
| Ao Ba | analog/digital/pll/rf/rfic | imec | 2 | 0 |
| Bo Chen | analog/digital/pll/rf/rfic | Nanyang Technological University | 2 | 1 |
| Chin-Yang Wu | analog/pll | TSMC | 2 | 0 |
| Jabeom Koo | analog/pll/rf/rfic | Cooper Union | 2 | 0 |
| Lan-Chou Cho | analog/digital/pll/rf/rfic | TSMC | 2 | 0 |

合计净增 **16 篇**（唯一 DOI；逐人合计亦 16 篇，批内无合著重复）。净增 0 的 12 位（Adnan Gundel、William N. Carr、Anuranjan Jha、Shih-Han Ku、Che-Wei Tien、Niccolò Lacaita、Sunmin Jang、Ahmed I. Hussein、Ao Ba、Chin-Yang Wu、Jabeom Koo、Lan-Chou Cho）venue 候选均为 0 篇，不代表无论文（见漏检披露）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.affiliation=<上表机构锚>`（均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）。请求账目：18 人 × 2 = 36 槽位，共发出 36 次请求（36 个 200、0 个 429），一趟完成，未触发硬停/续跑。未调用 OpenAlex/Semantic Scholar（Crossref 召回足够，未触发换源）；Jahnavi Sharma 身份另以公开 bio 页核实（见消歧）。机构补召回返回条数偏少者 6 位（Anuranjan Jha 的 Marvell 0 条、Ying Cao 的 Xilinx 2 条、Ao Ba 的 imec 3 条、Jabeom Koo 的 Cooper Union 13 条、Lan-Chou Cho 的 TSMC 58 条、Chin-Yang Wu 的 TSMC 125 条，其净增为下限口径）；其余 12 位机构补召回均返回满页 1000 条。18 位主查询均满页 1000 条。
- venue 口径同第四十二圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第四十二圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配，入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview/correction/erratum/survey/review/keynote 主题演讲/forum 等非研究条目（本批非研究剔除 0 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 16 篇构成：Dae Young Lee 5 篇全部署名 Samsung Research / Samsung Electronics（6G Research Team / Advanced Communications Research Center），与锚一致，合著簇连续（Seong-Kyun Kim、Hyohyun Nam、Dongki Kim、Jungsik Kim 等），方向为 D/Ku 波段前端与倍频器，与图内 Samsung 时期收发机方向连续；Jahnavi Sharma 5 篇均无署名、合著圈与图内零重叠（Intel Labs 光互连簇：James Jaussi、Ganesh Balamurugan、Hao Li、Chun-Ming Hsu），身份经公开 bio 核实为同一人——Optica 讲座页（https://www.optica.org/events/webinar/2022/10_october/co-packaged_silicon-photonics_based_optical_transc/ ）载 Jahnavi Sharma 为 Intel Labs 研究员、Columbia University 电气工程 M.S./Ph.D.（2015/2017，CMOS 信号合成方向），与图内 Columbia/Krishnaswamy 的 2018 年 RSPLL 论文为同一人转至 Intel Labs 后产出，整簇保留；Andreas Springer 3 篇为 Johannes Kepler University Linz 时期产出（TCAS-I 2021、TCAS-II 2022 无署名，TCOM 2025 署名 JKU Linz Institute for Communications Engineering and RF-Systems），与图内 FAU Erlangen 锚不一致且合著圈与图内零重叠，但 3 篇作者 ORCID 一致为 0000-0001-8301-5184，且原始响应中另有一篇 2025 年条目与图内合著者 Robert Weigel 合著，证明 JKU 簇与图内 DPLL 极性发射机簇为同一人，整簇保留；Ying Cao 1 篇（JSSC 2022）署名 Xilinx, Inc. 与锚一致，合著 Shaojun Ma、Parag Upadhyaya、Yohan Frans 均在图内合著圈；Zhihong Luo 1 篇（TPEL 2022）无署名，合著 Chun-Huat Heng 在图内合著圈；Bo Chen 1 篇（TBioCAS 2022，期刊）署名 Nanyang Technological University 与锚一致，合著 Zhongyuan Fang、Kai Tang、Liheng Lou、Yuanjin Zheng 均在图内合著圈。ORCID 一致性：Andreas Springer 净增 3 篇 ORCID 全一致（图内无 ORCID 记录）；其余净增篇无 ORCID，靠机构署名/合著圈/公开 bio 判定。
- 同名/存疑剔除 16 篇：Dae Young Lee 1 篇（TAES 2021 CubeSat 磁姿态控制，意大利合著簇、无署名，与 Samsung 的 Dae Young Lee 无关）；Ying Cao 3 篇（TGRS 2026 两篇署名 China University of Geosciences、ORCID 一致为 0009-0000-3170-8907，地质遥感方向；TCAS-I 2025 署名 Shandong University 控制学院，多智能体博弈方向，均与图内 Xilinx 的 Ying Cao 无关）；Zhihong Luo 4 篇（IEEE Sensors Journal 2024/2025 三篇署名 Inner Mongolia University of Technology、ORCID 一致为 0000-0002-5501-7833，电力/振动信号方向；TCAS-I 2024 署名 Primarius Technologies, Shanghai 的开关电容变换器拓扑合成，合著圈与图内零重叠、身份未证实，存疑剔除）；Bo Chen 8 篇整簇外剔除（署名 Michigan Technological University、Argonne National Laboratory、Zhejiang University of Technology、Xidian University、Tianjin 等多机构，ORCID 至少 5 个互不相同，另有 1 篇 given 作 Bo-Chun、署名 National Yang Ming Chiao Tung University 的 NoC 加速器论文，均与图内 Nanyang Technological University 的 Bo Chen 无关）。
- venue 误归剔除 1 篇：Andreas Springer 的 MeditCom 2023 无线嵌入式设备测试床论文（container 为 2023 IEEE International Mediterranean Conference on Communications and Networking (MeditCom)，含「tcom」子串误归 TCOM，MeditCom 会议不在 venue 口径内，身份本身无疑——署名 JKU Linz；第三十二圈 TrustCom、第四十二圈 ETCOM 误归同例）；年份存疑剔除 0 篇；非研究剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–42 各批次）+ `data/graph.json` papers：DOI 集合 7,809、归一标题 7,870（去 ISSCC session 编号前缀）；18 人 venue 候选逐人合计 33 篇，其中已有重复 0 篇、同名/存疑剔除 16 篇、venue 误归剔除 1 篇、非研究剔除 0 篇、年份存疑剔除 0 篇，净增逐人合计 16 篇、唯一 DOI 16 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.6）与既有库命中 0 篇。批次内有会议→期刊扩展版 2 组（Jahnavi Sharma 的 ISSCC 2021 光接收机与 JSSC 2022 扩展版、CICC 2021 VCSEL 发射机与 JSSC 2022 扩展版），不同 DOI/venue，保留并在此披露。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订（如 Dae Young Lee 的 MWTL 2024 倍频器因标题含「Input Power」归 power）。
- 未用 Magpie：选人按新口径确定性排序，事实逐篇核 Crossref 原始响应（Jahnavi Sharma 身份核公开 bio 页），模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 3、MWTL 2、TCAS-II 2、CICC 1、IMS 1、ISSCC 1、RFIC 1、TBioCAS 1、TCAS-I 1、TCOM 1、TPEL 1、VLSI 1。
- 年份：2025 3、2024 2、2023 1、2022 6、2021 4。
- topic：transceiver/RF 7、wireline/optical 5、power 2、PLL 1、analog/mixed-signal 1。

## 复核与漏检披露

- **无 429**：36 槽位一趟全部 200（其中 6 位机构补召回返回条数偏少，见上）。
- 逐 DOI 复核：本批未做抽样复核；16 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义。
- 主查询精确匹配末位位置：Adnan Gundel 未命中、William N. Carr 502、Anuranjan Jha 4、Dae Young Lee 995、Shih-Han Ku 未命中、Che-Wei Tien 未命中、Jahnavi Sharma 823、Niccolò Lacaita 未命中、Sunmin Jang 686、Ying Cao 998、Zhihong Luo 999、Ahmed I. Hussein 997、Andreas Springer 903、Ao Ba 未命中、Bo Chen 1000、Chin-Yang Wu 未命中、Jabeom Koo 28、Lan-Chou Cho 51。末位靠后或未命中者虽已做机构限定补召回，召回完整性仍有残余风险（Crossref 相关性排序单页 1000 截断），合并时可再以 ORCID/OpenAlex author id 复查；Bo Chen 末位 1000、Zhihong Luo 999、Ying Cao 998、Ahmed I. Hussein 997、Dae Young Lee 995 截断风险最高，Adnan Gundel、Shih-Han Ku、Che-Wei Tien、Niccolò Lacaita、Ao Ba、Chin-Yang Wu 主查询前 1000 无精确匹配，其净增为下限口径。Anuranjan Jha、Jabeom Koo、Lan-Chou Cho 精确匹配靠前，净增 0 非截断所致（Lan-Chou Cho 原始响应中确有 2022–2026 年 TSMC 署名条目，但 venue 均不在口径内）。
- 净增 0 的 12 位为 venue 候选为 0，不代表无论文。
