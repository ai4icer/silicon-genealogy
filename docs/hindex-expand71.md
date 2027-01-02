# h-index Expand71（2027-01-02）

基线 HEAD `2fe499d`（Expand70 已并入）。口径沿用 `docs/hindex-expand70.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；打开页抽不到 h 数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立换词检索复核同值，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand70 并入后 persons 24,954、图内已有 `h_index` 3,152 人；按同一排除口径复算未尝试且无 h 池 3,392 人（有 score 209 人、score 空 3,183 人；历批留空已尝试名 18,282 个）。本轮候选 110 人全部为有 score 者（按 `weighted.score` 降序、同分姓名升序，最高 Seungjun Song 17.0、战力第 2,442 名，含 Top1000 共 0 人；最低 Yoann Pascal 1.5、战力第 15,147 名）。本批后余池 3,282 人（有 score 99 人、score 空 3,183 人）。

## 结果总览

- 候选 110 人全部主检索完成（五子批检索合计 196 次、打开来源页核对 15 次；汇总复查检索 2 次），限流未检索 0 人，全程未遇 429。
- **最终填上 2 人，留空 108 人，填充率 2/110=1.8%**（上轮 10/110=9.1%）。汇总复查 2 人全部同值再现、无剔除。
- 基线 graph persons 24,954，图内已有 `h_index` 3,152 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand71.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 457/1000（45.7%）；本批 Top1000 候选 0 人，Top1000 增量 +0，并入后仍 457/1000（45.7%），距 80% 判据还差 343 人。
- 来源分布（2 条）：Bohrium 2。
- 输出 `data/hindex_expand71.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，2 行）。

## 填上 2 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 22 | Youguang Zhang | 40 | Bohrium | caution: Bohrium档案246篇/6,494引用/h-index 40，开页核到该数值；机构School of Electronics and Information Engineering, Beihang University，页内有Computing-in-Memory/MTJ、SOT-MRAM论文及与Weisheng Zhao的合作，与锚点AM-CIM方向和合作者一致；两次独立换词检索均再现246/6,494/h40，exaly h15为HY-2海洋遥感同名者、Research.com 37为学科D-index子集均未采用。汇总复查再现h=40。 |
| 83 | Mohammad Hazzaz Mahmud | 12 | Bohrium | caution: Bohrium页开页核对Papers 25/Citations 620/h-index 12，机构Wolfspeed，页内含锚点论文Busbar Design and Optimization for Voltage Overshoot Mitigation of a Silicon Carbide High-Power Three-Phase T-Type Inverter且作者含Mohammad Hazzaz Mahmud，锚点匹配；二次独立换词检索复现同值h=12、620引用、25篇。汇总复查再现h=12。 |

## 留空

