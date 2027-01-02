# h-index Expand64（2027-01-02）

基线 HEAD `521c28c`（Expand63 已并入）。口径沿用 `docs/hindex-expand63.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand63 并入后 persons 23,576、图内已有 `h_index` 3,106 人；按同一排除口径复算未尝试且无 h 池 2,791 人（有 score 57 人、score 空 2,734 人；历批留空已尝试名 17,566 个）。Expand63 论文入图新增有分学者，故有 score 池未如 Expand63 预估只剩 3 人，本轮候选 110 人 = 有 score 57 人（按 `weighted.score` 降序、同分姓名升序，最高 Chien-Te Tu 29.9、战力第 1,182 名）+ score 空 53 人（图内无论文的师承端点，按论文数降序、同数姓名升序，多为 EPFL 谱系端点，锚点为导师/学生关系与 bio 学位信息）。本批后余池 2,681 人（有 score 0 人、score 空 2,681 人）；下一轮候选将全部来自 score 空层。
- 数据质量提示（本子任务未改图，仅记录）：#30 图内名「Yuan-Chun Luc」疑为 Yuan-Chun Luo 拼写误（锚点作原文作者为 Georgia Tech 的 Yuan-Chun Luo，与 #12 同人，alphaXiv h=19），修正拼写后可与 #12 合并填充；#44 Jian Ren 图内 bio（师从 Changhuei Yang、Caltech 2013 PhD）与相控阵锚点作方向不一致，疑同名合并节点。

## 结果总览

- 候选 110 人全部主检索完成（四子批检索按人归属合计 224 次，其中子批 D 含 8 次合并 OR 查询各覆盖 2 人，实际调用 216 次；`browser.open` 打开核对 24 次；汇总复查检索 8 次），限流未检索 0 人，全程未遇 429。
- **最终填上 8 人，留空 102 人，填充率 8/110=7.3%**（上轮 10/110=9.1%）。汇总复查 8 人全部再现原值、无剔除（#72/#78 引用数快照略有差异，h 一致）。
- 基线 graph persons 23,576，图内已有 `h_index` 3,106 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand64.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 451/1000（45.1%）；本批无 Top1000 候选（最高战力第 1,182 名），并入后仍 451/1000，Top1000 增量 0，距 80% 判据还差 349 人。
- 来源分布（8 条）：exaly 5、alphaXiv 3。
- 输出 `data/hindex_expand64.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，8 行）。

