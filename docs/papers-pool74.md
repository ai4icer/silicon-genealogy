# 芯谱论文覆盖第七十四圈（18 位完整，净增 62；Heiner Bauer 补查仍 500）

日期：2027-01-02。本批产出 `papers_pool74.csv`（净增 62 篇）与本文件，未改 graph/site/主表，未 build、未 commit/push，未碰并行批次文件。原始 Crossref 响应与脚本存私有工作目录（不进公开仓）。本圈按第七十三圈「余量供下圈」队列在当前基线复算续排取满 18 位，18 位全部完整，本圈无 429。另在 18 位之外优先补查 Heiner Bauer 机构限定一槽，第三次返回 HTTP 500，无净增，不计入 18 位完整数口径。

## 选人（余量队列在当前基线复算）

基线 `data/graph.json`（学者 24,954、论文 9,261，HEAD 2fe499d Expand70）。第七十三圈余量队列在当前基线按同排序（last_year、paper_count、姓名升序）复算，18 位均为 2 篇/2023、有简介、领域标签非空，姓名未出现在既往 pool 已选表：Jack Kee Yong、Jae-Young Ko、Jake Whinnery、James A. Greer、Jaro De Roose、Jaykant Timbadiya、Jia Xing Sun、Jiangbo Wei、Jiangmin Gu、Jiangwei Zhang、Jianming Tong、Jiaqi Yu、Jim Bartels、Jim Zhou、Jin-Xu Xu、Jingcun Liu、John G. Hayes、Jonathan E. Proesel。队列中 Jeongkwang Lee 与本批先选的 Jae-Young Ko 共享图内两篇（ISSCC 2022、VLSI 2023），按同簇规则跳过并记 deferred；Jiahui Yuan、Jiajie Tang 已在往圈选过、跳过不重选。机构锚（仅作消歧/补召回用，不宣称为其现职）由图内合著簇/署名推定：Jack Kee Yong→Universiti Malaya（经 Harikrishnan Ramiah 簇，图内署名一致）、Jae-Young Ko→Samsung Electronics（图内署名一致）、Jake Whinnery→University of California, Berkeley（经 Vladimir Stojanovic 簇，图内署名一致）、James A. Greer→Massachusetts Institute of Technology（经 Tomás Palacios 簇，图内署名一致）、Jaro De Roose→KU Leuven（经 Marian Verhelst 簇，图内署名一致）、Jaykant Timbadiya→Intel（图内署名 Intel Labs 一致）、Jia Xing Sun→Tsinghua University（经 Wenhua Chen 簇推定有误，图内 TMTT 2023 实际署名 Beijing Institute of Technology）、Jiangbo Wei→Xidian University（经 Maliang Liu 簇，图内署名一致）、Jiangmin Gu→Zhejiang University（经 Xiaopeng Yu 簇推定有误，图内与本批论文实际署名 Xi'an Jiaotong-Liverpool University）、Jiangwei Zhang→Tsinghua University（经 Yu Wang/Fei Qiao 簇，图内署名一致）、Jianming Tong→Georgia Institute of Technology（经 Tushar Krishna 簇，图内署名一致）、Jiaqi Yu→Peking University（经 Weixin Gai 簇，图内署名一致）、Jim Bartels→Tokyo Institute of Technology（经 Hiroyuki Ito 簇，图内署名一致）、Jim Zhou→University of California, Los Angeles（经 Jason Cong 簇，图内署名一致）、Jin-Xu Xu→South China University of Technology（经 Xiu Yin Zhang 簇，图内与本批论文署名一致）、Jingcun Liu→Virginia Tech（经 Yuhao Zhang 簇，图内署名一致，本批 2026 年论文署名 Infineon Technologies）、John G. Hayes→Dartmouth College（经 Charles R. Sullivan 簇推定有误，图内论文实际署名 University College Cork）、Jonathan E. Proesel→IBM（图内署名 IBM T. J. Watson Research Center 一致）。下表「补前入图篇数」为当前 graph `paper_count`。

