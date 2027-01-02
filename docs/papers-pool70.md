# 芯谱论文覆盖第七十圈（18 位完整，净增 44）

日期：2027-01-02。本批产出 `papers_pool70.csv`（净增 44 篇）与本文件，未改 graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第六十九圈「余量供下圈」队列在当前基线复算，1 位因同簇去重跳过并以队列续排替补，18 位全部完成抓取与分析。

## 选人（续排名单在当前基线复算）

基线 `data/graph.json`（学者 24,072、论文 8,962，HEAD 36bc33a Expand66）。第六十九圈余量队列前 18 位（Amir Laufer、Anand Bulusu、Anchit Proch、Andreas Kurth、Arindam Mallik、Arslan Riaz、Atul Wokhlu、Bahlakoana Mabetha、Bao H. Lam、Benoît Piranda、Bernardo Tacca、Bert Moons、Binbin Chen、Bochao Zhao、Byeonghwa Cho、Caolei Pan、Chenggang Li、Chih-Sheng Chang）复算：18 位均为有简介、领域标签非空、姓名未出现在既往 pool 已选表，全部符合薄覆盖口径（均为入图 2 篇、last_year 2023）；其中 Anchit Proch 与 Anand Bulusu 同篇（TCAS-I 2022/TCAS-II 2023），按同簇去重规则跳过并记为 deferred。替补按同排序（last_year、paper_count、姓名升序）队列在 Chih-Sheng Chang 之后续排、同簇去重后取首位：Ching-Hao Hsu（2 篇/2023，有简介、领域标签非空、姓名未出现在既往 pool 已选表）。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Amir Laufer→Intel（图内 ISSCC 2022/JSSC 2023 署名 Intel Jerusalem，一致）、Anand Bulusu→Indian Institute of Technology Roorkee（图内 TCAS-I 2022/TCAS-II 2023 署名一致）、Andreas Kurth→ETH Zurich（经 Luca Benini 簇，图内 DAC 2023 署名 ETH Zurich IIS，一致）、Arindam Mallik→KU Leuven（经 Marian Verhelst 簇推定，图内 DIANA 实际署名 imec Leuven）、Arslan Riaz→Massachusetts Institute of Technology（经 Anantha P. Chandrakasan 簇推定，图内 JSSC 2023 与本批论文实际署名均为 Boston University，另 1 篇署名 Lahore University of Management Sciences）、Atul Wokhlu→University of Michigan（经 David D. Wentzloff 簇推定，图内 TCAS-I 2023 实际署名 Everactive Inc.）、Bahlakoana Mabetha→Dartmouth College（经 Jason Thaine Stauth 簇，图内署名一致）、Bao H. Lam→University of California, San Diego（经 Patrick P. Mercier 簇，图内署名一致）、Benoît Piranda→University of Michigan（经 David T. Blaauw/Dennis Sylvester 簇推定，图内实际署名 FEMTO-ST Institute/University of Franche-Comté）、Bernardo Tacca→imec（图内署名一致）、Bert Moons→KU Leuven（简介博士校，图内合著 Marian Verhelst）、Binbin Chen→Tongji University（经 C.-J. Richard Shi 簇推定，图内与本批论文实际署名均为 Fudan University）、Bochao Zhao→Xidian University（经 Xiaohua Ma/Yue Hao 簇推定，图内 MWTL 实际署名 China Academy of Space Technology (Xi'an)）、Byeonghwa Cho→Yonsei University（经 Youngcheol Chae 簇，图内署名一致）、Caolei Pan→University of Macau（图内署名一致）、Chenggang Li→Tsinghua University（经 Baoyong Chi 簇，图内署名一致）、Chih-Sheng Chang→TSMC（经 Iuliana P. Radu/Matthias Passlack 簇推定）、Ching-Hao Hsu→TSMC（图内 IEDM 2023 署名 TSMC Corporate Research，一致）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Chris Marshall、Chun Zhang、Dabin Wu、Danyu Yang、David J. Perreault、David M. Giuliano、Debjyoti Bhattacharjee、Deisy Formiga Mamedes、Deniz Onural、Dian Zhou、Diederik Verkest、Diego Barrettino、Dongdong Ma、Donglai Xu、Dongming Duan、Dongming Wang、Fanfan Li、Fei Guo、Fei Qiao、Fei Shan、Feng Lin、Filippo Schembari、Florian Kelber、Frank Gurkaynak、Frank Liu、Gangjun Xiao、Garrett J. Blair、Gerben Doornbos、Gordy Carichner、Goutam Chattopadhyay 等（均为 2 篇/2023，当前基线复算）。本圈同簇 deferred（Anchit Proch）与第五十二至六十九圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Amir Laufer | serdes | Intel | 2 | 1 | 完整 |
| Anand Bulusu | analog/pll | Indian Institute of Technology Roorkee | 2 | 21 | 完整 |
| Andreas Kurth | digital/eda | ETH Zurich | 2 | 1 | 完整 |
| Arindam Mallik | digital/eda | KU Leuven | 2 | 4 | 完整 |
| Arslan Riaz | analog | Massachusetts Institute of Technology | 2 | 7 | 完整 |
| Atul Wokhlu | power | University of Michigan | 2 | 0 | 完整 |
| Bahlakoana Mabetha | power | Dartmouth College | 2 | 0 | 完整 |
| Bao H. Lam | analog/rf/rfic | University of California, San Diego | 2 | 0 | 完整 |
| Benoît Piranda | analog | University of Michigan | 2 | 0 | 完整 |
| Bernardo Tacca | analog | imec | 2 | 4 | 完整 |
| Bert Moons | digital | KU Leuven | 2 | 0 | 完整 |
| Binbin Chen | rf/rfic | Tongji University | 2 | 2 | 完整 |
| Bochao Zhao | rf/rfic | Xidian University | 2 | 1 | 完整 |
| Byeonghwa Cho | analog | Yonsei University | 2 | 0 | 完整 |
| Caolei Pan | power | University of Macau | 2 | 1 | 完整 |
| Chenggang Li | pll | Tsinghua University | 2 | 0 | 完整 |
| Chih-Sheng Chang | device | TSMC | 2 | 0 | 完整 |
| Ching-Hao Hsu | device | TSMC | 2 | 2 | 完整 |

合计净增 **44 篇**（唯一 DOI 44，逐人合计亦 44，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 28 个槽位返回满页 1000 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第六十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第六十九圈一致（APEC/COMPEL/JESTPE 排除、专题 Transactions 须含 Transactions on、GLSVLSI 全称排除、Wireless Communications/Mobile Computing 裸名收紧）。本批未发现 venue 误归。TCSI 含 Transactions on Circuits and Systems for Video Technology 与 for Artificial Intelligence（与既有批次口径一致）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认；连字符名须两段齐全），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 44 篇构成：Anand Bulusu 21 篇——EDL/ISCAS/TCAD/TED 2021 至 TVLSI 2026，署名 Indian Institute of Technology Roorkee、ORCID 0000-0002-3986-3730 与其图内 TCAS-I 2022/TCAS-II 2023 一致、合著 Sudeb Dasgupta/Neeraj Mishra/Lomash Chandra Acharya 簇全程一致（数篇无署名/ORCID，合著圈与负电容/近阈值方向一致，认定为本人）。Arslan Riaz 7 篇——MWTL 2021（署名 Lahore University of Management Sciences）与 A-SSCC 2023、ISSCC 2023、ESSCIRC 2025、JSSC 2025、TCAS-I 2025、CICC 2026（署名 Boston University），ORCID 0000-0002-2595-3954 与其图内 JSSC 2023 一致、合著 Rabia Tugce Yazicigil/Timur Zirtiloglu 簇一致。Arindam Mallik 4 篇——CICC 2021、ISCAS 2022 ×2、ISCAS 2023，署名 imec Leuven、合著 Peter Debacker/Diederik Verkest 簇与其图内 DIANA 一致。Bernardo Tacca 4 篇——ISSCC 2023、TBioCAS 2023/2026、VLSI 2024，署名 imec、ORCID 0000-0002-1653-9794 与其图内 JSSC 2023 一致。Binbin Chen 2 篇——CICC 2024、ISCAS 2025，署名 Fudan University、合著 Heyu Ren/Liangjian Lyu/C.-J. Richard Shi/Wenjun Gong 簇与其图内 RFIC 2022/TMTT 2023 一致。Ching-Hao Hsu 2 篇——IEDM 2022（署名 TSMC Corporate Research）、EDL 2025（署名 National Taiwan University），合著 Ang-Sheng Chou/Sui-An Chou 簇与其图内 IEDM 2023/VLSI 2022 一致。Amir Laufer 1 篇——OJ-SSCS 2024，署名 Intel Corporation、合著 Ahmad Khairi/Yoav Segal 簇与其图内 ISSCC 2022/JSSC 2023 一致。Andreas Kurth 1 篇——DATE 2021，合著 Bjorn Forsberg/Luca Benini 与其图内 TPDS 2022/DAC 2023 一致。Bochao Zhao 1 篇——TEMC 2024，署名 Xi'an Institute of Space Radio Technology、ORCID 0000-0002-8542-056X 与其图内 MWTL 2023 一致。Caolei Pan 1 篇——TCAS-I 2023，署名 Southern University of Science and Technology、ORCID 0009-0009-0593-2345 与其图内 JSSC 2023 一致、合著 Chenchang Zhan/Rui P. Martins/Chi-Seng Lam 簇一致。
- 同名/存疑剔除 13 篇：Binbin Chen 6 篇（署名 Singapore University of Technology and Design、ORCID 0000-0002-9584-0082 一致的同一同名簇 TWC 2022/TSG 2024/TIFS 2025/TMC 2026 ×2 共 5 篇，Beijing University of Technology 事件相机深度估计 TCSI 2026 1 篇，均非图内 Fudan University 本人）；Ching-Hao Hsu 5 篇（实为 Ching-Hsien Hsu，ORCID 0000-0002-2440-2771 一致的同一同名簇，TITS 2021 ×2、TII 2022、TPDS 2022、TMC 2023，非图内 TSMC 本人）；Bochao Zhao 1 篇（Tianjin University 电动汽车聚合 TSG 2025，ORCID 0000-0001-9546-3101 与图内本人 ORCID 0000-0002-8542-056X 不同，剔除）；Chenggang Li 1 篇（North China University of Science and Technology 图神经网络对抗攻击 TIFS 2026，合著圈与图内 Tsinghua University 本人无交集）。venue 误归剔除 0 篇，非研究剔除 1 篇（Ching-Hsien Hsu 的 TII 2021 guest editorial，同属上述同名簇），年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–69 各批次）+ `data/graph.json` papers：DOI 集合 8,910、归一标题 8,928（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 85 篇，其中已有重复 27 篇、同名/存疑剔除 13 篇、非研究剔除 1 篇、净增逐人合计 44 篇（唯一 DOI 44）。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：ISCAS 9、TCAS-II 4、TED 4、CICC 3、TCAD 3、EDL 2、ISSCC 2、TBioCAS 2、TCAS-I 2、TVLSI 2、A-SSCC 1、DATE 1、ESSCIRC 1、IEDM 1、JEDS 1、JSSC 1、MWTL 1、OJ-SSCS 1、TEMC 1、TUFFC 1、VLSI 1。
- 年份：2021 7、2022 9、2023 8、2024 9、2025 8、2026 3。
- topic：digital/EDA 14、analog/mixed-signal 13、transceiver/RF 4、device 4、power 3、sensor/reference 2、VCO/oscillator 2、ADC/DAC 1、wireline/optical 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完成分析。
- 逐 DOI 复核：本批未做抽样复核；44 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Amir Laufer 0、Anand Bulusu 376、Andreas Kurth 752、Arindam Mallik 572、Arslan Riaz 545、Atul Wokhlu 3、Bahlakoana Mabetha 8、Bao H. Lam 217、Benoît Piranda 60、Bernardo Tacca 31、Bert Moons 44、Binbin Chen 999、Bochao Zhao 788、Byeonghwa Cho 7、Caolei Pan 5、Chenggang Li 994、Chih-Sheng Chang 761、Ching-Hao Hsu 991。Binbin Chen 999、Chenggang Li 994、Ching-Hao Hsu 991 接近满页上限，截断风险最高，其净增为下限口径。图内论文召回：Amir Laufer 主查询精确匹配 0（靠机构限定补召回得全部 3 篇候选）、Bert Moons 与 Chih-Sheng Chang 的图内论文（JSSC 2023/VLSI 2022 与 IEDM 2023 ×2）未在 venue 候选中出现、Atul Wokhlu 的 ISSCC 2023 未出现，其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的 8 位（Atul Wokhlu、Bahlakoana Mabetha、Bao H. Lam、Benoît Piranda、Bert Moons、Byeonghwa Cho、Chenggang Li、Chih-Sheng Chang）候选 0–3 篇全重复或同名剔除，不代表无论文；其中 Chenggang Li 净增 0 含同名剔除，见方法节。
