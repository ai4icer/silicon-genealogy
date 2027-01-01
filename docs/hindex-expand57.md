# h-index Expand57（2027-01-02）

基线 HEAD `b2dc7f6`。口径全沿用 `docs/hindex-expand56.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批，共 201 次批次检索含填上者二次复核，汇总复查另 10 次检索），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 10 人，留空 100 人，限流未检索 0 人，填充率 10/110=9.1%**。汇总复查 10 人中 8 人再现原值（Ji Liu 15、Gabriel Synnaeve 40、H Ekin Sumbul 25、Hang Ren 6、Paul D. Hovland 18、Alfio Quarteroni 104、Benjamin Stamm 27、Djalel Eddine Meskaldji 22）；Alexandre Barachant、Bart Deplancke 两人汇总检索片段未浮现数值、锚点确认且无现行冲突值，批次两次独立检索均已复现原值，故保留，无剔除。
- 候选构成：67 人有 score（最高 Henry Park 25.0、战力第 1,437 名，无 Top1000 候选）+ 43 人 score 空（姓名序 Adamandia Kapopoulou → Douglas A. Kerns，多为 EPFL/Caltech/UC Berkeley 导师边端点，排名/score 记「—」）。注：基线 graph 新增论文作者入池（MediaTek PAM-4、NVIDIA 光互连、Meta Reality Labs、DAC LLM-EDA、QContext 等组），故有 score 候选较上轮增多。
- 未尝试且无 h 池 2,152 人（有 score 67 人、score 空 2,085 人）；本批后余 2,042 人。
- 基线 graph persons 22,243，图内已有 `h_index` 3,047 人；`data/hindex.csv` 主表 3,046 行（graph 比主表多 1 人，沿 Expand49–56 披露，原因未在本子任务追查）。本批并入后主表应为 3,046+10=3,056 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000，距 80% 判据还差 349 人。
- 来源分布（10 条）：exaly 3、AD Scientific Index 2、alphaXiv 2、PaperPulse 1、OpenAlex 衍生档案 1、米兰理工 MOX 官方页 1。
- 输出 `data/hindex_expand57.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，10 行）。
- 附带发现（供上游核对，未在本批改图）：候选#29 图内作 Dhinessh Hamachandran，ISSCC 2023 公开作者名单作 Dhinessh Ramachandran；候选#10 Daniel H Morris 与#16 Daniel H. Morris 疑为同一人（同为 Meta Reality Labs）；候选#12 Matheus T. Moreira 与#62 Matheus Trevisan Moreira 疑为同一人姓名变体。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 10 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 34 | Ji Liu | 15 | PaperPulse | Argonne National Laboratory量子编译、QContext（ISCAS 2023）作者一致，verified @anl.gov；批次两次+汇总复查均h15。 |
| 47 | Alexandre Barachant | 32 | AD Scientific Index | 独特名、BCI/Riemannian档案与Meta Reality Labs SRAM合著锚点一致；批次两次h32，汇总确认锚点无冲突值。 |
| 50 | Gabriel Synnaeve | 40 | OpenAlex衍生档案 | Code Llama/DETR等代表作与Meta合著圈、DAC LLM锚点一致，档案机构标签机器匹配不一致已注caution；三次均h40。 |
| 51 | H Ekin Sumbul | 25 | alphaXiv | Meta Reality Labs SRAM/AR SoC与CMU/Intel→Meta履历一致；三次均h25。 |
| 52 | Hang Ren | 6 | exaly | exaly清单含NAPA锚点论文与UC Berkeley量子方向；三次均h6。 |
| 65 | Paul D. Hovland | 18 | exaly | exaly清单含锚点论文QContext、Argonne身份一致；三次均h18。 |
| 71 | Alfio Quarteroni | 104 | 米兰理工MOX官方页 | 米兰理工MOX官方页报Google Scholar h104，与EPFL学生锚点一致，Scopus不同库已注caution；三次均h104。 |
| 79 | Bart Deplancke | 73 | AD Scientific Index | EPFL全职教授、系统生物学与遗传学实验室与图内学生一致，旧Crunchbase h27（>55篇）判过时；批次两次h73，汇总确认锚点。 |
| 80 | Benjamin Stamm | 27 | exaly | EPFL博士导师Quarteroni、Certified Reduced Basis Methods/Tinker-HP与Stuttgart数值数学档案一致；三次均h27。 |
| 92 | Djalel Eddine Meskaldji | 22 | alphaXiv | EPFL/日内瓦大学Child Lab、connectome工作、Thiran 2013博士一致；三次均h22（旧AD合作者片段h23已注caution）。 |