余量供下圈：按同排序（同簇去重规则对下批已选者重新执行）在 Jonathan E. Proesel 之后续排前列为 Jongbaeg Kim、Joon-Mo Yoo、Juehan Yang、Julien Bourgeois、Jun Huang、Junyao Wang、Junzhe Wang、Khaled Khalaf、Khuram Shehzad、Kodai Ueyoshi、Koen Goetschalckx、Kunmo Kim、Lara Novaresi、Li Chen、Linzhi Tao、Lu Wang、Luqiang Duan、Makoto Takamiya、Marcin Kacki、Marco Mattavelli、Marek S. Rylko 等（均为 2 篇/2023，当前基线复算；Marcin Kacki、Marek S. Rylko 与本圈 John G. Hayes 同篇两篇，下圈若选其同簇者须按规则跳过并记 deferred）；Martin Anderson、Mattias Palm 已在往圈选过、跳过不重选；本圈 deferred 的 Jeongkwang Lee 与第五十二至七十三圈 deferred 本圈未重新入队（按队列续排口径），仍待后续圈次处理；Heiner Bauer 机构限定已连续三轮 HTTP 500（第七十三圈两次、本圈一次），下圈可再优先补查一槽。

| 学者 | 主领域 | 机构锚（消歧锚） | 补前入图篇数 | 本批净增（合著重复计） | 抓取状态 |
|---|---|---|---:|---:|---|
| Jack Kee Yong | power | Universiti Malaya | 2 | 0 | 完整 |
| Jae-Young Ko | rf/rfic | Samsung Electronics | 2 | 0 | 完整 |
| Jake Whinnery | rf/rfic | University of California, Berkeley | 2 | 0 | 完整 |
| James A. Greer | device | Massachusetts Institute of Technology | 2 | 1 | 完整 |
| Jaro De Roose | digital | KU Leuven | 2 | 0 | 完整 |
| Jaykant Timbadiya | adc | Intel | 2 | 2 | 完整 |
| Jia Xing Sun | analog/rf/rfic | Tsinghua University | 2 | 1 | 完整 |
| Jiangbo Wei | adc | Xidian University | 2 | 0 | 完整 |
| Jiangmin Gu | pll/rf/rfic | Zhejiang University | 2 | 9 | 完整 |
| Jiangwei Zhang | adc/analog | Tsinghua University | 2 | 0 | 完整 |
| Jianming Tong | analog/digital/eda | Georgia Institute of Technology | 2 | 1 | 完整 |
| Jiaqi Yu | serdes | Peking University | 2 | 0 | 完整 |
| Jim Bartels | analog | Tokyo Institute of Technology | 2 | 1 | 完整 |
| Jim Zhou | digital/eda | University of California, Los Angeles | 2 | 0 | 完整 |
| Jin-Xu Xu | rf/rfic | South China University of Technology | 2 | 39 | 完整 |
| Jingcun Liu | device | Virginia Tech | 2 | 8 | 完整 |
| John G. Hayes | power | Dartmouth College | 2 | 0 | 完整 |
| Jonathan E. Proesel | adc/serdes | IBM | 2 | 0 | 完整 |

