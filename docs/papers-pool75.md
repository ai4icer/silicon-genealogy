# 芯谱论文覆盖第七十五圈（18 位完整，净增 29；Heiner Bauer 补查仍 500）

日期：2027-01-02。本批产出 `papers_pool75.csv`（净增 29 篇）与本文件，未改 graph/site/主表，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第七十四圈「余量供下圈」队列在当前基线复算续排取满 18 位，18 位全部完整，本圈无 429。另在 18 位之外优先补查 Heiner Bauer 机构限定一槽，第四次返回 HTTP 500，无净增，不计入 18 位完整数口径。

## 选人（余量队列在当前基线复算）

基线 `data/graph.json`（学者 25,181、论文 9,323，HEAD dca896b Expand71）。第七十四圈余量队列在当前基线按同排序（last_year、paper_count、姓名升序）复算，18 位均为 2 篇/2023、有简介、领域标签非空，姓名未出现在既往 pool 已选表：Jongbaeg Kim、Joon-Mo Yoo、Juehan Yang、Julien Bourgeois、Jun Huang、Junyao Wang、Junzhe Wang、Khaled Khalaf、Kodai Ueyoshi、Koen Goetschalckx、Kunmo Kim、Lara Novaresi、Li Chen、Linzhi Tao、Lu Wang、Luqiang Duan、Makoto Takamiya、Marcin Kacki。队列中 Khuram Shehzad 与本批先选的 Joon-Mo Yoo 共享图内一篇（TPEL 2023 wireless power receiver），按同簇规则跳过并记 deferred；Martin Anderson、Mattias Palm、My-Chien Yee 已在往圈选过、跳过不重选。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Jongbaeg Kim→Yonsei University（经 Youngcheol Chae 簇）、Joon-Mo Yoo→Sungkyunkwan University（经 Kang-Yoon Lee 簇，图内与本批论文署名一致）、Juehan Yang→Institute of Semiconductors, Chinese Academy of Sciences（经 Liyuan Liu 簇，本批论文署名一致）、Julien Bourgeois→Universite de Franche-Comte（经 Benoît Piranda 簇推定）、Jun Huang→Nanjing University of Aeronautics and Astronautics（经 Weiqiang Liu 簇推定；其图内两篇分属 FinFET 建模与 SAR ADC 两簇、无交集合著，疑图内同名合并，待集成时核）、Junyao Wang→University of California, Irvine（经 Mohsen Imani 簇，本批论文署名一致）、Junzhe Wang→Westlake University（经 Jie Yang 簇推定）、Khaled Khalaf→imec（经 Piet Wambacq 簇，本批 2024 年两篇署名 Pharrowtech, Leuven）、Kodai Ueyoshi→imec（经 Marian Verhelst 簇）、Koen Goetschalckx→KU Leuven（经 Marian Verhelst 簇）、Kunmo Kim→University of California, Berkeley（经 Elad Alon 簇）、Lara Novaresi→University of Pavia（经 Andrea Mazzanti 簇）、Li Chen→Xidian University（经 Zhangming Zhu 簇）、Linzhi Tao→University of Texas at Austin（经 Nan Sun 簇推定，本批 JSSC 2025 署名 University of Electronic Science and Technology of China）、Lu Wang→Fuzhou University（经 Xing Huang 簇推定）、Luqiang Duan→Tsinghua University（经 Wei Deng/Baoyong Chi 簇）、Makoto Takamiya→University of Tokyo（图内与本批论文署名一致）、Marcin Kacki→Dartmouth College（经 Charles R. Sullivan 簇推定）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：按同排序（同簇去重规则对下批已选者重新执行）在 Marcin Kacki 之后续排前列为 Marco Mattavelli、Marek S. Rylko、Maria Eugenia Inda、Maurice Beghetti、Md Jubayer Shawon、Mengming Zhang、Mengwei Si、Michael P. Beakes、Miguel Jimenez、Min Luo、Ming-Wei Weng、Mingyen Lee、Minkyu Je、Minwo Wang、Mohamed Khalil Bouchoucha、Mohanalingam Kathaperumal、Mohsen Imani、Mustafa Besirli、Mutee ur Rehman、Myungjun Kim、Nanshu Lu、Nathan Slager、Nathan Tessema Ersaro、Neha Bajpai、Ningjie Wei、Niraj K. Jha、Olav Tirkkonen、Panagiotis Giounanlis、Paul R. Genssler、Peidi Chen、Peilin Song 等（均为 2 篇/2023，当前基线复算；Marek S. Rylko 与本圈 Marcin Kacki 同篇两篇、Mohsen Imani 与本圈 Junyao Wang 同篇两篇，下圈若选其同簇者须按规则跳过并记 deferred）；Martin Anderson、Mattias Palm、My-Chien Yee 已在往圈选过、跳过不重选；本圈 deferred 的 Khuram Shehzad 与第五十二至七十四圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理；Heiner Bauer 机构限定已连续四轮 HTTP 500（第七十三圈两次、第七十四圈一次、本圈一次），下圈可再优先补查一槽。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Jongbaeg Kim | analog | Yonsei University | 2 | 0 | 完整 |
| Joon-Mo Yoo | power/rf/rfic | Sungkyunkwan University | 2 | 1 | 完整 |
| Juehan Yang | analog/digital/eda | Institute of Semiconductors, Chinese Academy of Sciences | 2 | 3 | 完整 |
| Julien Bourgeois | analog | Universite de Franche-Comte | 2 | 0 | 完整 |
| Jun Huang | adc/device | Nanjing University of Aeronautics and Astronautics | 2 | 0 | 完整 |
| Junyao Wang | analog/digital/eda | University of California, Irvine | 2 | 2 | 完整 |
| Junzhe Wang | digital/eda | Westlake University | 2 | 0 | 完整 |
| Khaled Khalaf | rf/rfic | imec | 2 | 3 | 完整 |
| Kodai Ueyoshi | digital/eda | imec | 2 | 1 | 完整 |
| Koen Goetschalckx | digital | KU Leuven | 2 | 0 | 完整 |
| Kunmo Kim | analog/serdes | University of California, Berkeley | 2 | 0 | 完整 |
| Lara Novaresi | device/rf/rfic | University of Pavia | 2 | 0 | 完整 |
| Li Chen | adc | Xidian University | 2 | 0 | 完整 |
| Linzhi Tao | adc/analog | University of Texas at Austin | 2 | 1 | 完整 |
| Lu Wang | analog/digital/eda | Fuzhou University | 2 | 0 | 完整 |
| Luqiang Duan | rf/rfic | Tsinghua University | 2 | 0 | 完整 |
| Makoto Takamiya | pll/power | University of Tokyo | 2 | 18 | 完整 |
| Marcin Kacki | power | Dartmouth College | 2 | 0 | 完整 |