以下 108 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定、打开页抽不到数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Seungjun Song | 2442 | 17.0 | 仅OpenAlex锚点论文（Konkuk University）可核，无带h的作者主页，其余为棒球/医学同名者。 |
| 2 | Jihyun Baek | 3493 | 12.0 | Konkuk ADC合作关系可核，但无本人h主页，h相关命中为催化/医学同名者。 |
| 3 | Sein Oh | 4232 | 10.0 | alphaXiv摘要显40篇/352引用/h11且锚点匹配，但开页抽不到Metrics/h数值，故留空。 |
| 4 | Xiqing Liang | 4282 | 10.0 | 未找到与RF功放锚点匹配的作者主页或h数值，检索多为无关论文。 |
| 5 | Dongsik Lee | 4777 | 8.5 | 仅OpenAlex锚点论文记录，无带h的作者主页。 |
| 6 | Jingzhou Li | 7457 | 5.0 | Tsinghua Ventus/GPGPU身份可核，但无本人h主页，另有材料方向同名者干扰。 |
| 7 | Junmin Park | 7477 | 5.0 | 仅见院系榜单20篇/141引用，无本人h数值，其余为HCI/商科同名者。 |
| 8 | Yue-Nian Chen | 8397 | 4.0 | Xidian/UTS天线锚点可核，ORCID无h，未找到带h的指标主页。 |
| 9 | Y. Jay Guo | 9284 | 3.1 | Scilit摘要显h50、i10 167且UTS机构匹配，但打开Scilit与Research.com两页均抽不到h数值，故留空。 |
| 10 | Juyong Lee | 9975 | 3.0 | alphaXiv上h10的Juyong Lee为Changwon National University工业工程同名者，Konkuk ADC本人无h主页。 |
| 11 | Fangfei Yu | 11039 | 2.5 | Tsinghua GPGPU合作关系可核，但无本人h主页或h数值。 |
| 12 | Joonhyun Park | 11110 | 2.5 | Konkuk TI-SAR ADC论文可核，但无h主页，其余为法律/康复医学同名者。 |
| 13 | Gyuchan Cho | 11938 | 2.1 | Konkuk身份与ORCID可核（仅1项成果），无h数值来源。 |
| 14 | Ji Zhuang | 12171 | 2.1 | Fudan Atelier合作关系可核，但无本人h主页，检索到的h20为合作者Changhao Yan的。 |
| 15 | Lei Luo | 12444 | 2.1 | 常见名，东南大学RF合作关系可核，但无可确认归属本人的h主页。 |
| 16 | Ng Elaine | 12712 | 2.1 | MIT/UT Austin压电功放身份可核，仅有Google Scholar链接线索，未见可开页核对的h数值。 |
| 17 | Rui Cao | 12903 | 2.1 | researchr别名页混入277篇多位同名者成果，属合并/碎片且无h，故留空。 |
| 18 | Sajib Roy | 12933 | 2.1 | University of Arkansas SiC方向可核，但无本人h主页或h数值。 |
| 19 | Sean Brock | 12969 | 2.1 | ORCID仅1项DRDebug成果、无h，检索其余多为厨师同名者。 |
| 20 | Weisheng Zhao | 13318 | 2.1 | 各源数值冲突：会议简介称引用>30,000、H-index>90，Research.com学科D-index 74且混入2001年实时计算方向记录（合并嫌疑），exaly h63、另一源h75，无法定值。 |
| 21 | Xinjun Liu | 13427 | 2.1 | 与锚点CIM方向匹配者无h主页，检索到的Tsinghua Xin-Jun Liu为机械/机器人方向同名者。 |
| 23 | Zhiyong Zhu | 13712 | 2.1 | AD Scientific Index同名档为KAUST、北京师范大学教育学等方向且h显示为“-”，与LDO锚点不匹配且无h数值。 |
| 24 | Can Ding | 13781 | 2.0 | AD检索片段显h=34、引用3,499、142篇，但机构Macquarie University且代表作混入image dehazing与天线论文，疑似同名合并，开页亦未抽到h，故留空。 |
| 25 | Jingyue Shi | 13803 | 2.0 | 只检索到锚点论文及北京交通大学相关论文，未见带h-index的个人档案。 |
| 26 | Minh Tran | 13807 | 2.0 | 只检索到University of Arkansas的S3Former等论文，未见带h数值的个人档案。 |
| 27 | Okan Yurduseven | 13810 | 2.0 | Research.com档案机构Queen's University Belfast、方向与锚点一致，但开页全文未抽到h数值。 |
| 28 | Peng Jiang | 13813 | 2.0 | 东南大学cell-free massive MIMO锚点可确认，但未检索到带h数值的个人档案，且为常见名。 |
| 29 | Ruixing Ren | 13821 | 2.0 | 北京交通大学ISAC论文可确认，未见带h数值的个人档案。 |
| 30 | Shushan Wu | 13825 | 2.0 | University of Georgia统计方向及锚点论文可确认，未见带h数值的个人档案。 |
| 31 | Yu Qian | 13839 | 2.0 | 检索结果多为医学、材料等同名者，锚点论文未被有效检索到，无可核h档案。 |
| 32 | Zhi Ning Chen | 13845 | 2.0 | exaly显615篇、22,879引用、h=84且含锚点论文，但AES 2026简介称730+篇、34,000+引用、h-100，数值冲突，故留空。 |
| 33 | Zhiming Liu | 13846 | 2.0 | 南昌大学Fabry-Pérot天线论文可确认，未见带h数值的个人档案。 |
| 34 | Hao Ma | 13861 | 1.8 | 浙江大学dual-active-bridge等锚点论文可确认，但未检索到带h数值的个人档案，且同名者多。 |
| 35 | Hongbiao Zhang | 13864 | 1.8 | China Mobile Research Institute及锚点论文可确认，未见带h数值的个人档案。 |
| 36 | Huan Zhou | 13865 | 1.8 | 锚点论文见于dblp，但同时存在其他机构同名者，未见可确认带h数值的个人档案。 |
| 37 | Juan J. Rodriguez-Andina | 13868 | 1.8 | University of Vigo、170–180+篇论文可确认，但检索结果未给出h数值。 |
| 38 | Longxiang Yang | 13871 | 1.8 | ResearchGate显南京邮电大学、234篇、3,023引用，但未显示h-index数值。 |
| 39 | Qixing Wang | 13877 | 1.8 | China Mobile Research Institute及cell-free ISAC论文可确认，未见带h数值的个人档案。 |
| 40 | Siying Lv | 13883 | 1.8 | China Mobile Research Institute及cell-free ISAC论文可确认，未见带h数值的个人档案。 |
| 41 | Xinsheng Zhao | 13892 | 1.8 | 东南大学D-MIMO锚点可确认，但ScienceDirect同名档为Chinese Academy of Forestry，未见可确认的h数值。 |
| 42 | Aaron Radomski | 13900 | 1.5 | 只检索到MKS Instruments的RF power论文与专利，未见带h数值的个人档案。 |
| 43 | Aireen Amir Jalal | 13916 | 1.5 | University of Arkansas研究生助理及ORCID记录可确认，未见带h数值的个人档案。 |
| 44 | Alessandro Biondi | 13924 | 1.5 | Scuola Superiore Sant'Anna及锚点论文可确认，但Scopus/ScienceDirect检索结果未给出h数值。 |
| 45 | Anas Al Bastami | 13939 | 1.5 | exaly档案显h=6，但混入Gross-Pitaevskii方程等疑似他人作品，存在作者合并，不能采用。 |
| 46 | Andrea Stratta | 13947 | 1.5 | WBG电流传感器与SiC gate driver方向与锚点一致，但未找到本人h数值。 |
| 47 | Asif Imran Emon | 13964 | 1.5 | Stony Brook功率电子、SiC/GaN方向可确认，公开摘要只有63 publications、1,237 citations，未显示h，不能推算。 |
| 48 | Asma Mahar | 13965 | 1.5 | University of Arkansas Hall/混合电流传感器方向与锚点一致，但未找到本人h数值。 |
| 49 | C. Jung-Kubiak | 14011 | 1.5 | 全名Cecile Jung-Kubiak，JPL、硅微加工与THz阵列方向匹配，但未找到可见h数值。 |
| 50 | Chenxi Zhang | 14048 | 1.5 | ORCID显East China Jiaotong University、Works 2且含锚点论文，但该常见名未找到与锚点作者绑定的h数值。 |
| 51 | Colin Shaw | 14084 | 1.5 | 锚点作者属University of Arkansas Power Group，检索到的h=22、h=5分别属地球科学、考古/人类学同名者，机构与方向不匹配。 |
| 52 | Cyril Koenig | 14088 | 1.5 | ETH Zurich/PULP、heterogeneous SoC与RISC-V方向匹配，但未找到本人h数值。 |
| 53 | David Huitink | 14101 | 1.5 | University of Arkansas封装、热与可靠性及SiC propulsion drive工作可确认，但未找到本人h数值。 |
| 54 | Delbert A. Green | 14114 | 1.5 | University of Michigan生态与进化生物学背景并参与锚点计时论文，公开作品页未给h，其他结果为无关作者。 |
| 55 | Fajin Hu | 14172 | 1.5 | mmWave、cell-free、urban vehicle network方向与锚点一致，但未找到本人h数值。 |
| 56 | Fernando Maia de Oliveira | 14187 | 1.5 | University of Arkansas GaN Hall sensor方向可确认，检索到的h=13、h=11属其他同名/近名作者，不能归于本人。 |
| 57 | Gernot Heiser | 14210 | 1.5 | UNSW、操作系统/seL4方向匹配，但来源出现h=62与h=61冲突，且exaly/HUF碎片混入疑似他人作品，故留空。 |
| 58 | Grace Cassidy | 14215 | 1.5 | 曾为MIT Power Electronics Research Group学生并研究功率生成系统，但未找到本人h数值。 |
| 59 | Guo Li | 14224 | 1.5 | 极常见名，未找到能与锚点LDO论文作者唯一绑定且显示h的档案。 |
| 60 | Hanwen Li | 14247 | 1.5 | 未找到与Shuffle-CIM作者明确绑定并显示h的档案，同名结果混杂语言模型、光子学等方向。 |
| 61 | Hao Yue | 14251 | 1.5 | 存在Yue Hao/Hao Yue姓名顺序与身份歧义，无法确认宽禁带半导体教授档案与锚点SiC MOSFET论文作者为同一人。 |
| 62 | Haoyu Quan | 14260 | 1.5 | 开页alphaXiv显11 papers、223 citations、h=6且机构方向匹配，但独立换词复核检索仍显214 citations、h=5，数值冲突，故留空。 |
| 63 | Hengrui Guo | 14271 | 1.5 | 锚点作者属University of Chinese Academy of Sciences, Hangzhou Institute for Advanced Study，其他同名结果涉及电池材料、中医康复等，未找到锚点作者h。 |
| 64 | Hualin Wu | 14296 | 1.5 | 锚点作者为Terapines Technology的RISC-V/GPGPU研究者，检索到的h=15属Guangdong University of Technology材料科学同名者，不匹配。 |
| 65 | Huixin Lin | 14306 | 1.5 | 与Pengcheng Zhu等合作研究mmWave channel estimation可确认，其他同名档案涉及植物生物学、生物信息学、神经科学，未找到锚点作者h。 |
| 66 | J. Bueno | 14322 | 1.5 | 全名Juan Bueno，TU Delft Terahertz Sensing、SRON与THz lens/MKID方向匹配，但未找到本人h数值。 |
| 67 | James L. Kirtley | 14333 | 1.5 | alphaXiv检索摘要显h=63，但开页仅Papers 386且无Metrics/h，Research.com开页亦抽不到h数值，故留空。 |
| 68 | Jay Johnson | 14341 | 1.5 | Sandia机构与智能逆变器方向匹配，但未检到带h数值的本人档案，常见名无法以同名档案替代。 |
| 69 | Jia Li | 14354 | 1.5 | 常见名，检索仅见DAB调制相关论文，未找到能与锚点确证同一人的h档案。 |
| 70 | Jiabao Kou | 14358 | 1.5 | 锚点论文确认哈工大作者身份，但未检到带h数值的个人档案。 |
| 71 | Jiahui Liu | 14361 | 1.5 | 未检到NS-Engine锚点对应的h档案，检索结果多为同名其他领域作者。 |
| 72 | Jianing Wang | 14378 | 1.5 | 检索见PCB热管理同名论文，未能确证与Peltier锚点同一人且无h数值。 |
| 73 | Jiexin Zhang | 14391 | 1.5 | 东南大学cell-free massive MIMO方向匹配，但未检到带h数值的个人档案。 |
| 74 | Ky Luu | 14494 | 1.5 | MKS Instruments的RF功率方向匹配，但仅见论文/专利，无h档案。 |
| 75 | Lifeng Wang | 14527 | 1.5 | 复旦THz/cell-free方向匹配，但常见名且未检到可确证本人的h数值。 |
| 76 | Mahantesh Halappanavar | 14562 | 1.5 | AD Scientific Index摘要显h=31，但开页仅4行、抽不到h/引用数值，故留空。 |
| 77 | Maicol Ciani | 14564 | 1.5 | 博洛尼亚大学异构SoC作者身份确认，但未检到带h数值的档案。 |
| 78 | Marco Liserre | 14570 | 1.5 | 唯一显h的NobleBlocks仅38篇/h=23，与ResearchGate 937篇、55,840引用的完整记录严重冲突，属碎片档案，故留空。 |
| 79 | Md Majharul Islam | 14599 | 1.5 | 阿肯色大学Ga2O3建模方向匹配，但未检到带h数值的个人档案。 |
| 80 | Mimi Liu | 14614 | 1.5 | 仅见exaly以“Mi Liu”计1篇/h=1的碎片记录，姓名与篇数均不完整且过时，故留空。 |
| 81 | Ming Zhu | 14622 | 1.5 | 常见名，检索结果为Salesforce等同名作者，未找到RISC-V锚点对应的h档案。 |
| 82 | Mohammad Dehan Rahman | 14636 | 1.5 | 阿肯色大学博士生、Ga2O3/SiC方向匹配，但未检到带h数值的档案。 |
| 84 | N. Llombart | 14655 | 1.5 | 确认为TU Delft的Nuria Llombart，但Research.com开页抽不到h数值，其他来源仅给篇数/引用，故留空。 |
| 85 | Nathan Laubeuf | 14663 | 1.5 | alphaXiv开页确认imec/AiMC方向与Papers 15，但页内无Metrics/h，故留空。 |
| 86 | Ningchao Lin | 14674 | 1.5 | MACSen共同作者身份可见，但未检到带h数值的个人档案。 |
| 87 | Pedram Chavoshipour Heris | 14702 | 1.5 | 三端口DC-DC方向匹配，但未检到带h数值的个人档案。 |
| 88 | Pedro L. Acosta | 14703 | 1.5 | MIT锚点论文作者身份确认，但未检到带h数值的个人档案。 |
| 89 | Peiyan Dong | 14707 | 1.5 | 检得Northeastern/MIT方向软硬件协同设计作者及锚点相关背景，但无可见h数值的作者页，且另有微生物方向同名记录。 |
| 90 | Peng Sun | 14711 | 1.5 | 检得h=83、h=70等不同Peng Sun画像，均未与LTCC Rogowski线圈锚点论文匹配，且数值冲突。 |
| 91 | Pengju Sun | 14715 | 1.5 | 检得重庆大学电力电子作者及Scopus画像，但检索结果未显示h数值，另有多个同名作者。 |
| 92 | Qian Lv | 14736 | 1.5 | 已确认东南大学massive MIMO作者身份，但未检得带h数值的可核对作者页。 |
| 93 | Qingji Jiang | 14744 | 1.5 | 检得东南大学ISAC/无线感知研究生作者记录，但无带h数值的作者页。 |
| 94 | Qingyu Chen | 14748 | 1.5 | 锚点为天津工业大学作者的2026年ORB/SLAM论文，未检得该作者的h数值，且姓名常见。 |
| 95 | Seerin Ahmad | 14832 | 1.5 | 已确认Texas A&M University–Kingsville智能逆变器作者身份，但无带h数值的作者页。 |
| 96 | Thomas Gisler | 14949 | 1.5 | 仅检得锚点IEEE论文及相关传感器文献，未检得作者h数值。 |
| 97 | Théo Dupuis | 14952 | 1.5 | 已确认Polytechnique Montréal的Quark/RISC-V作者身份，但无带h数值的作者页。 |
| 98 | Vladimir Kozitsky | 14991 | 1.5 | 检得MKS Instruments的RF功率作者记录，但无h数值，且检索混入近似姓名。 |
| 99 | Wei Liu | 14999 | 1.5 | 检索明确显示同名消歧页，并出现h=21、h=3等不同Wei Liu画像，无法与RISC-V GPGPU锚点唯一匹配。 |
| 100 | Wesley G. Schwartz | 15023 | 1.5 | 已确认University of Arkansas SiC推进驱动作者身份，但无带h数值的作者页。 |
| 101 | Xiaoyun Hou | 15053 | 1.5 | 已确认南京邮电大学高移动MIMO作者身份，但未检得带h数值的作者页。 |
| 102 | Xiong Du | 15071 | 1.5 | 已确认重庆大学电力电子作者身份，但公开检索未显示可开页核对的h数值。 |
| 103 | Xiongfei Wang | 15072 | 1.5 | exaly页开页显577篇、30,999引用、h=86且含锚点论文，但同页混入神经学论文，属合并画像，另有较旧h=85快照，故留空。 |
| 104 | Xiulong Wu | 15075 | 1.5 | 已确认安徽大学集成电路作者身份，但未检得带h数值的作者页。 |
| 105 | Xuhao Jiang | 15086 | 1.5 | 检索未检得与57–71 GHz可变增益功放锚点匹配且带h数值的作者页。 |
| 106 | Xunzhao Yin | 15088 | 1.5 | 已确认浙江大学存算/传感器作者身份，但未检得带h数值的作者页。 |
| 107 | Yiexian Tay | 15123 | 1.5 | 已确认清华大学Shuffle-CIM作者身份，但无带h数值的作者页。 |
| 108 | Yiming Liu | 15136 | 1.5 | 已确认北京理工大学Shuffle-CIM作者身份，但姓名常见且无可唯一匹配的h数值。 |
| 109 | Ying Fu | 15137 | 1.5 | 已确认北京理工大学Shuffle-CIM作者身份，但姓名常见且无可唯一匹配的h数值。 |
| 110 | Yoann Pascal | 15147 | 1.5 | 已确认Kiel University/Fraunhofer ISIT电力电子作者身份，但未检得带h数值的作者页。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立换词检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据，粗筛亦无增益。

## 自检

- 填 2 + 留空 108 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand71.csv` 2 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand71.csv` 与 `docs/hindex-expand71.md` 两文件，未改既有文件，未 build/commit/push。