合计净增 **62 篇**（唯一 DOI 62，逐人合计亦 62，批内无合著重复）。18 位之外补查 Heiner Bauer 机构限定一槽 HTTP 500、净增 0，不计入上表。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，全部带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 ≥8.6 秒，与本轮 DOI 逐篇复核串行共用同一 Crossref 预算。每人主查询 `query.author=<全名>` + 机构限定补召回 `query.author=<全名>` 与 `query.affiliation=<机构锚>`（同上表），均 `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；Heiner Bauer 仅补机构限定一槽（`query.author=Heiner Bauer` + `query.affiliation=Technische Universitaet Dresden`）。请求账目：计划 37 槽位（18 位 ×2 + Heiner Bauer 补查 1），共发出 37 次请求，36 次 200、1 次 HTTP 500（Heiner Bauer 机构限定，连续第三次）、0 次 429；36 个成功槽位中 33 个返回满页 1000 条（Jaykant Timbadiya 主查询 97 条、机构限定 4 条、Jonathan E. Proesel 机构限定 81 条为全量）。未调用 OpenAlex/Semantic Scholar。
- venue 口径同第七十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序与第七十三圈一致。本批两处 venue 误归已人工剔除（见下）：Jiangbo Wei 的 ICCS（International Conference on Circuits and Systems）被脚本按「international conference on circuits and systems」误归 ISCAS，ICCS 非 ISCAS（International Symposium on Circuits and Systems），不入。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配（连字符名须两段齐全、首字母不算、中间名首字母与全名中间名互认），入 CSV 用图内 canonical 名；排除 editorial/guest editorial/short course/tutorial 课程条目/session overview 与 session details/correction/erratum/comment/survey/review/keynote 主题演讲/forum/lightning talk/live demonstration 等非研究条目。本批匹配规则已收紧第七十三圈披露的两处宽松口径（连字符名第二段单独命中、首字母命中均只记 near-miss 不入候选，见下）。
- 消歧逐篇核机构署名 + 合著圈 + Crossref 作者 ORCID。净增 62 篇构成：Jin-Xu Xu 39 篇——IMWS-AMP 8、TMTT 8、TCAS-II 7、TCAS-I 6、MWTL 2、EDL 2、JSSC 2、CICC/ISCAS/RFIC/TAP/TIE 各 1，2021–2026，署名 South China University of Technology（两篇署名 University of Macau/Pazhou Laboratory）、ORCID 0000-0003-3623-3837 与其图内两篇一致、合著 Hui-Yang Li/Xiu Yin Zhang 簇全程一致（TAP 2023 作者表记「Jin Xu Xu」、ORCID 一致，入 CSV 用 canonical 名）。Jiangmin Gu 9 篇——EDL 6、MWTL/JEDS/TED 各 1，署名 Xi'an Jiaotong-Liverpool University 全程一致、合著 Wen Liu/Ang Li 簇一致（MWTL 2022 与图内两篇同簇）。Jingcun Liu 8 篇——TPEL 6、EDL 1、TED 1，2021–2022，ORCID 0000-0002-6155-1450 与其图内两篇一致、合著 Ruizhe Zhang/Yuhao Zhang 簇全程一致。Jaykant Timbadiya 2 篇——JSSC 2021（作者表记 Jaykant B. Timbadiya，合著 Asma Beevi K. T./Stefano Pellerano 与图内 ADC 两篇同簇）、ISSCC 2025（署名 Intel Bangalore 一致）。James A. Greer 1 篇——EDL 2022，署名 MIT Microsystems Technology Laboratories、合著 Qingyun Xie/Mengyang Yuan/Tomas Palacios 簇与图内一致。Jia Xing Sun 1 篇——TCAS-II 2021，ORCID 0000-0002-4741-9939 与其图内 TMTT 2023 一致、合著 Feng Lin 一致。Jianming Tong 1 篇——DAC 2026，ORCID 0000-0001-8436-2946 与其图内 TVLSI 2023 一致、署名 Georgia Institute of Technology、合著 Tushar Krishna 一致。Jim Bartels 1 篇——ISCAS 2021，合著 Korkut Kaan Tokgoz/Hiroyuki Ito 簇与图内两篇一致。
- 同名/存疑剔除 4 篇：Jae-Young Ko 1 篇（VLSI 2021 DC-DC 变换器，署名 KAIST、合著 Gyu-Hyeong Cho 簇，与图内 Samsung 两篇合著圈无交集且无 ORCID，存疑剔除，不排除为同一人早年论文）；Jiangwei Zhang 1 篇（TAES 2021 多 UAV 编队重构，无署名/ORCID，合著圈与图内 Tsinghua 本人无交集）；Jiaqi Yu 2 篇（TPEL 2025、TIE 2026 并网逆变器，署名 Changsha University、ORCID 0000-0001-6266-4089，合著圈与图内 Peking University 本人无交集）。venue 误归剔除 2 篇（Jiangbo Wei 的 ICCS 2022、ICCS 2025，见上；2022 篇署名 Xidian University 本人无疑、2025 篇署名 Xi'an Microelectronics Technology Institute 亦存疑，venue 不入故一并剔除）。非研究剔除 4 篇（Jim Bartels 的 ISCAS 2025 Live Demonstration、Jingcun Liu 的 TPEL 2023 Review 与 TPEL 2026 两篇 Future Prospects/Perspectives 展望条目，后两篇 ORCID 与本人一致但为展望综述、不作研究论文入图）。年份存疑剔除 0 篇。near-miss（姓名不精确、未入候选）15 篇逐项记录：Jae-Young Ko 名下「Young-Chai Ko」3 篇（TAES 2021、TVT 2021、TVT 2022）与「Young-Jo Ko」2 篇（TVT 2025、TVT 2026），连字符名两段不齐；Jia Xing Sun 名下「Jia Sun」2 篇（IEEE Sensors Journal 2022、TITS 2023，Southeast University 视觉导航）；Jianming Tong 名下「J. Tong」1 篇（IMS 2023，署名 Georgia Institute of Technology、合著 Mukherjee/Rahman/Krishna 与图内本人同簇，疑为本人但首字母不算、按口径不入）；Jin-Xu Xu 名下「Jin Xu」3 篇（TITS 2022、TCSI 2025、TCSI 2026）；John G. Hayes 名下「John P. Hayes」4 篇（ISCAS 2022、DATE 2023、ISCAS 2025、TCAS-I 2025，University of Michigan，中间名首字母不符）。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–73 各批次）+ `data/graph.json` papers：DOI 集合 9,209、归一标题 9,268（去 ISSCC session 编号前缀）；18 位 venue 候选逐人合计 109 篇，其中已有重复 37 篇、同名/存疑剔除 4 篇、venue 误归剔除 2 篇、非研究剔除 4 篇、净增逐人合计 62 篇（唯一 DOI 62）。写盘后复查：与既有 DOI 重叠 0、批次内 DOI 无重复。本批有并行批次在跑，查重基线为分析时点快照，合并入主表前须对届时全部 `data/papers*.csv` 复查重。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订，合并时可人工校订。
- 未用 Magpie：选人按续排名单在当前基线确定性复算，事实逐篇核 Crossref 原始响应，模型线索不作证据，故本批无模型调用。

## 分布

- venue：EDL 10、IMWS-AMP 8、TMTT 8、TCAS-II 7、TCAS-I 6、TPEL 6、JSSC 3、MWTL 3、ISCAS 2、TED 2、CICC 1、DAC 1、ISSCC 1、JEDS 1、RFIC 1、TAP 1、TIE 1。
- 年份：2021 9、2022 18、2023 5、2024 10、2025 8、2026 12。
- topic：transceiver/RF 41、device 9、power 6、digital/EDA 3、sensor/reference 1、VCO/oscillator 1、analog/mixed-signal 1。

## 复核与漏检披露

- **请求账目**：37 槽位共发出 37 次请求，36 次 200、1 次 HTTP 500、0 次 429。18 位完整；18 位之外的 Heiner Bauer 机构限定补查第三次 HTTP 500（第七十三圈两次、本圈一次），其主查询第七十三圈已完整但无精确匹配，机构限定仍未完，如实披露，下圈可再优先补查其机构限定一槽。
- 逐 DOI 复核：本批未做抽样复核；62 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。作者名按 Crossref 原样录入（目标作者用图内 canonical 名）；标题中的 HTML 上下标标签已剥离、实体已反转义、多余空白已折叠，合并时可人工校订。
- 主查询精确匹配末位位置：Jack Kee Yong 99、Jae-Young Ko 471、Jake Whinnery 3、James A. Greer 28、Jaro De Roose 3、Jaykant Timbadiya 88、Jia Xing Sun 842、Jiangbo Wei 977、Jiangmin Gu 419、Jiangwei Zhang 997、Jianming Tong 602、Jiaqi Yu 593、Jim Bartels 579、Jim Zhou 0、Jin-Xu Xu 995、Jingcun Liu 135、John G. Hayes 815、Jonathan E. Proesel 1。Jiangwei Zhang 997、Jin-Xu Xu 995、Jiangbo Wei 977 接近满页上限，截断风险最高，其净增为下限口径。图内论文召回：Jia Xing Sun 的图内 TMTT 2022、Jiaqi Yu 的图内 ISSCC 2022 未在 venue 候选中出现，其余 16 位窗口内图内论文均出现，主查询召回不完备，净增为下限口径。
- 净增 0 的完整 10 位（Jack Kee Yong、Jae-Young Ko、Jake Whinnery、Jaro De Roose、Jiangbo Wei、Jiangwei Zhang、Jiaqi Yu、Jim Zhou、John G. Hayes、Jonathan E. Proesel）候选 2–5 篇全重复或同名/存疑/venue 误归剔除，不代表无论文，见方法节。