## 填上 8 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 12 | Yuan-Chun Luo | 19 | alphaXiv | caution: alphaXiv author profile (Scholar-derived metrics), 48 papers/1,374 citations/i10=29, Georgia Institute of Technology, ferroelectric/FeRAM compute-in-memory; corroborating searches list anchor works 'Endurance-Aware Compiler for 3-D Stackable FeRAM' and '3-D Heterogeneous Integration of RRAM-Based Compute-In-Memory' for the same Georgia Tech author; alphaXiv page itself highlights NeuroSim V1.5 rather than the anchor titles.；汇总复查再现h=19 |
| 13 | Sharadindu Gopal Kirtania | 14 | exaly | caution: Exaly author publication list, version 2027-01-01, database snapshot 2026-12-18, 34 articles/884 citations; list includes both anchor works 'BEOL-Compatible Superlattice FEFET Analog Synapse' (72 citations) and 'BEOL Compatible Superlattice FerroFET-Based High Precision Analog Weight Cell' (44 citations); Notre Dame/Georgia Tech ferroelectric FeFET context matches; older 2025-02 Exaly snapshot superseded by this version.；汇总复查再现h=14（2027-01-01版34篇/884引） |
| 42 | Ching-Wang Yao | 3 | exaly | caution: exaly作者出版清单PDF，9 articles/24 citations/h-index 3；清单第6项即锚点作Multi-Level GAA FeFET by Multi-Ferroelectric/Dielectric Gate Stacks（EDL 2026），另含RF Performance Benchmark of Nanosheets等NTU C.W.Liu组同组作品，机构方向一致；复核检索再现9篇/24引用；汇总复查再现h=3 |
| 47 | Sou-Chi Chang | 15 | exaly | caution: exaly作者页，35 publications/986 citations/h-index 15；清单第27项即锚点作Endurance-Aware Compiler for 3-D Stackable FeRAM as Global Buffer in TPU-Like Architecture（TVLSI 2024），其余均为铁电/FeRAM/自旋逻辑，与Intel Component Research身份一致；复核检索再现35篇/986引用/h=15；汇总复查再现h=15 |
| 56 | Yushu Zhang | 58 | exaly | caution: exaly作者页，364 publications/11375 citations/h-index 58；清单第95项即锚点作An Active Authorization Control Method for Deep Reinforcement Learning Model Based on GANs and Adaptive Trigger（TIFS 2025），其余作品集中于信息安全/隐私保护/深度学习模型保护，方向连贯未见跨领域合并迹象；复核检索再现364篇/11375引用/h=58；汇总复查再现h=58 |
| 72 | Alexei Pozdnoukhov | 32 | alphaXiv | caution: alphaXiv 学者档案（非 Google Scholar 本人主页），打开页显示 Papers 165、引用 8,111、i10=65、h=32；锚点：页面写明 EPFL 计算机科学博士、机器学习/城市建模方向，与图内导师 Hervé Bourlard、EPFL 2006 博士及 Berkeley 官方页一致；两次独立检索均再现 h=32，无冲突数值。；汇总复查再现h=32（引用数快照8035 vs子批8111，h一致） |
| 78 | Ali Salehi | 15 | alphaXiv | caution: alphaXiv 学者档案（@ali-salehi-3，与同名眼科 AI 研究者明确区分），打开页显示 30 篇、引用 1,672、i10=16、h=15；锚点：页面含 2007 传感器网络论文与 2010 数据流处理博士论文，与图内导师 Karl Aberer、EPFL 2010 博士及 Global Sensor Networks 共著记录一致；两次独立检索均再现 h=15。；汇总复查再现h=15（引用数快照1663 vs子批1672，h一致） |
| 88 | Ana Akrap | 22 | exaly | caution: exaly 自动生成出版物清单（文档2026-12-30，快照2026-12-18），73篇/2740引用/h=22，打开页直接核对一致；锚点：导师 László Forró、EPFL 2008 博士、与 Forró 共著、凝聚态/量子材料光谱方向一致；汇总复查再现h=22 |

## 留空

