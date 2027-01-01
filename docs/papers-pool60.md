# 芯谱论文覆盖第六十圈（18 位完整，净增 86）

日期：2027-01-02。本批只写 `data/papers_pool60.csv`（净增 86 篇）与本文件，未改主表/graph/site，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录的 `expand57-papers/`（不进公开仓）。18 位两槽全部抓取完整，未触发 429。

## 选人（当前基线复算队列前 18 位）

基线 HEAD b2dc7f6（Expand56）的 `data/graph.json`（学者 22,243）。按第五十九圈口径在当前基线复算（姓名未出现在 pool1–50 文档含早期 batch 文档、且非第五十一至五十九圈已选与 deferred、有简介、领域标签非空、入图 1–2 篇、last_year ≥2018；候选池约 2,078 位），按（last_year 升序、paper_count 升序、姓名升序）排序。Expand56 新增简介带来 1 位插入者排在第五十九圈余量队列（Guoqi Li 起，均为 2 篇/2022）之前：Elnaz Ansari（1 篇/2022）；其后为余量队列 Guoqi Li、Gwanghyeon Jeong、Haixin Song、Hanxue Wang、Haosheng Zhang、Hayoung Kim、Hehe Gong、Hideyuki Nosaka、Hieu Minh Pham、Horacio Londoño-Ramírez、Hyunsu Park、Ilja Ocket、Jae-Woo Park、Ji-Hwan Kim、Jiahong Zhu、Jiaming Chu、Jianfeng Zhu。贪心同簇去重：Jan Genoe 与已选 Horacio Londoño-Ramírez 共享图内论文（µECoG 簇），本批 deferred 并顺延至 Jianfeng Zhu 入选，18 位彼此不共享任一图内论文。机构锚（仅作消歧/补召回用，不宣称为其现职）：Elnaz Ansari→Meta Reality Labs（图内 VLSI 2022 署名该机构）；Guoqi Li→Tsinghua University（图内篇署名该校）；Gwanghyeon Jeong→Korea Advanced Institute of Science and Technology（经 Songcheol Hong 簇）；Haixin Song→Tsinghua University（图内篇署名该校）；Hanxue Wang→Xidian University（图内篇署名该校）；Haosheng Zhang→Tokyo Institute of Technology（图内篇署名该校）；Hayoung Kim→University of California, San Diego（经 Andrew B. Kahng/Chung-Kuan Cheng 簇，其图内篇实际署名 Samsung Electronics）；Hehe Gong→Xidian University（经 Genquan Han/Yue Hao 簇，其候选篇实际署名 Nanjing University 等）；Hideyuki Nosaka→Tokyo Institute of Technology（经 Atsushi Shirane/Kenichi Okada 簇，其图内篇实际署名 NTT）；Hieu Minh Pham→Korea Advanced Institute of Science and Technology（经 Sang-Gug Lee/Minkyu Je 簇）；Horacio Londoño-Ramírez→imec（图内篇署名该机构）；Hyunsu Park→Korea University（图内篇署名该校）；Ilja Ocket→imec（经 Kristof Vaesen 簇）；Jae-Woo Park→Samsung Electronics（图内篇署名该公司）；Ji-Hwan Kim→Korea Advanced Institute of Science and Technology（经 Sang-Gug Lee 簇）；Jiahong Zhu→University of Electronic Science and Technology of China（图内篇署名该校）；Jiaming Chu→Tsinghua University（简介明示该校硕士）；Jianfeng Zhu→Massachusetts Institute of Technology（经 Ruonan Han 簇，其图内篇实际署名 University of Technology Sydney）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：队列续排（同排序、同簇去重规则对下批已选者重新执行）前列为 Jan Genoe（本批 deferred）、Jiawei Guo、Jiaxian Chen、Jiayan Wu、Jieyun Zhang、Jilan Lin、Jincheol Sim、Jiu Xiong、Joe Kennedy、Johan Vergauwen、Jongchan Woo、Jonghyuck Choi、Joseph Costello、Jun-Yu Yang、Junjie Feng、Junxiang Yang、Junyi Qiu、Kailong Zhao、Kambiz Samadi、Kangsik Kim 等（均为 2 篇/2022）。本批 deferred 1 位（Jan Genoe）。第五十一至五十九圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Elnaz Ansari | trx | Meta Reality Labs | 1 | 0 | 完整 |
| Guoqi Li | analog | Tsinghua University | 2 | 11 | 完整 |
| Gwanghyeon Jeong | rf/rfic | Korea Advanced Institute of Science and Technology | 2 | 0 | 完整 |
| Haixin Song | pll/rf/rfic | Tsinghua University | 2 | 0 | 完整 |
| Hanxue Wang | analog/pll | Xidian University | 2 | 0 | 完整 |
| Haosheng Zhang | pll/rf/rfic | Tokyo Institute of Technology | 2 | 0 | 完整 |
| Hayoung Kim | digital/eda | University of California, San Diego | 2 | 2 | 完整 |
| Hehe Gong | device | Xidian University | 2 | 21 | 完整 |
| Hideyuki Nosaka | rf/rfic | Tokyo Institute of Technology | 2 | 7 | 完整 |
| Hieu Minh Pham | power | Korea Advanced Institute of Science and Technology | 2 | 1 | 完整 |
| Horacio Londoño-Ramírez | analog | imec | 2 | 1 | 完整 |
| Hyunsu Park | rf/rfic/serdes | Korea University | 2 | 19 | 完整 |
| Ilja Ocket | analog/rf/rfic | imec | 2 | 6 | 完整 |
| Jae-Woo Park | rf/rfic | Samsung Electronics | 2 | 4 | 完整 |
| Ji-Hwan Kim | analog/rf/rfic | Korea Advanced Institute of Science and Technology | 2 | 0 | 完整 |
| Jiahong Zhu | rf/rfic | University of Electronic Science and Technology of China | 2 | 0 | 完整 |
| Jiaming Chu | rfic/trx | Tsinghua University | 2 | 1 | 完整 |
| Jianfeng Zhu | rf/rfic | Massachusetts Institute of Technology | 2 | 13 | 完整 |