合计净增 **29 篇**（唯一 DOI 29，逐人合计亦 29，批内无合著重复）。18 位之外补查 Heiner Bauer 机构限定一槽 HTTP 500、净增 0，不计入上表。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒，与本轮 DOI 逐篇复核串行共用同一 Crossref 预算。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Heiner Bauer 仅补机构限定一槽（`query.author=Heiner Bauer` + `query.affiliation=Technische Universitaet Dresden`）。请求账目：计划 37 槽位（18 位 ×2 + Heiner Bauer 补查 1），共发出 37 次请求，36 次 200、1 次 HTTP 500（Heiner Bauer 机构限定，连续第四次）、0 次 429；36 个成功槽位中 33 个返回满页 1000 条（Khaled Khalaf 机构限定 24 条、Kodai Ueyoshi 机构限定 3 条、Koen Goetschalckx 机构限定 950 条为全量）。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十四圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十四圈一致，并已按第七十四圈教训修正脚本：International Conference on Circuits and Systems（ICCS）不再误归 ISCAS。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（连字符名须两段齐全、首字母不算、中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk/live demonstration 等非研究条目。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 29 篇构成：Makoto Takamiya 18 篇——TPEL 7、TCAS-I 5、JSSC 2、VLSI 2、CICC/TIE 各 1，2021–2026，署名 Institute of Industrial Science, The University of Tokyo（多篇无署名但 ORCID 0000-0003-0289-7790 全程一致）、合著 Hao Qiu/Katsuhiro Hata/Po-Hung Chen 簇与图内一致。Juehan Yang 3 篇——EDL 2、TED 1，ORCID 0000-0002-7379-1080 三篇一致、合著 Yue-Yang Liu/Zhongming Wei 簇与图内两篇一致。Khaled Khalaf 3 篇——TMTT 2021（合著 Xinyan Tang/Giovanni Mangraviti/Piet Wambacq 与图内 JSSC 2023 同簇）、JSSC 2024 与 RFIC 2024（署名 Pharrowtech, Leuven，ORCID 0000-0002-0063-0120 两篇一致，合著 Kaijie Ding 簇一致）。Junyao Wang 2 篇——DAC 2024、TCAD 2025，署名 University of California, Irvine、ORCID 0009-0002-2672-0826 两篇一致，TCAD 合著 Mohsen Imani 与图内一致。Joon-Mo Yoo 1 篇——TCAS-II 2022，署名 Sungkyunkwan University、合著 Kang-Yoon Lee 簇与图内两篇一致。Kodai Ueyoshi 1 篇——TCAS-I 2021 3D-Stacked SRAM（合著 Masato Motomura/Tadahiro Kuroda，无署名/ORCID；姓名罕见且同属 SoC 方向，按同一人入图，合并时可复核）。Linzhi Tao 1 篇——JSSC 2025，合著 Haoyu Zhuang/Qiang Li 与图内 CICC 2023 两篇同簇、ORCID 0009-0003-4713-513X，署名 University of Electronic Science and Technology of China。
- 同名/存疑剔除 11 篇：Jun Huang 4 篇（TMTT 2022 Beihang University 射线追踪、MWTL 2025 Hangzhou Dianzi University、TAES 2026 City University of Hong Kong 雷达机器学习、TMC 2026 South Dakota State University，合著圈与图内两簇均无交集）；Junyao Wang 3 篇（TCSI 2022 Taiyuan University of Science and Technology 图像融合、IEEE Sensors Journal 2026 两篇分署 Harbin Institute of Technology 与 Ludong University，ORCID 互异且与本人不一致）；Junzhe Wang 3 篇（TKDE 2024 Harbin Institute of Technology 推荐系统、TMC 2024 Peking University WiFi 感知、TVT 2025 Beijing University of Posts and Telecommunications，合著圈与图内 Westlake 簇无交集）；Li Chen 1 篇（TPDS 2024 联邦学习，署名 Zhongguancun Laboratory，合著圈与图内 Xidian 本人无交集）。非研究剔除 1 篇（Makoto Takamiya 的 TCAS-I 2023 Review，ORCID 与本人一致但为综述、不作研究论文入图）。venue 误归剔除 0 篇。年份存疑剔除 0 篇。near-miss（姓名不精确、未入候选）0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–74 各批次）+ `data/graph.json` papers：DOI 集合 9,271、归一标题 9,330（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 71 篇，其中已有重复 30 篇、同名/存疑剔除 11 篇、非研究剔除 1 篇、净增逐人合计 29 篇（唯一 DOI 29）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类口径，按学者方向人工归类（Makoto Takamiya 全 power、Juehan Yang device、Junyao Wang/Kodai Ueyoshi digital/EDA、Khaled Khalaf/Joon-Mo Yoo transceiver/RF、Linzhi Tao ADC/DAC），合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：TPEL 7、TCAS-I 6、JSSC 4、EDL 2、VLSI 2、CICC 1、DAC 1、RFIC 1、TCAD 1、TCAS-II 1、TED 1、TIE 1、TMTT 1。
- 年份：2021 8、2022 3、2023 5、2024 6、2025 4、2026 3。
- topic：power 18、transceiver/RF 4、digital/EDA 3、device 3、ADC/DAC 1。