以下 102 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。score 空者战力排名/score 记「—」。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Chien-Te Tu | 1182 | 29.9 | NTU Graduate Institute of Electronics Engineering、Chee Wee Liu 组 nanosheet/TreeFET/GeSi 锚点明确，但两次检索只见论文/专利及导师 Chee Wee Liu 的 h，未见本人 h-index 档案数值，无可锚定来源。 |
| 2 | Wan-Hsuan Hsieh | 1320 | 27.5 | NTU nanosheet/HZO 锚点明确；检索另见同名 NLP/MediaTek Research 作者及多个 ORCID，未见本人 h 数值，同名混杂且无本人 h 档案。 |
| 3 | Yi-Chun Liu | 1436 | 25.7 | 常见名；NTU GeSi nanosheet/TreeFET 锚点明确，但检索中 h 数值均为导师 Chee Wee Liu，未见本人 h，避免误填导师数值。 |
| 4 | Bo-Wei Huang | 1513 | 24.4 | NTU GeSn/nanosheet 锚点明确；检索出现的同校同名 ML 作者档案（invariant/multimodal learning, h=2）方向不符已排除，未见器件方向本人 h。 |
| 5 | Khandker Akif Aabrar | 2341 | 17.0 | Notre Dame/Georgia Tech、Suman Datta 组、FerroFET 锚点明确且姓名独特，但两次检索只见主页/CV/获奖/论文，未见 h 数值档案。 |
| 6 | Chun-Yi Cheng | 3641 | 10.8 | NTU nanosheet/CFET 锚点明确；未见本人 h，检索 h 多为导师或无关同名。 |
| 7 | Hung-Chun Chou | 4486 | 8.7 | NTU nanosheet strain/FeFET 锚点明确，有 ORCID 线索；未见本人 h 数值。 |
| 8 | Shee-Jier Chueh | 4504 | 8.7 | NTU nanosheet/TreeFET 锚点明确；未见本人 h 数值档案。 |
| 9 | Xiaochen Peng | 4687 | 8.2 | 数值冲突：alphaXiv 打开页（83 papers/6,005 citations/i10=53，TSMC，NeuroSim/CIM/RRAM 方向一致）h=33；AD Scientific Index 同人档案（Georgia Tech，NeuroSim 代表作）h=32、5,871 citations、i10=52；第二次换词检索两值同时再现，按严格口径留空。 |
| 10 | Jia-Yang Lee | 4884 | 7.8 | NTU HZO/ferroelectric/nanosheet FeFET 锚点明确；两次检索未见本人 h 数值。 |
| 11 | Jorge Gomez | 5167 | 7.1 | 常见名；锚点实为 Jorge Tomás Gómez Mir，Notre Dame/Pontificia Universidad Católica de Chile、memristor/FeFET、Suman Datta 组；未见可锚定本人 h 数值，检索 h 多为无关 Gomez。 |
| 14 | Yu-Tsung Liao | 5972 | 6.5 | NTU HZO/C-axis HZO 锚点明确；未见本人 h，检索 h 为导师 Chee Wee Liu。 |
| 15 | Madison Manley | 6458 | 5.6 | Georgia Tech ECE PhD candidate、3D heterogeneous integration/RRAM CIM 锚点明确；两次检索只见 Georgia Tech 新闻/论文，未见 h 数值档案。 |
| 16 | Dong Soo Woo | 6637 | 5.1 | 图内锚点为 NTU 组 nanosheet FeFET/CFET（IEDM/VLSI 2023）；检索另见 Samsung DRAM 及 Seoul National University 早期 MOSFET 同名作者，身份/机构关系无法确认同一人，且未见可锚定 h 数值。 |
| 17 | Hao-Yi Lu | 6671 | 5.1 | NTU/Chee Wee Liu 组 heterogeneous nanosheet CFET 与 C-axis HZO 锚点明确；两次检索只见论文及导师 h，未见本人 h 数值。 |
| 18 | Huacheng Ye | 6685 | 5.1 | Notre Dame、Suman Datta 组 FerroFET/FEFET 与 IWO/monolithic 3D 锚点明确（主页与 ORCID 核对一致）；两次检索未见本人 h 数值档案。 |
| 19 | Matthew San Jose | 6777 | 5.1 | Notre Dame、Suman Datta 组 Negative Capacitance FET/FerroFET 锚点明确；两次检索未见本人 h 数值（检索 h=82 为导师 Suman Datta）。 |
| 20 | Prasanna Venkatesan Ravindran | 6827 | 5.1 | 数值冲突：Exaly 打开页（2027-01-02 版，46 articles/575 citations，清单含两篇锚点作）h=13；AD Scientific Index 同人档案（代表作含两篇锚点作）h=12、442 citations、i10=14，且机构栏显示 NASA Johnson Space Center 与 Georgia Tech 背景不完全一致；第二次换词检索冲突仍在，按严格口径留空。 |
| 21 | Priyankka G. Ravikumar | 6828 | 5.1 | Georgia Tech、Asif Khan 组 ferroelectric NAND/FerroFET 锚点明确；两次检索只见论文/arXiv 记录，未见本人 h 数值档案。 |
| 22 | Hsin-Cheng Lin | 7815 | 4.2 | 常见名；NTU Graduate Institute of Electronics Engineering、GeSi nanosheet/RF benchmark 锚点明确（ORCID 线索一致）；两次检索 h 均为导师 Chee Wee Liu，未见本人 h 数值。 |
| 23 | Yu-An Chen | 7996 | 4.2 | 常见名；NTU HZO 锚点（C-axis Oriented HZO）明确，但检索 h 档案均为同名异人（Peking University graphene/WSe2 h=27、NTU 理论物理/ML h=1、robot navigation h=6），已排除，未见本人 h。 |
| 24 | Chung-En Tsai | 8146 | 3.6 | NTU GeSn nanosheet/TreeFET 锚点明确（IEDM 2021 Haken 奖）；检索另见同校同名 CS/ML 作者档案方向不符已排除，未见器件方向本人 h 数值。 |
| 25 | Cheng-Hsien Hsin | 9131 | 3.0 | 仅 IEDM 2023 heterogeneous nanosheet CFET 一篇锚点；两次检索未见可锚定本人记录或 h 数值，结果多为无关同名/泛 nanosheet 文献。 |
| 26 | Geng-Min He | 9317 | 3.0 | 仅 IEDM 2023 heterogeneous nanosheet CFET 一篇锚点；两次检索未见可锚定本人记录或 h 数值，结果多为无关文献。 |
| 27 | Kai Men | 9636 | 3.0 | 短名/常见；60 GHz SiGe BiCMOS power amplifier 锚点论文可确认，但两次检索未见本人 h 数值档案，第二检索结果多为无关同名。 |
| 28 | Sanjukta Banerjee | 10062 | 3.0 | Notre Dame、Suman Datta 组 Ferroelectric Super-lattices/FerroFET 锚点明确；检索 h 多为导师 Suman Datta 或同名生物技术作者（IIT Kharagpur/Parul University），未见本人 h 数值。 |
| 29 | Tao Chou | 10809 | 2.5 | 2次检索无本人h数值；结果多为自旋电子学方向的Chung-Tao Chou（不同人），无可锚定h来源 |
| 30 | Yuan-Chun Luc | 10862 | 2.5 | 图内姓名拼写疑误：锚点作原文作者为Yuan-Chun Luo（Georgia Tech，Shimeng Yu组），alphaXiv其h=19（48篇/1374引用）方向机构共作者全对，但拼写与图内Luc不一致，严格口径留空；建议修正图内姓名后再填 |
| 31 | Akshay Sridharan | 10985 | 2.1 | 2次检索只有NVIDIA作者页与锚点作本身，无h数值来源 |
| 32 | Dai-Ying Lee | 11287 | 2.1 | 2次检索无h数值，结果多为专利与会议目录 |
| 33 | Fu-Xiang Liang | 11450 | 2.1 | 2次检索确认Notre Dame Niemier组博士生身份与代表作，但无h数值来源 |
| 34 | James Read | 11699 | 2.1 | 常见名，2次检索无可锚定到Georgia Tech锚点作作者的h数值 |
| 35 | M. H. Lee | 12065 | 2.1 | 仅缩写名，无法与Ming-Hsiu Lee等区分确认同一人，不得擅自合并，缩写无法锚定h来源 |
| 36 | Ming-Hsiu Lee | 12190 | 2.1 | exaly作者页h=13（55篇/649引用）已打开核对，方向为Macronix存储器，但清单不含锚点作C-Axis Oriented HZO on Flat Amorphous TiN（TED 2025），疑碎片/不完整档案，严格口径留空 |
| 37 | Wang Ji | 12837 | 2.1 | 姓名常见且可能名姓倒置，2次检索未锚定到锚点作作者档案，无h数值 |
| 38 | Wei-Teng Hsu | 12853 | 2.1 | 2次检索确认NTU C.W.Liu组身份与同组作品，但无h数值来源 |
| 39 | Yan-Jyun Chen | 13007 | 2.1 | 2次检索结果多为同名医学/环境方向作者，无可锚定h数值 |
| 40 | Dong-Hee Yoon | 13321 | 2.0 | ResearchGate档案已打开核对（Kyungil University教授，26篇/约360引用，清单含锚点作且共作者全对），但页面不显示h-index；二次检索亦无h数值 |
| 41 | Chen-Chia Chang | 13530 | 1.5 | 2次检索确认Duke PhD/NVIDIA身份，alphaXiv 30篇但无h指标，无可填数值 |
| 43 | Han-Qing Ma | 13726 | 1.5 | 2次检索无本人h数值；检索中Scopus h=6为武汉机构他人，不可用 |
| 44 | Jian Ren | 13842 | 1.5 | 常见名且疑图内同名合并：图内bio称师从Changhuei Yang（Caltech 2013 PhD），与相控阵锚点作方向不一致；锚点作者应为西电副教授Jian Ren，其官方主页称h=13（30篇/400引用）已打开核对，但页面无日期、无出版清单、篇数明显过时，严格口径留空 |
| 45 | Nathaniel Pinckney | 14122 | 1.5 | 仅找到exaly 2025-02-01旧快照碎片档案（2篇/73引用/h=2，另一口径6 documents/h=2），远少于其NVIDIA实际作品且过时；二次检索无新版档案 |
| 46 | Ruohan Li | 14241 | 1.5 | ORCID仅2部作品（西电GaN SBD，含锚点作）无h数值；alphaXiv同名档案为交通方向他人 |
| 48 | Uygar Avci | 14418 | 1.5 | Bohrium档案h=32（253篇含专利/4961引用，Intel Components Research）已打开核对，但可见清单不含锚点作且混入大量专利；复核检索exaly仅碎片档案h=2/3（5篇，含锚点作），数值冲突且h=32未再现，严格口径留空 |
| 49 | Walker Turner | 14428 | 1.5 | 2次检索只有NVIDIA出版清单，无h数值来源 |
| 50 | Wenfei Zhou | 14450 | 1.5 | alphaXiv 16篇（含ChipVQA/CraftRTL等NVIDIA作品）但无h指标，2次检索无可填数值 |
| 51 | Yu-Xiang Sun | 14588 | 1.5 | 2次检索确认深圳大学天线方向身份，但无本人h数值；检索中h=38/34为CityU机器人方向同名Yuxiang Sun，不可用 |
| 52 | Yuefeng Hou | 14597 | 1.5 | 2次检索确认天线方向作品（清华/天津大学），但无本人h数值；检索中Scopus h=6为他人，不可用 |
| 53 | Hyoju Seo | 14692 | 1.0 | 2次检索仅见Yongtae Kim组会议论文等，无h数值来源 |
| 54 | Jungwon Lee | 15359 | 0.6 | Research.com档案已打开核对，共作者Hyoju Seo/Yongtae Kim对得上，但档案混入Samsung、计算机视觉、医学影像等无关主题疑合并同名，且页面不显示h数值；二次检索亦无数值 |
| 55 | Lihua Pang | 15368 | 0.6 | 常见名，2次检索确认西安科技大学/西电无线方向身份，但无h数值来源 |
| 57 | Zhiyuan Zhang | 15439 | 0.6 | 极常见名，2次检索（含锚点作方向词）结果均为无关同名者，无法锚定到TAP 2026锚点作作者档案，无h数值 |
| 58 | Adel Aziz | — | — | EPFL 2011 博士（导师 Patrick Thiran）身份可锚定，但两次检索仅见学位/论文记录，无可见 h-index 的本人档案。 |
| 59 | Ahmet Bekdemir | — | — | 与导师 Francesco Stellacci 共著纳米颗粒论文可锚定身份，但无可见 h-index 的本人档案。 |
| 60 | Alain Bill | — | — | 常见名，两次检索未锚定到 EPFL 1997（导师 Michael Graetzel）本人的 h-index 档案。 |
| 61 | Alain Bock | — | — | EPFL 2014 博士（导师 Denis Gillet）有学位/共著记录，但无可见 h-index 的本人档案。 |
| 62 | Albert Claude Jean-Pierre Daubry | — | — | EPFL 2022 博士（导师 Xile Hu）有共著记录，但无可见 h-index 的本人档案。 |
| 63 | Alberto Ciarrocchi | — | — | exaly 共著者表仅显示约 9 篇/2.4K 引用，h 数值未在摘要可见且未定位到本人档案页，按口径留空。 |
| 64 | Aleksi Antoine Bossart | — | — | 检索结果与 EPFL 2023（导师 Romain Fleury）本人无关，无 h-index 档案。 |
| 65 | Alena Karakulina | — | — | EPFL 2016（导师 Paul Dyson）方向可锚定，但无可见 h-index 的本人档案。 |
| 66 | Alessandro Senocrate | — | — | exaly 共著者表仅显示约 24 篇/2.1K 引用，h 数值未可见，未定位到本人档案页。 |
| 67 | Alevtina Dubovitskaya | — | — | EPFL 2018（导师 Karl Aberer）有 ORCID/论文记录，但无可见 h-index 的本人档案。 |
| 68 | Alexandra Bondarenko | — | — | EPFL 2015（导师 Hubert Girault）方向可锚定，但无可见 h-index 的本人档案。 |
| 69 | Alexandra Nagy | — | — | 同名干扰多，两次检索未找到与 EPFL 2020（导师 Vincenzo Savona）锚点一致且 h 可见的档案。 |
| 70 | Alexandra Olteanu | — | — | exaly 档案仅 4 篇/137 引用/h=4，明显漏掉早期论文，属碎片档案；第二次定向检索未再现完整档案，留空。 |
| 71 | Alexandra Ros | — | — | 身份锚点强（EPFL 2000 博士、导师 Hubert Girault、现 ASU 教授），但数值冲突：alphaXiv h=45（Papers 262，远高于其 CV/ResearchGate 篇数，疑含重复/合并计数）vs exaly 同行评审口径 h=38、2022 年 CV 记 Google Scholar h=38；按严格口径留空。 |
| 73 | Alexis Joseph Duret | — | — | EPFL 2005（导师 Michael Graetzel）无可见 h-index 的本人档案。 |
| 74 | Alexis Piron | — | — | EPFL 2001（导师 Hubert Girault）无可见 h-index 的本人档案。 |
| 75 | Alfio Tamburello-Luca | — | — | EPFL 1996（导师 Hubert Girault）几乎无公开痕迹，无 h-index 档案。 |
| 76 | Algirdas Ducinskas | — | — | EPFL 2022（导师 Michael Graetzel）钙钛矿方向可锚定，站点定向检索无结果，无 h-index 档案。 |
| 77 | Ali Momeni | — | — | Bohrium 档案 h=15（29 篇/809 引用，含与导师 Romain Fleury 共著的 Science 2023，身份干净），但 ResearchGate 同人 56 篇/1,237 引用，Bohrium 覆盖明显不全属碎片；alphaXiv 同名档案为合并档案不可用。按严格口径留空。 |
| 79 | Alice Cortinovis | — | — | alphaXiv 档案身份锚点吻合（EPFL 2022、导师 Daniel Kressner、数值线性代数，18 篇），但打开页未显示 h 数值，数值不可见，留空。 |
| 80 | Aliki Moysiadou | — | — | EPFL 2020（导师 Xile Hu），两次检索（含站点定向）无有效 h-index 档案。 |
| 81 | Alireza Karimi | — | — | research.com 档案身份吻合（EPFL 自动控制教授、共著者含其学生），但打开页未显示 h 数值；三次检索（含 ResearchGate 240 篇/约 7,044 引用）均无可见 h，留空。 |
| 82 | Alireza Mohammadshahi | — | — | EPFL 2023 NLP 方向可锚定，但无可见 h-index 的本人档案。 |
| 83 | Altug Bitlislioglu | — | — | exaly 显示同行评审 h=4/文档 h=5，但为 2025-02-01 旧快照且引用数两处不一致（69 vs 75），过时+冲突，留空。 |
| 84 | Amalie Dualeh | — | — | EPFL 2014（导师 Michael Graetzel）介观太阳能电池方向可锚定，但无可见 h-index 的本人档案。 |
| 85 | Amir Mohammadi | — | — | 常见名：EPFL/Idiap 本人（导师 Hervé Bourlard，EPFL 2020，人脸呈现攻击检测）身份可确认，但可见 exaly 为 2025-02 旧碎片，另有化工教授 Amir H. Mohammadi h=92、数学家 h=10 等同名档案，无当前可锚定本人 h |
| 86 | Amir Zamir | — | — | EPFL 计算机视觉助理教授身份确认（图内 6 名学生），但检索中 h=54/64 实为 Tobias Kippenberg 内容混入；alphaXiv 打开页确认 71 papers 与 Taskonomy/MultiMAE 身份却无 h/总引用指标，无可核对本人 h |
| 87 | Amita Ummadisingu | — | — | 身份明确（EPFL 2018，导师 Michael Graetzel，现 UCL），但数值冲突：AD Scientific Index 两次摘要 h=23/引用8398，Bohrium h=21/引用7260/29篇；且 AD 页打开后正文未显示指标，按严格口径留空 |
| 89 | Ana Susnjara | — | — | EPFL 本人（导师 Daniel Kressner，2018，数值线性代数）与检索到的 University of Split 的 Anna Susnjara（Scopus h=12；exaly 58篇/h=11，等离子体方向）疑似不同人/合并档案，无法锚定 |
| 90 | Ana Vidis | — | — | 确认与导师 Paul Dyson 共著（EPFL 2007），两次检索未找到本人 h 档案 |
| 91 | Anand Agarwalla | — | — | 确认 EPFL 钙钛矿太阳能电池博士（2021 提交，导师 Michael Graetzel），两次检索未找到本人 h；近名 Anand Aggarwal/Agarawala 均为他人 |
| 92 | Anastasiia Glushkova | — | — | 确认 EPFL 钙钛矿/X射线探测器论文及与导师 László Forró 共著（2020），两次检索未找到本人 h |
| 93 | Anastasiia Kucherenko | — | — | 确认 EPFL gossip protocols 博士（2024，导师 Rachid Guerraoui）及共著，两次检索未找到本人 h；同名 ORCID 为药物方向他人 |
| 94 | Andras Kis | — | — | 身份明确（EPFL 教授，2003 Forró 组博士，二维材料），但数值冲突：AD 两次摘要 h=84/引用96396，exaly 近期清单 h=81/166篇/引用81412；且 AD 页打开后正文未显示指标，按严格口径留空 |
| 95 | Andrea Alessandretti | — | — | 确认模型预测控制博士及与导师 Colin Jones 共著（EPFL 2016），两次检索未找到本人 h |
| 96 | Andrea Gasperini | — | — | 确认 EPFL 博士及与导师 Kevin Sivula 共著（2016）；检索中 h=75 为 Sivula 本人，非 Gasperini，未找到本人 h |
| 97 | Andrea Lionello | — | — | 确认微流控/蛋白吸附论文及与导师 Hubert Girault 共著（EPFL 2006），两次检索未找到本人 h |
| 98 | Andrea Pisoni | — | — | 确认 EPFL 复杂物质物理、钙钛矿/MoS2 论文及与导师 László Forró 共著（2016）；唯一 exaly 为 2025-02 旧快照（7篇/h=6）且 AD 档案混入自动机理论他人文章，碎片/过时留空 |
| 99 | Andrei Atanov | — | — | 确认 EPFL VILAB、与导师 Amir Zamir 共著 MultiMAE/VideoFlexTok，两次检索未找到本人 h |
| 100 | Andrii Vozniuk | — | — | 确认 EPFL REACT 技术增强学习及与导师 Denis Gillet 共著；exaly 档案为 2025-02 旧碎片（本人仅1篇/h=1，另有乌克兰医学同名者14篇），过时碎片留空 |
| 101 | Andrzej Nowak | — | — | 常见名：EPFL/CERN openlab 本人（导师 Willy Zwaenepoel，2017，硬件性能计数器）身份可确认，但 exaly 多个同名合并档案 h=32/31/33，无法锚定本人 h |
| 102 | Angelika Romanou | — | — | 确认 EPFL NLP/LSIR 及与导师 Karl Aberer 共著，alphaXiv 摘要 23 papers 但未显示 h，两次检索无可核对 h |
| 103 | Anh Vu Nguyen Ngoc | — | — | 确认 EPFL 2006 博士、远程实验/工程教育及与导师 Denis Gillet 共著；检索 h 值均为同名者（化学工程 Anh V. Nguyen h=79 等），无本人 h |
| 104 | Anindya Roy | — | — | 常见名：EPFL/Idiap 本人（导师 Hervé Bourlard，2011，说话人/语音识别）身份可确认，但同名者遍布统计/材料/生物技术，未找到可锚定本人 h |
| 105 | Anjali Bagunu Tarun | — | — | 确认 EPFL 脑功能网络/fMRI 及与导师 Dimitri Van De Ville 共著，两次检索未找到本人 h |
| 106 | Anna Ferretti | — | — | 常见名：EPFL 本人（导师 Carlotta Guiducci，2015，aptamer 生物传感器，后 AbbVie）身份可确认，未找到可锚定本人 h |
| 107 | Anna Katherine Renfrew | — | — | 确认钌芳烃抗癌化合物方向及与导师 Paul Dyson 多篇共著（EPFL 2010），两次检索未找到本人 h |
| 108 | Anna Murello | — | — | exaly 近期清单 h=4/4篇/159引用且打开核对、与导师 Francesco Stellacci 共著锚点吻合，但档案漏收其 2017 年 Trieste 纳米线论文（Nanotechnology），属碎片档案，且复核检索未再现 h，按严格口径留空 |
| 109 | Anne-Laure Gassner | — | — | 确认毛细管电泳/磁珠免疫分析及与导师 Hubert Girault 共著（EPFL 2011），两次检索未找到本人 h |
| 110 | Anthony Burke | — | — | 常见名：确认 2006 年与导师 Michael Graetzel 共著 squaraine 染料敏化太阳能电池论文；University of Évora 的 Anthony J. Burke 身份链不足以确认同一完整档案，未找到可锚定 h |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 8 + 留空 102 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand64.csv` 8 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand64.csv` 与 `docs/hindex-expand64.md` 两文件，未改既有文件，未 build/commit/push。