合计净增 **86 篇**（唯一 DOI 86，逐人合计亦 86，批内无合著重复）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.5 秒。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。请求账目：计划 36 槽位（18 人 × 2），共发出 36 次请求，36 次 200、0 次 429；其中 33 个槽位返回满页 1000 条，其余为 Elnaz Ansari 机构补召回 43 条、Horacio Londoño-Ramírez 机构补召回 7 条、Ilja Ocket 机构补召回 16 条。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第五十九圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第五十九圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI；ESSERC 归 ESSCIRC；IEEE Transactions on Computational Social Systems 不归 TCSI；BioCAS 会议不归 TBioCAS 期刊）。另按既往口径人工剔除 container 实为其他会议/期刊/书章却被关键词误归的条目（见下）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk 等非研究条目（本批非研究剔除 1 篇）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 86 篇构成：Guoqi Li 11 篇——DATE 2022 署名 Tsinghua University、合著 Ling Liang/Lei Deng/Yuan Xie 图内簇；其余 10 篇（TII 2、IEEE Sensors Journal 1、TCSI 4、TGRS 1、TITS 2）署名 Institute of Automation, Chinese Academy of Sciences，ORCID 与图内 TCAD 2022 一致，系同一人转至中科院自动化所后的脉冲神经网络/智能系统工作。Hayoung Kim 2 篇——CICC 2022、VLSI 2026，均署名 Samsung Electronics、合著 Sanghoon Baek 簇，与图内 PROBE2.0 署名一致。Hehe Gong 21 篇——EDL 7、IEDM 5、TED 4、TPEL 4、JEDS 1，署名 Nanjing University（Jiandong Ye/Rong Zhang 簇）、Virginia Tech 与 University of Hong Kong（Yuhao Zhang 簇），ORCID 多数与图内 TED 2022 一致，方向均为 Ga2O3/GaN 功率器件。Hideyuki Nosaka 7 篇——JSSC 2021 两篇（Il-Min Yi/Naoki Miura 簇）、MWTL 2021 两篇与 ISSCC 2024、IEEE Sensors Journal 2026 均署名 NTT、合著 Hiroshi Hamada/Naoki Miura 簇，IMS 2024 一篇署名 Ritsumeikan University（姓名区分度高、DDS/DAC 方向与 NTT 期高速 ADC 工作衔接，Crossref 无 ORCID 可核）。Hieu Minh Pham 1 篇——VLSI 2026 署名 University of California, San Diego、合著 Hanh-Phuc Le 图内簇（Crossref 作者名为 Hieu Pham，入 CSV 用 canonical 名）。Horacio Londoño-Ramírez 1 篇——SSCL 2026 署名 EPFL、ORCID 与图内 JSSC 2022 一致。Hyunsu Park 19 篇——JSSC 6、TCAS-II 6、TCAS-I 4、ISSCC 2、ISCAS 1 等，署名 Korea University 与 SK hynix、合著 Jincheol Sim/Yoonjae Choi/Jonghyuck Choi/Chulwoo Kim 图内簇。Ilja Ocket 6 篇——A-SSCC 2021、IEEE Sensors Journal 2、TMTT 2、MWTL 2023，ORCID 一致、合著 Bart Nauwelaers/Siddhartha Sinha 簇。Jae-Woo Park 4 篇——A-SSCC 2022、JSSC 2024、ISSCC 2025、JSSC 2026，均署名 Samsung Electronics、合著 Kyoung-Jun Roh/Myoungbo Kwak 簇（Crossref 作者名为 Jaewoo Park，入 CSV 用 canonical 名）。Jiaming Chu 1 篇——MWTL 2021 合著 Wenhua Chen/Zhenghe Feng 图内簇。Jianfeng Zhu 13 篇——TAP 10、TMTT 2、TVT 1，署名 South China University of Technology、合著 Yang Yang/Shaowei Liao/Quan Xue 簇，与图内 University of Technology Sydney 两篇同簇（Yang Yang 为共同合著者）。
- 同名/存疑剔除 12 篇：Hayoung Kim 名下 2 篇（TITS 2021 车道检测、ORCID 与图内不一致；EDL 2023 署名 Hanbat National University 电荷陷阱存储器）；Hyunsu Park 名下 1 篇（IEDM 2024 署名 Axoft 脑电极介电材料，与其 Korea University/SK hynix 高速接口簇无交集）；Jae-Woo Park 名下 2 篇（IEDM 2023/2024 Samsung 铁电 VNAND 栅叠层，器件方向与合著圈与其电路簇无交集、同名存疑）；Jiaming Chu 名下 2 篇（IEEE Sensors Journal 2022 人体活动识别与 TCSI 2026 署名 Beijing University of Posts and Telecommunications 文生图安全，合著 Lei Jin 簇与其 Tsinghua 数字预失真簇无交集）；Jianfeng Zhu 名下 5 篇（TVT 3 篇与 TCOM 2025 署名 Beijing University of Posts and Telecommunications 低轨卫星网络、ORCID 不一致；TPDS 2025 署名 Tsinghua University 近存计算）。venue 误归剔除 15 篇：Guoqi Li 名下 2 篇（ICIEA 会议误归 TIE）；Hehe Gong 名下 6 篇（Nature Nanotechnology 期刊误归 TNANO、APEC 会议 4 篇与 IPEC 会议 1 篇误归 TPEL）；Hideyuki Nosaka 名下 1 篇（ISAP 会议误归 TAP）；Hyunsu Park 名下 1 篇（SNPD 会议误归 TSE，亦为同名）；Jiahong Zhu 名下 2 篇（VTC 会议与 Springer 书章误归 TVT，亦为同名）；Jianfeng Zhu 名下 3 篇（ISAP 会议 2 篇与 USNC-URSI 会议 1 篇误归 TAP）。非研究剔除 1 篇：Ilja Ocket 名下 IEEE Sensors Journal 2025 人机协作安全系统综述（标题明示 A Review）。年份存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–59 各批次）+ `data/graph.json` papers：DOI 集合 8,462、归一标题 8,480（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 143 篇（Elnaz Ansari 1、Guoqi Li 14、Gwanghyeon Jeong 2、Haixin Song 1、Hanxue Wang 2、Haosheng Zhang 2、Hayoung Kim 5、Hehe Gong 29、Hideyuki Nosaka 10、Hieu Minh Pham 2、Horacio Londoño-Ramírez 3、Hyunsu Park 23、Ilja Ocket 9、Jae-Woo Park 7、Ji-Hwan Kim 1、Jiahong Zhu 4、Jiaming Chu 5、Jianfeng Zhu 23），其中已有重复 29 篇、同名/存疑剔除 12 篇、venue 误归剔除 15 篇、非研究剔除 1 篇、年份存疑剔除 0 篇，净增 86 篇。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按当前基线确定性复算续排，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：JSSC 10、TAP 10、EDL 7、TCAS-II 6、IEDM 5、IEEE Sensors Journal 4、ISSCC 4、MWTL 4、TCAS-I 4、TCSI 4、TED 4、TMTT 4、TPEL 4、A-SSCC 2、TII 2、TITS 2、VLSI 2、CICC 1、DATE 1、IMS 1、ISCAS 1、JEDS 1、SSCL 1、TGRS 1、TVT 1。
- 年份：2021 16、2022 21、2023 10、2024 16、2025 10、2026 13。
- topic：analog/mixed-signal 27、transceiver/RF 14、wireline/optical 13、digital/EDA 8、device 7、sensor/reference 6、power 5、ADC/DAC 4、PLL 1、VCO/oscillator 1。

