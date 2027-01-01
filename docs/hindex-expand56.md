# h-index Expand56（2027-01-02）

基线 HEAD `e08fb30`。口径全沿用 `docs/hindex-expand55.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（6 并行分批，共 208 次批次检索含填上者二次复核，汇总复查另 13 次检索），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 13 人，留空 97 人，限流未检索 0 人，填充率 13/110=11.8%**。汇总复查 13 人中 11 人再现原值（Matteo Nardello 15、Bin Zheng 22、He-Xiu Xu 61、Andrea Albanese 8、Federica Zonzini 17、Anaïs Badoual 7、Aurélien Bourquard 14、Daniel Andreas Schmitter 13、Daniele Perrotta 6、Denis Lalanne 31、Diego Matteo Antognini 9）；Denis Sheynikhovich、Dina Khaled Sayed Abdelhadi 两人汇总检索片段未浮现数值、锚点确认且无冲突值，批次两次独立检索均已复现原值，故保留，无剔除。
- 候选构成：61 人有 score（最高 Hantao Xu 29.9、战力第 1,150 名，无 Top1000 候选）+ 49 人 score 空（姓名序 Alessandro De Simone → Dionisije Sopic，多为 EPFL/Caltech/UC Berkeley 导师边端点，排名/score 记「—」）。
- 未尝试且无 h 池 2,095 人（有 score 61 人、score 空 2,034 人）；本批后余 1,985 人。
- 基线 graph persons 22,075，图内已有 `h_index` 3,034 人；`data/hindex.csv` 主表 3,033 行（graph 比主表多 1 人，沿 Expand49–55 披露，原因未在本子任务追查）。本批并入后主表应为 3,033+13=3,046 行（合并时以届时主表行数为准并先复查并行改动）。
- Top1000 覆盖：当前 graph 451/1000（45.1%），本批无 Top1000 候选，并入后仍 451/1000，距 80% 判据还差 349 人。
- 来源分布（13 条）：alphaXiv 6、exaly 4、Bohrium 1、AD Scientific Index 1、OpenAlex 衍生档案 1。
- 输出 `data/hindex_expand56.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，13 行）。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。

## 填上 13 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 20 | Matteo Nardello | 15 | alphaXiv | University of Trento低功耗IoT/TinyML，代表作与图内一致；批次两次+汇总复查均h15。 |
| 21 | Bin Zheng | 22 | Bohrium | 浙江大学信息与电子工程学院超表面，Min Huang合著圈一致，同名土木档案已排除；三次均h22。 |
| 22 | He-Xiu Xu | 61 | alphaXiv | 空军工程大学超表面/电磁波前调控，与时调超表面及回射器锚点一致；三次均h61。 |
| 25 | Andrea Albanese | 8 | alphaXiv | 特伦托大学TinyML产品质检，与图内一致；三次均h8。 |
| 26 | Federica Zonzini | 17 | alphaXiv | 博洛尼亚大学振动结构健康监测，代表作与图内一致；三次均h17。 |
| 65 | Anaïs Badoual | 7 | exaly | EPFL Biomedical Imaging Group、Unser 2019博士，细分蛇分割代表作一致；三次均h7。 |
| 67 | Aurélien Bourquard | 14 | alphaXiv | EPFL Biomedical Imaging Group、Unser，Hessian范数正则化一致；三次均h14。 |
| 76 | Daniel Andreas Schmitter | 13 | alphaXiv | EPFL Biomedical Imaging Group样条形状处理/生物医学分割一致；三次均h13。 |
| 77 | Daniele Perrotta | 6 | exaly | EPFL LCSO、Waser 2018博士，氨环丙烷环加成代表作一致；现行快照三次均h6，label已注德文版重复计数caution。 |
| 85 | Denis Lalanne | 31 | exaly | EPFL Pearl Pu 1999博士、现Fribourg Human-IST、RECOLA一致；三次均h31。 |
| 87 | Denis Sheynikhovich | 13 | exaly | EPFL计算神经科学、Gerstner 2007博士、现Sorbonne空间导航一致；批次两次h13，汇总确认锚点无冲突值。 |
| 101 | Diego Matteo Antognini | 9 | OpenAlex衍生档案 | EPFL、Faltings合著Rationalization through Concepts等与锚点一致；多次及汇总均h9。 |
| 106 | Dina Khaled Sayed Abdelhadi | 2 | AD Scientific Index | EPFL、Urbanke、量子纠错/纠缠蒸馏一致；批次两次h2，汇总确认锚点无冲突值。 |