## 复核与漏检披露

- **请求账目**：37 槽位共发出 37 次请求，36 次 200、1 次 HTTP 500、0 次 429。18 位完整；18 位之外的 Heiner Bauer 机构限定补查第四次 HTTP 500（第七十三圈两次、第七十四圈一次、本圈一次），其主查询第七十三圈已完整但无精确匹配，机构限定仍未完，如实披露，下圈可再优先补查其机构限定一槽。
- 逐 DOI 复核：本批未做抽样复核；29 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Jongbaeg Kim 105、Joon-Mo Yoo 948、Juehan Yang 134、Julien Bourgeois 502、Jun Huang 997、Junyao Wang 999、Junzhe Wang 988、Khaled Khalaf 838、Kodai Ueyoshi 412、Koen Goetschalckx 2、Kunmo Kim 16、Lara Novaresi 8、Li Chen 993、Linzhi Tao 104、Lu Wang 995、Luqiang Duan 193、Makoto Takamiya 142、Marcin Kacki 1。Junyao Wang 999、Jun Huang 997、Lu Wang 995、Li Chen 993、Junzhe Wang 988 接近满页上限（均为常见名），截断风险最高，其净增为下限口径。图内论文召回：Jun Huang 的图内 JEDS 2023 与 ISCAS 2021、Junzhe Wang 的图内 BioCAS 2023、Kodai Ueyoshi 的图内 ISSCC 2022 未在 venue 候选中出现（Khaled Khalaf 图内 ESSCIRC 2017、Makoto Takamiya 图内 JSSC 2011 在窗口外，不计漏检），其余窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 11 位（Jongbaeg Kim、Julien Bourgeois、Jun Huang、Junzhe Wang、Koen Goetschalckx、Kunmo Kim、Lara Novaresi、Li Chen、Lu Wang、Luqiang Duan、Marcin Kacki）候选 2–4 篇全重复或同名剔除，不代表无论文，见方法节。