## 复核与漏检披露

- **请求账目**：36 槽位共发出 36 次请求，36 次 200、0 次 429，18 位全部完整抓取。
- 逐 DOI 复核：本批未做抽样复核；86 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠。
- 主查询精确匹配末位位置：Elnaz Ansari 442、Guoqi Li 1000、Gwanghyeon Jeong 17、Haixin Song 834、Hanxue Wang 952、Haosheng Zhang 992、Hayoung Kim 999、Hehe Gong 659、Hideyuki Nosaka 967、Hieu Minh Pham 999、Horacio Londoño-Ramírez 79、Hyunsu Park 624、Ilja Ocket 946、Jae-Woo Park 908、Ji-Hwan Kim 540、Jiahong Zhu 991、Jiaming Chu 814、Jianfeng Zhu 1000。Guoqi Li 1000、Jianfeng Zhu 1000、Hayoung Kim 999、Hieu Minh Pham 999 末位顶近 1000，截断风险最高，其净增为下限口径。图内论文未被 venue 候选召回者：Guoqi Li 的 TCAD 2022 一篇（另一篇在候选中）、Hayoung Kim 的 TCAD 2021、Hieu Minh Pham 的 CICC 2022、Jae-Woo Park 的 JSSC 2022 一篇（另一篇在候选中）、Ji-Hwan Kim 的 ISSCC 2021（其候选仅 TIE 2022 一篇重复，净增 0 为召回受限口径）；Haixin Song 的 A-SSCC 2019 在 2021–2026 窗口外。其余已抓者图内论文均在候选中出现。
- 净增 0 的 7 位（Elnaz Ansari、Gwanghyeon Jeong、Haixin Song、Hanxue Wang、Haosheng Zhang、Ji-Hwan Kim、Jiahong Zhu）均为 venue 候选全部重复或 venue 误归剔除（Ji-Hwan Kim 为召回受限），不代表无论文。