## 留空

以下 100 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Henry Park | 1437 | 25.0 | 锚点确认MediaTek PAM-4收发器作者身份，但两次检索均无原文可见的h数值，留空。 |
| 2 | Georgios Kalogerakis | 3157 | 12.1 | 锚点确认NVIDIA光接收机作者身份，但两次检索均无其本人h数值（仅见合作者档案），留空。 |
| 3 | E-Hung Chen | 3748 | 10.0 | 锚点确认MediaTek新竹212.5Gb/s PAM-4作者身份，但两次检索均无h数值，留空。 |
| 4 | Joonyeong Lee | 4259 | 9.0 | 锚点确认MediaTek PAM-4作者身份，唯一h命中为拼写不同的生物信号同名者已排除，无本人h数值，留空。 |
| 5 | Miguel Gandara | 4274 | 9.0 | 锚点确认MediaTek Irvine有线收发器作者身份，但检索无h数值且有无关同名者，留空。 |
| 6 | Mohammed Abdullatif | 4663 | 8.0 | 锚点确认MediaTek PAM-4作者身份，唯一h命中为拼写不同的网络方向作者已排除，无本人h数值，留空。 |
| 7 | Benjamin G. Lee | 4837 | 7.2 | 锚点确认NVIDIA硅光作者身份且二次检索复现Bohrium h=42，但该档案仅列18篇、h大于论文数属合并/碎片档案，留空。 |
| 8 | Nikola Nedovic | 4903 | 7.2 | 锚点确认NVIDIA光互连作者身份，但检索无h数值，留空。 |
| 9 | Ward Lopes | 4926 | 7.2 | 锚点确认NVIDIA光接收机作者身份，但检索无h数值，留空。 |
| 10 | Daniel H Morris | 5106 | 7.0 | 锚点确认Meta Reality Labs SRAM/AR SoC作者身份，但检索无h数值，留空。 |
| 11 | Karl Kaiser | 5260 | 7.0 | 锚点确认5nm传感器SoC智能眼镜作者身份，但检索无h数值且姓名高度同名，留空。 |
| 12 | Matheus T. Moreira | 5313 | 7.0 | 锚点确认DAC 2025 LLM-EDA及早期EDA工作作者身份，但检索无h数值，留空。 |
| 13 | Tsz-Bin Liu | 6060 | 6.0 | 锚点确认MediaTek新竹PAM-4作者身份，但检索无h数值，留空。 |
| 14 | Stephen G. Tell | 6646 | 5.1 | 锚点确认NVIDIA电路/光互连作者身份且二次检索复现Bohrium h=67，但该档案仅列29篇且机构错配属合并档案，留空。 |
| 15 | Thomas H. Greer | 6660 | 5.1 | 锚点确认NVIDIA光互连/CPO作者身份，但检索无h数值，留空。 |
| 16 | Daniel H. Morris | 6819 | 5.0 | 锚点确认Meta Reality Labs可穿戴AR存储作者身份（与idx10疑同人），但检索无h数值，留空。 |
| 17 | Yoshinori Nishi | 7717 | 4.2 | 锚点确认NVIDIA互连/光接收机作者身份，但检索无h数值，留空。 |
| 18 | Aram H. Markosyan | 8081 | 3.5 | 锚点确认Meta FAIR LLM与DAC 2025作者身份，但两次检索档案均无数值型h，留空。 |
| 19 | Dinesh Patil | 8150 | 3.5 | 锚点确认Meta传感器SoC智能眼镜作者身份，但检索无h数值且姓名高度同名，留空。 |
| 20 | Baolin Yi | 8736 | 3.0 | 锚点已确认（Meta、AR SoC内存/LLM论文作者），但检索仅见ORCID与同名推荐系统学者，未见本人h数值，故留空。 |
| 21 | Camillo Tamma | 8776 | 3.0 | 锚点已确认（AR SoC论文作者、早年SLAC ASIC），但未检索到带h数值的本人档案，故留空。 |
| 22 | Chen-Hao Chang | 8813 | 3.0 | 锚点已确认（ISSCC 2023 112Gb/s PAM-4收发器作者），但同名学者众多且未见与该作绑定的h数值，故留空。 |
| 23 | Cheng-En Shieh | 8817 | 3.0 | 锚点已确认（MediaTek Hsinchu、ISSCC 2025 212.5Gb/s PAM-4作者），但未见本人h数值档案，故留空。 |
| 24 | Chia-Sheng Peng | 8834 | 3.0 | 锚点已确认（MediaTek、ISSCC 2023 112Gb/s PAM-4作者及相关专利），但未见本人h数值，故留空。 |
| 25 | Chih-Yi Kuan | 8839 | 3.0 | 锚点已确认（ISSCC 2023 112Gb/s PAM-4作者），检索另见同名音乐信号处理作者，未见可归属本人的h数值，故留空。 |
| 26 | Chun-Han Chen | 8860 | 3.0 | 锚点已确认（MediaTek Hsinchu、ISSCC 2025 212.5Gb/s PAM-4作者），检索h数值均属同名他人，故留空。 |
| 27 | Chung-Hsien Tsai | 8863 | 3.0 | 锚点已确认（ISSCC 2023 112Gb/s PAM-4作者），检索h数值属同名语音/数学等他人，故留空。 |
| 28 | Deng-Fu Weng | 8910 | 3.0 | 锚点已确认（ISSCC 2023 112Gb/s PAM-4作者），但未检索到本人h数值档案，故留空。 |
| 29 | Dhinessh Hamachandran | 8914 | 3.0 | 锚点部分确认但图内姓氏与公开记录Ramachandran不一致，且未见h数值，身份存疑故留空。 |
| 30 | Ehung Chen | 8942 | 3.0 | 锚点已确认（E-Hung Chen、MediaTek、112/212.5Gb/s PAM-4作者），但两次检索均未见本人h数值，故留空。 |
| 31 | Hsin-Ta Chien | 9097 | 3.0 | 锚点已确认（MediaTek Hsinchu、ISSCC 2025 212.5Gb/s PAM-4作者，ORCID在案），但未见h数值，故留空。 |
| 32 | Jaspreet Gandhi | 9158 | 3.0 | 锚点已确认（Meta、AR内存论文作者及封装方向），但未检索到带h数值的本人档案，故留空。 |
| 33 | Jengfeng Li | 9166 | 3.0 | 锚点弱确认（同名Jeng-Feng Li为NTU PAM-4收发器作者、方向一致），但未见与ISSCC 2025代表作绑定的h数值，故留空。 |
| 35 | Ke-Chung Wu | 9294 | 3.0 | 锚点已确认（MediaTek Hsinchu、ISSCC 2025 212.5Gb/s PAM-4作者），但未见本人h数值，故留空。 |
| 36 | Mantian Zhang | 9390 | 3.0 | 锚点已确认（ISSCC 2023 112Gb/s PAM-4作者），但未检索到本人h数值档案，故留空。 |
| 37 | Paul Diefenbaugh | 9552 | 3.0 | 锚点已确认（Meta AR SoC论文作者、早年Intel低功耗方向），但两次检索均未见h数值，故留空。 |
| 38 | Pei-Chieh Liu | 9560 | 3.0 | 锚点已确认（MediaTek Hsinchu、ISSCC 2025 212.5Gb/s PAM-4作者），检索h数值均属Pei Liu等同名/近名他人，故留空。 |
| 39 | Po-Jui Li | 9581 | 3.0 | 代表作锚点确认其为MediaTek 212.5Gb/s PAM-4论文作者，但两次检索均无可见h数值且有同名化学论文干扰，故留空。 |
| 40 | Ruey-Bo Sun | 9636 | 3.0 | 代表作锚点确认其为112Gb/s PAM-4论文作者且专利记录指向MediaTek，但无可见h数值，故留空。 |
| 41 | Sheng-Tsung Hsu | 9720 | 3.0 | 代表作锚点确认其为112Gb/s PAM-4论文作者，但检索只见同名视频编码/体育记录且无h数值，故留空。 |
| 42 | Shih-Hao Huang | 9730 | 3.0 | 锚点确认其为MediaTek 212.5Gb/s论文作者且早年NYCU光接收机方向一致，但无可见h数值且同名众多，故留空。 |
| 43 | SoonWon Kwon | 9771 | 3.0 | 代表作锚点确认其为MediaTek Irvine 212.5Gb/s论文作者，但检索多为同名经济学记录且无h数值，故留空。 |
| 44 | Tzu-Shun Lin | 9875 | 3.0 | 代表作锚点确认其为MediaTek Hsinchu作者，但可见h=9档案为成大ZnO/气候等同名合并方向，与锚点不一致，故留空。 |
| 45 | Vidhan Jolly | 9888 | 3.0 | 代表作锚点确认其为MediaTek Irvine 212.5Gb/s论文作者，但两次检索均无可见h数值，故留空。 |
| 46 | Yoshi Nishi | 10036 | 3.0 | 锚点确认其为NVIDIA Yoshinori Nishi且DWDM光链方向一致，但无可见h数值，故留空。 |
| 48 | Chris Cummins | 10798 | 2.1 | 锚点确认其为Meta AI编译器优化与DAC LLM论文作者，但两次检索均无可见h数值，故留空。 |
| 49 | Fei Hua | 10977 | 2.1 | 锚点确认其为Rutgers量子编译方向NAPA作者，但无可见h数值且同名风险高，故留空。 |
| 53 | John W. Poulton | 11370 | 2.1 | 锚点确认其为NVIDIA高速信号/光接收机作者，但两次检索均无可见h数值，故留空。 |
| 54 | Jonathan Reid | 11377 | 2.1 | 代表作锚点确认其为Meta SRAM论文作者，但同名记录众多且无可见h数值，故留空。 |
| 55 | Steve Tell | 12188 | 2.1 | 锚点确认其为NVIDIA Stephen G. Tell，但Bohrium h=67与29篇矛盾属合并档案且与exaly h=16冲突，故留空。 |
| 56 | Trey Greer | 12308 | 2.1 | 锚点确认其为NVIDIA Circuits Research光接收机作者，但两次检索均无可见h数值，故留空。 |
| 57 | Warren Hunt | 12361 | 2.1 | 锚点为Meta DAC LLM论文作者，与UT Austin的Warren A. Hunt Jr.为不同人且无可见h数值，故留空。 |
| 58 | Xuehai Qian | 12508 | 2.1 | 锚点论文NAPA及Purdue/Tsinghua机构已确认，但两次检索均未见h-index数值，故留空。 |
| 59 | Zhixin Song | 12763 | 2.1 | 锚点论文NAPA及Georgia Tech物理系已确认，但未见本人h-index数值且有同名干扰，故留空。 |
| 60 | Chris Thompson | 13049 | 1.5 | 常见名，锚点可穿戴SoC论文已确认，但未找到机构匹配且带h-index的档案，故留空。 |
| 61 | Debabrata Mohapatra | 13091 | 1.5 | 锚点论文及Meta/Purdue背景已确认，但可见h值属近名他人、本人无数值，故留空。 |
| 62 | Matheus Trevisan Moreira | 13522 | 1.5 | Meta机构与3D SoC锚点已确认，但h值21与23冲突，二次复核仍冲突，故留空。 |
| 63 | Max Bowman | 13528 | 1.5 | 锚点论文QContext及Rice/Argonne背景已确认，但两次检索均未见h-index数值，故留空。 |
| 64 | Jeffrey Larson | 14344 | 0.9 | 锚点论文QContext及Argonne身份已确认，但两次检索均未见h-index数值，故留空。 |
| 66 | Pranav Gokhale | 14491 | 0.9 | 锚点论文QContext已确认，但h值21二次复核未复现且出现旧快照19，故留空。 |
| 67 | Siddharth Dangwal | 14553 | 0.9 | 锚点论文QContext及芝加哥大学身份已确认，但两次检索均未见h-index数值，故留空。 |
| 68 | Adamandia Kapopoulou | — | — | 导师锚点Bart Deplancke及EPFL机构已确认，但两次检索均未见h-index数值，故留空。 |
| 69 | Adelmo Cristiano Innocenza Malossi | — | — | 导师锚点Alfio Quarteroni及EPFL/IBM经历已确认，但两次检索均未见h-index数值，故留空。 |
| 70 | Alexandra-Mihaela Olteanu | — | — | 导师锚点Jean-Pierre Hubaux及EPFL隐私方向已确认，但两次检索均未见h-index数值，故留空。 |
| 72 | Alina Isakova | — | — | 导师锚点Bart Deplancke及EPFL/Stanford经历已确认，但两次检索均未见h-index数值，故留空。 |
| 73 | Andrea Bartezzaghi | — | — | 导师锚点Alfio Quarteroni及EPFL/IBM身份已确认，但唯一h值片段疑似他人简介串扰不可信，故留空。 |
| 74 | Andrea Manzoni | — | — | 导师锚点Alfio Quarteroni及米兰理工机构已确认，但现值39与41跨库冲突且旧Google Scholar值过时，故留空。 |
| 75 | Andreas Massouras | — | — | 导师锚点Bart Deplancke及EPFL果蝇基因组方向已确认，但两次检索均未见h-index数值，故留空。 |
| 76 | Ann-Kristin Hov | — | — | 导师锚点Bart Deplancke及EPFL学位论文已确认，但两次检索均未见h-index数值，故留空。 |
| 77 | Annalisa Quaini | — | — | 锚点已确认（advisor Alfio Quarteroni; EPFL/University of Houston cardiovascular numerical modeling），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 78 | Antonello Gerbi | — | — | 锚点已确认（advisor Alfio Quarteroni at EPFL CMCS; cardiac electromechanics thesis 2018），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 81 | Carine Delattre-Gubelmann | — | — | 锚点已确认（past EPFL PhD student of Bart Deplancke (2013); yeast one-hybrid/ZFP30 work），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 82 | Carlo D'Angelo | — | — | 锚点已确认（past EPFL PhD student of Alfio Quarteroni; traffic-flow and Stokes-Darcy hemodynamics papers），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 83 | Caterina Collodet | — | — | 锚点已确认（EPFL PhD codirected by Bart Deplancke (2019); AMPK/FLCN work at Nestle Research EPFL），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 84 | Christian Vincent Mouchet | — | — | 锚点已确认（co-author with Jean-Pierre Hubaux on Lattigo multiparty homomorphic encryption at EPFL），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 85 | Christoph Winkelmann | — | — | 锚点已确认（past EPFL PhD student of Alfio Quarteroni; interior-penalty finite elements, later ABB Corporate Research），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 86 | Claudia Maria Colciago | — | — | 锚点已确认（EPFL PhD supervised by Alfio Quarteroni (2014); reduced-order fluid-structure interaction for haemodynamics），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 87 | Constant Gbaguidi | — | — | 锚点已确认（EPFL telecommunication services with Jean-Pierre Hubaux; hybrid Internet/telecom architecture papers），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 88 | Daniele Lamponi | — | — | 锚点已确认（EPFL PhD directed by Alfio Quarteroni; one-dimensional blood-flow models），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 89 | David Froelicher | — | — | 锚点已确认（EPFL PhD with Jean-Pierre Hubaux at LDS; privacy-preserving federated analytics/Drynx），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 90 | Davide Forti | — | — | 锚点已确认（EPFL CMCS with Alfio Quarteroni; INTERNODES non-conforming interface method），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 91 | Diego Mastalli | — | — | 锚点已确认（past EPFL PhD student of Alfio Quarteroni; peritoneal dialysis system patent with Quarteroni），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 93 | Djordje Jevdjic | — | — | 锚点已确认（EPFL PhD under Babak Falsafi (2015); Unison Cache/Clearing the Clouds, later NUS），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 94 | Dobri Simeonov | — | — | 锚点已确认（EPFL quantum electronics/photonics with Nicolas Grandjean; GaN/AlInN microdisk blue lasing），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 95 | Domenico Ferrari | — | — | 锚点已确认（UC Berkeley CS professor emeritus, Tenet Group; advisor of Vern E. Paxson, Brian D. Whetten, Wendy Heffner per Berkeley EECS dissertation list），但检索结果原文未见可归属本人的 h-index 数值，故留空。 |
| 96 | Dominic Jeffrey Yurk | — | — | 锚点已确认（Caltech/Abu-Mostafa），但检索结果原文无 h 数值，留空。 |
| 97 | Dominique Zosso | — | — | 锚点已确认（EPFL/Thiran 2011），但多次检索原文均无 h 数值，留空。 |
| 98 | Don Howard Lee | — | — | 导师锚点未在检索中确认且姓名常见，无可见 h 数值，留空。 |
| 99 | Donald Charles Forster | — | — | 导师锚点未在检索中确认，无可见 h 数值，留空。 |
| 100 | Donald Henry Close | — | — | Caltech 1965 论文已确认但导师锚点未显示，无可见 h 数值，留空。 |
| 101 | Donald Lloyd Watts | — | — | 锚点已确认（Caltech/Carver Mead 1993），无可见 h 数值，留空。 |
| 102 | Donald S. Clark | — | — | 锚点已确认（McMaster 的 Caltech 导师），年代早且有近名混淆，无可见 h 数值，留空。 |
| 103 | Donald Theodore Greenwood | — | — | 锚点已确认（Caltech/McCann 1951），无可见 h 数值，留空。 |
| 104 | Donatello Acquaviva | — | — | 锚点已确认（EPFL/Ionescu 2010），结果中 H-index 40 属他人，本人无可见数值，留空。 |
| 105 | Dongqing Wang | — | — | 锚点已确认（EPFL/Süsstrunk），但同名他人混杂且本人无可见 h 数值，留空。 |
| 106 | Dongyan Zhou | — | — | 锚点已确认（Caltech/Middlebrook、Ćuk 1996），无可见 h 数值，留空。 |
| 107 | Dongyang Kang | — | — | 锚点已确认（Caltech/Yu-Chong Tai MEMS），无可见 h 数值，留空。 |
| 108 | Dorina Thanou | — | — | 锚点已确认（EPFL/Frossard），多次检索原文均无 h 数值，留空。 |
| 109 | Doris Xin | — | — | 锚点已确认（UC Berkeley/Parameswaran），结果中 h 数值属导师或他人，本人无可见数值，留空。 |
| 110 | Douglas A. Kerns | — | — | 锚点已确认（Caltech/Hopfield 1993），无可见 h 数值，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 10 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 10 + 留空 100 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand57.csv` 10 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