## 留空

以下 97 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Hantao Xu | 1150 | 29.9 | 锚点确认：国防科技大学电子科学与技术学院、超表面/雷达干扰，与代表作一致。无可填h：未见本人h数值，同名者为电池/化学方向，常见名混杂。 |
| 2 | Yongxiang Liu | 1728 | 21.2 | 锚点强匹配：国防科技大学教授、雷达/SAR/遥感，exaly列223篇/4,121引/h36且高引作方向一致。无可填h：二次独立检索未复现h36，alphaXiv列278篇，篇数跨源不一致疑覆盖碎片，按口径留空。 |
| 3 | Yusheng Yang | 2480 | 15.4 | 锚点为国防科技大学超表面/Luneburg透镜。无可填h：可见exaly h39为超级电容器/碳材料方向、Research.com为材料/土壤方向，均非本人，合并/同名。 |
| 4 | Shijian Yu | 2623 | 14.7 | 锚点确认：国防科技大学、数字编码超表面/雷达欺骗干扰。无可填h：未见本人h数值原文。 |
| 5 | Jinxing Guo | 2940 | 13.1 | 锚点确认：国防科技大学超表面雷达组。无可填h：未见本人h数值（可见h15为Jianping Guo，非本人）。 |
| 6 | Yihao Xu | 3060 | 12.6 | 锚点为国防科技大学雷达超表面。无可填h：可见alphaXiv h18为Northeastern University光学超表面方向，机构与代表作均不符，同名。 |
| 7 | Zhangbiao Yang | 3091 | 12.4 | 锚点确认：国防科技大学、THz吸收/超表面。无可填h：Scopus片段h6未显示作者名且机构与锚点无法确认一致，存疑；且与#12为同一人姓名变体碎片。 |
| 8 | Zhen Liu | 3292 | 12.0 | 锚点强匹配：国防科技大学雷达信号处理/超表面，exaly列77篇/1,164引/h16且高引作含锚点代表作。无可填h：该快照篇数与ResearchGate 150篇及另一exaly片段110篇冲突，碎片/过时，二次检索无一致独立值。 |
| 9 | Qingqing Zhang | 4171 | 9.1 | 锚点确认：国防科技大学、Origami超表面回射器。无可填h：exaly h5/23篇未显示锚点代表作/机构，常见名无法确认。 |
| 10 | Mingming Ma | 4428 | 8.5 | 锚点为PIN光电二极管/双频带通滤波器。无可填h：未见本人h数值，可见同名者为MIT聚合物方向，锚点不符。 |
| 11 | Sebin Shaji Philip | 5386 | 7.0 | 锚点确认：University of Trento、间歇计算/RISC-V代表作一致。无可填h：未见本人h数值原文。 |
| 12 | Zhang-Biao Yang | 5533 | 7.0 | 锚点确认：国防科技大学、SIW-SSPP模式复合波导代表作一致。无可填h：未见本人h数值，且与#7 Zhangbiao Yang为同一人变体碎片，不重复填。 |
| 13 | Kasim Sinan Yildirim | 5800 | 6.1 | 锚点确认：University of Trento副教授、间歇/无电池计算，ResearchGate列95篇/1,734引。无可填h：原文未见h数值，AD/Bohrium/exaly/alphaXiv定向检索均未复现。 |
| 14 | Edevaldo Pereira Da Silva | 5857 | 6.0 | 锚点确认：NXP低功耗SoC、duty-cycled代表作一致。无可填h：未见本人h数值（可见h19为合作者Visvesh S. Sathe）。 |
| 15 | Xiaobei Bian | 6240 | 5.6 | 锚点确认：国防科技大学、Origami/Luneburg超表面回射器。无可填h：未见本人h数值原文。 |
| 16 | Cheng Zhong | 6769 | 5.0 | 锚点为Doherty功放。无可填h：可见h84/85为武汉大学有机电子/化学方向，另有h17、h9等同名档案，跨源冲突且锚点不符。 |
| 17 | Jiachao Li | 6878 | 5.0 | 锚点为PIN光电二极管RF输出功率论文。无可填h：检索结果稀少，未见本人h数值，常见名无法确认。 |
| 18 | Simone Ruffini | 7092 | 5.0 | 锚点确认：Trento组、无电池间歇计算代表作一致。无可填h：未见本人h数值。 |
| 19 | Ziyang Gu | 7279 | 4.8 | 锚点为国防科技大学超表面/RFID标签。无可填h：未见本人h数值，代表作未能与任何h档案对应。 |
| 23 | Kevin Patiño Sosa | 8255 | 3.5 | 无可填h：未检索到可见h数值，首检仅无关结果，锚点未获确认。 |
| 24 | Alessandro Torrisi | 8624 | 3.0 | 锚点确认：University of Trento、transiently-powered/batteryless communication与代表作一致。无可填h：无可见h数值原文。 |
| 27 | Luca Santoro | 9324 | 3.0 | 锚点确认：University of Trento、UWB ranging sensor deployment与代表作一致。无可填h：无可见h数值，同名风险下不推断。 |
| 28 | Yifu Sun | 9943 | 3.0 | 锚点确认：国防科技大学、RIS hybrid beamforming与代表作一致。无可填h：无可见h数值原文。 |
| 29 | Xiaolong Su | 10099 | 2.7 | 锚点确认：国防科技大学、数字编码超表面雷达干扰方向一致。无可填h：无可见h数值原文。 |
| 30 | Jianbao Wang | 11225 | 2.1 | 锚点论文机构为陆军工程大学。无可填h：Scopus h6片段机构与锚点不一致，疑同名或碎片。 |
| 31 | Julian Arenas | 11338 | 2.1 | 锚点方向确认：Georgia Tech Sathe组、duty-cycled SoC/energy recycling论文网络一致。无可填h：无可见h数值原文。 |
| 32 | Kai-Da Xu | 11379 | 2.1 | 锚点为西安交通大学超表面方向。无可填h：Research.com片段称University of Alcala、500+篇，疑合并档案且无可见h数值。 |
| 33 | Min Huang | 11641 | 2.1 | 常见名；锚点确认浙江大学超表面方向及与Bin Zheng合作。无可填h：无可见h数值原文。 |
| 34 | Mingtuan Lin | 11661 | 2.1 | 锚点确认：国防科技大学、SIW/spoof surface plasmon waveguide与代表作一致。无可填h：无可见h数值原文。 |
| 35 | Rentang Hong | 11891 | 2.1 | 锚点确认：陆军工程大学、spoof surface plasmon waveguide方向一致。无可填h：无可见h数值原文。 |
| 36 | Rongxing Qin | 11910 | 2.1 | 仅确认锚点双频带通滤波器论文被引记录。无可填h：无可见h数值原文。 |
| 37 | Shao-Wei Yong | 12017 | 2.1 | 锚点确认：国防科技大学、SIW-SSPP waveguide/filter方向一致。无可填h：无可见h数值原文。 |
| 38 | Shunlian Chai | 12063 | 2.1 | 无可填h：未检索到本人锚点确认及可见h数值，结果中Shunai Che为他人。 |
| 39 | Ting Qian | 12220 | 2.1 | 无可填h：仅见Scopus h6（武汉海军装备实验室、超表面题录），与锚点双频带通滤波器论文无对应证据，同名存疑，锚点未确认。 |
| 40 | Ximeng Zhang | 12404 | 2.1 | 锚点确认：国防科技大学电子科学学院、SSPP波导论文。无可填h：无任何h数值出现在检索结果原文。 |
| 41 | Xinyang Mao | 12418 | 2.1 | 锚点方向确认：时调超表面/RFID同组论文可见。无可填h：无h数值，Scopus h6为无关作者串扰不采。 |
| 42 | Yun Cheng | 12790 | 2.0 | 锚点确认：国防科技大学、Gridless DoA第一作者。无可填h：researchr别名页149篇明显合并多位同名者，且无h数值。 |
| 43 | Alberto Girolami | 12850 | 1.5 | 锚点确认：博洛尼亚大学DEI、GSP振动论文合著。无可填h：无h数值可见。 |
| 44 | Chenlin He | 12963 | 1.5 | 无可填h：锚点论文未定位到本人主页/档案，无h数值，身份锚点未确认。 |
| 45 | Kang An | 13332 | 1.5 | 锚点确认：国防科技大学六十三所、RIS/卫星通信。无可填h：exaly同页双值冲突（同行评审h37/125篇 vs 全部文档h40/143篇）且版本2025-02-01过时，二次检索无数值原文。 |
| 46 | Maria Doglioni | 13433 | 1.5 | 锚点确认：特伦托大学博士生、battery-free/PMFC同组。无可填h：无h数值可见。 |
| 47 | Minxian Song | 13485 | 1.5 | 锚点确认：电子科技大学、Doherty/线性化器同组多篇。无可填h：无h数值可见。 |
| 48 | Xubin Zhang | 13865 | 1.5 | 锚点同组论文可见（电子科技大学Doherty组）。无可填h：同名者众多，无可锚定的h数值。 |
| 49 | Yongwen Yin | 13930 | 1.5 | 锚点确认：电子科技大学Doherty组。无可填h：无h数值可见。 |
| 50 | Junpeng Shi | 14030 | 1.2 | 锚点确认：国防科技大学电子对抗学院、DoA方向。无可填h：exaly命中为材料学院同名者，非本人。 |
| 51 | Tianpeng Liu | 14077 | 1.0 | 锚点确认：国防科技大学、DoA同组。无可填h：无h数值可见。 |
| 52 | Alessandro Marzani | 14102 | 0.9 | 锚点确认：博洛尼亚大学结构力学教授、锚点论文合著者。无可填h：exaly新鲜快照单源h46（226篇/5,949引），两次换词二次检索均无第二数值原文复核，按二次复核口径留空。 |
| 53 | Daniele Fontanelli | 14174 | 0.9 | 锚点确认：特伦托大学测量与机器人教授。无可填h：数值冲突，exaly新清单h32（221篇）vs 旧页h26（195文档），覆盖口径/快照不一致。 |
| 54 | Gan Zheng | 14221 | 0.9 | 锚点确认：华威大学教授、IEEE Fellow、RIS方向。无可填h：仅exaly h48（155篇、约312天前抓取）单源且过时/碎片，二次检索无数值原文。 |
| 55 | Gianluca Fiacco | 14223 | 0.9 | 锚点确认：特伦托大学、TinyML锚点论文合著者。无可填h：无h数值可见。 |
| 56 | Luca De Marchi | 14334 | 0.9 | 锚点确认：博洛尼亚大学DEI、导波SHM、锚点论文合著者。无可填h：ScienceDirect/Scopus单源h29，两次换词二次检索无第二数值原文复核。 |
| 57 | Patrick Pastorelli | 14402 | 0.9 | 锚点同组（特伦托battery-free组）仅在会议目录见名。无可填h：无本人档案与h数值，锚点弱。 |
| 58 | Symeon Chatzinotas | 14493 | 0.9 | 锚点确认：University of Luxembourg/SnT、卫星通信、RIS与非地面网络。无可填h：AD/exaly/alphaXiv论文数、引用数与h差异明显，跨源冲突及档案膨胀风险。 |
| 59 | Yonggang Zhu | 14560 | 0.9 | 锚点确认：国防科技大学第六十三研究所、RIS方向。无可填h：未检索到可明确归属本人的h数值原文，且为常见名。 |
| 60 | Panhe Hu | 14669 | 0.6 | 锚点确认：国防科技大学电子科学学院、超表面/HRRP方向。无可填h：未检索到明确h数值原文。 |
| 61 | Peng You | 14671 | 0.6 | 锚点可确认至国防科技大学雷达/HRRP/超表面工作线。无可填h：同名者众多，未检索到可安全归属本人的h数值原文。 |
| 62 | Alessandro De Simone | — | — | 无可填h：检索到的EPFL同名者关联Pierre Gonczy实验室及细胞生物学，未确认与Felix Naef导师锚点一致，亦无h数值原文。 |
| 63 | Alexandre Alain Schöpfer | — | — | 锚点确认：EPFL Chemistry、Jerome Waser课题组。无可填h：无h数值原文可见。 |
| 64 | Alexis Goujon | — | — | 锚点确认：EPFL Biomedical Imaging Group、Michael Unser导师、逆问题方向。无可填h：alphaXiv档案未在检索原文显示指标。 |
| 66 | Ashis Kumar Das | — | — | 锚点确认：EPFL、Jerome Waser课题组钯催化化学。无可填h：同名者涉及多个不同领域，无可安全归属本人的h数值原文。 |
| 68 | Bastian Antoine Rodolphe Claude Muriel | — | — | 锚点确认：EPFL、Jerome Waser课题组及2021年博士论文。无可填h：无h数值原文可见。 |
| 69 | Benjamin Zoller | — | — | 锚点确认：EPFL Naef Lab博士、基因调控与转录爆发。无可填h：无明确h数值原文。 |
| 70 | Christine Alice Jacqueline Marty | — | — | 锚点确认：EPFL LCSO、Jerome Waser课题组KEAP1生物偶联。无可填h：无h数值原文可见。 |
| 71 | Clémence Yumie Syloun Hurni | — | — | 锚点确认：EPFL Naef Lab博士、昼夜节律/空间转录组学。无可填h：无h数值原文可见。 |
| 72 | Colas Noé Droin | — | — | 锚点确认：EPFL Naef Lab博士及肝脏基因表达代表作。无可填h：无本人h数值原文，检索指标属合作者。 |
| 73 | Cédric Gobet | — | — | 锚点确认：EPFL、Felix Naef课题组昼夜节律基因表达。无可填h：无h数值原文可见。 |
| 74 | Cédric Vonesch | — | — | 锚点确认：EPFL Biomedical Imaging Group、Michael Unser导师、小波反卷积/FALCON。无可填h：无本人h数值原文。 |
| 75 | Damien Lionel Nicolas | — | — | 锚点确认：EPFL Naef Lab、昼夜节律转录爆发及2017年博士论文。无可填h：另有同名者，无可归属本人的h数值原文。 |
| 78 | Davinia Fernández González | — | — | 锚点确认：EPFL/Waser、高价碘/EBX、2011论文。无可填h：两次检索均无原文可见h数值，同名者已排除。 |
| 79 | Davut Kavranoglu | — | — | 锚点部分确认：Caltech EE PhD。无可填h：唯一线索Scopus片段h39未显示姓名、机构无法确认归属。 |
| 80 | Dayalan P. Kasilingam | — | — | 锚点确认：Caltech 1987 PhD、Rutledge组毫米波成像、现UMass Dartmouth。无可填h：两次检索均无原文可见h数值。 |
| 81 | Debdatta Ray | — | — | 锚点确认：EPFL Nanophotonics and Metrology Lab、Olivier Martin、hybrid metasurfaces。无可填h：两次检索均无原文可见h数值。 |
| 82 | Deepan Kishore Kumar | — | — | 锚点确认：Caltech EE、Nai-Chang Yeh、石墨烯纳米带。无可填h：Bohrium档案h8/38篇混入他人论文，属合并档案。 |
| 83 | Dejan Novakovic | — | — | 锚点确认：EPFL、Falsafi导师、cloud services。无可填h：两次检索均无本人h数值。 |
| 84 | Demetri Psaltis | — | — | 身份确认：EPFL Optics Lab、optofluidics/holography。无可填h：数值跨源冲突105/98/80及exaly碎片h20，按口径留空。 |
| 86 | Denis Sallin | — | — | 锚点确认：EPFL Elab、Maher Kayal、2016 PhD、MOS-PN光电探测器。无可填h：两次检索均无本人h数值。 |
| 88 | Denisa Gabriela Ghita | — | — | 锚点确认：EPFL network tomography、Argyraki/Thiran共同指导、2012论文。无可填h：两次检索均无原文可见h数值。 |
| 89 | Deniz Karapetian Armani | — | — | 锚点确认：Caltech 2005、Vahala组、Ultra-High-Q微腔论文。无可填h：三次检索均无原文可见h数值。 |
| 90 | Deniz Türkay | — | — | 锚点确认：EPFL PV-Lab、Christophe Ballif、perovskite-Si tandem。无可填h：两次检索均无本人h数值。 |
| 91 | Dennis C.-W. Chen | — | — | 锚点确认：UC Berkeley EECS 1981、导师T. Kenneth Gustafson。无可填h：无本人h数值，检索h119为他人已排除。 |
| 92 | Dennis John Packard | — | — | 锚点确认：Caltech 1976、Middlebrook、switching regulators建模。无可填h：两次检索均无原文可见h数值。 |
| 93 | Derek H. Fender | — | — | 身份确认：Caltech生物/电气工程、眼动控制。无可填h：exaly碎片冲突13篇/h10与12篇/h9并存。 |
| 94 | Derek Leong | — | — | 锚点确认：Caltech 2013博士、导师Tracey C. Ho、擦除编码/分布式存储。无可填h：alphaXiv档案一致但检索原文未见h数值。 |
| 95 | Devavrat Tomar | — | — | 锚点确认：EPFL LTS5、Jean-Philippe Thiran 2025届、医学影像域适应。无可填h：未见h数值。 |
| 96 | Devin Petersohn | — | — | 锚点确认：UC Berkeley 2021博士、Anthony D. Joseph、Modin dataframe。无可填h：未见h数值。 |
| 97 | Dewmini Sudara Marakkalage | — | — | 锚点确认：EPFL Integrated Systems Lab、Giovanni De Micheli、逻辑综合。无可填h：未见h数值。 |
| 98 | Dhiraj Kumar Sharma | — | — | 锚点确认：Caltech 1975博士论文。无可填h：其余结果多为同名他人，未见与锚点一致的h数值。 |
| 99 | Diana Cavalli | — | — | 锚点确认：EPFL、Jerome Waser 2024届、EBX炔基化。无可填h：未见本人h数值（结果中h29属他人）。 |
| 100 | Diego G. Dugatkin | — | — | 锚点确认：Caltech、Michelle Effros、多分辨率信源编码。无可填h：未见h数值。 |
| 102 | Dikran Damlamayan | — | — | 锚点确认：Caltech 1970、Charles Herach Papas、孔径天线。无可填h：未见h数值。 |
| 103 | Dimitrios Antsos | — | — | 锚点确认：Caltech PhD 1994、微波/毫米波HTS电路。无可填h：未见h数值。 |
| 104 | Dimitris Perdios | — | — | 锚点确认：EPFL LTS5、Jean-Philippe Thiran 2021、超声成像。无可填h：未见本人h数值（结果中h54/64属Kippenberg）。 |
| 105 | Dina Gamaleldin Ahmed Shawky Mahmoud | — | — | 锚点确认：EPFL 2024、Babak Falsafi、FPGA故障注入攻击。无可填h：未见h数值。 |
| 107 | Dinesh Chandra Verma | — | — | 锚点确认：UC Berkeley、Domenico Ferrari、IBM Fellow。无可填h：跨源冲突Wikipedia h50 vs exaly碎片h11/32篇，按冲突/碎片口径留空。 |
| 108 | Dinkar Vasudevan | — | — | 锚点确认：EPFL 2009论文、Emre Telatar方向一致。无可填h：未见h数值。 |
| 109 | Dino Carpentras | — | — | 锚点确认：EPFL 2018、Christophe Moser、视网膜成像。无可填h：未见h数值。 |
| 110 | Dionisije Sopic | — | — | 锚点确认：EPFL Embedded Systems Lab、David Atienza、癫痫发作检测/e-Glass。无可填h：未见h数值。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 13 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 13 + 留空 97 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand56.csv` 13 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 未改主表/graph/site，未 build，未 commit/push，未碰并行批次文件。
