# h-index Expand70（2027-01-02）

基线 HEAD `f21383b`（Expand69 已并入）。口径沿用 `docs/hindex-expand69.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；打开页抽不到 h 数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立换词检索复核同值，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand69 并入后 persons 24,850、图内已有 `h_index` 3,142 人；按同一排除口径复算未尝试且无 h 池 3,400 人（有 score 296 人、score 空 3,104 人；历批留空已尝试名 18,183 个）。本轮候选 110 人全部为有 score 者（按 `weighted.score` 降序、同分姓名升序，最高 Pengyu Lai 37.5、战力第 873 名，含 Top1000 共 1 人；最低 H. O. H. Churchill 2.1、战力第 11,930 名）。本批后余池 3,290 人（有 score 186 人、score 空 3,104 人）。

## 结果总览

- 候选 110 人全部主检索完成（五子批检索合计 203 次、打开来源页核对 24 次；汇总复查检索 10 次），限流未检索 0 人，全程未遇 429。
- **最终填上 10 人，留空 100 人，填充率 10/110=9.1%**（上轮 3/110=2.7%）。汇总复查 10 人全部同值再现、无剔除（个别档案篇数/引用快照略有差异，h 同值）。
- 基线 graph persons 24,850，图内已有 `h_index` 3,142 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand70.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 457/1000（45.7%）；本批 Top1000 候选 1 人（Pengyu Lai 第 873 名）已填上，并入后 458/1000（45.8%），Top1000 增量 +1，距 80% 判据还差 342 人。
- 来源分布（10 条）：exaly 4、Arkansas Research Expertise 3、alphaXiv 2、Bohrium 1。
- 输出 `data/hindex_expand70.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，10 行）。

## 填上 10 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 1 | Pengyu Lai | 9 | Arkansas Research Expertise | caution: Arkansas Research Expertise Database (OpenAlex) 33 publications, 262 citations, h-index 9; anchor match: University of Arkansas SiC high-temperature, selected publications include SiC LDMOS, SiC CMOS design optimizations and SiC low-voltage MOSFET characterization; independent re-search with institution/publication/citation terms returned same 33/262/h9 (a different Shanghai Jiao Tong Pengyu Lai h2 profile was excluded by anchor)。汇总复查再现h=9。 |
| 2 | Yuqi Wei | 31 | exaly | caution: Exaly 187 publications, 3713 citations, h-index 31; anchor match: LLC/power-electronics list includes A Complete Step-by-Step Optimal Design for LLC Resonant Converter, An LLC Converter With Multiple Operation Modes, Self-Tuning Multiport Resonant DC/DC Converter and Transformer Secondary Voltage Based Resonant Frequency Tracking, consistent with Xi'an Jiaotong University LLC profile; independent re-search with institution/LLC/citation terms returned same 187/3713/h31。汇总复查再现h=31。 |
| 8 | Satish Shetty | 9 | Arkansas Research Expertise | caution: Arkansas Research Expertise Database (OpenAlex) 36 publications, 335 citations, h-index 9; anchor match: University of Arkansas III-nitride AlN/GaN Hall sensors, selected publications include Temperature/Sensitivity/Frequency Response of AlN/GaN Micro-Hall Sensor, A DC to 25 MHz Current Sensing Interface and Sensitivity of Micro-AlN/GaN/AlN Quantum Well Hall Sensors; independent re-search returned same 36/335/h9 and AD Scientific Index Arkansas profile also h9/338 citations。汇总复查再现h=9。 |
| 56 | Wensheng Song | 36 | exaly | caution: exaly档案182篇/4,135引用/h=36；开页含锚点论文A Switching Oscillation Suppression Method With Clamping Function and Quantitative Design for SiC MOSFETs及GaN器件振荡论文，SiC/GaN开关振荡方向一致；独立换词复核同为182篇/4,135引用/h=36。汇总复查再现h=36。 |
| 57 | Gregory J. Salamo | 61 | exaly | caution: exaly档案801篇/19,435引用/h=61；开页含锚点论文Sensitivity of Novel Micro-AlN/GaN/AlN Quantum Well Hall Sensors与A DC to 25 MHz Current Sensing Interface for Hall-Effect Sensor，AlN/GaN Hall传感器方向一致；独立换词复核同为801篇/19,435引用/h=61。汇总复查再现h=61。 |
| 66 | MohammadHossein AskariHemmat | 8 | Bohrium | caution: Bohrium档案Polytechnique Montréal、18篇/144引用/h=8；开页含锚点论文Quark: An Integer RISC-V Vector Processor for Sub-Byte Quantized DNN Inference，RISC-V向量处理器方向一致；独立换词复核同为18篇/144引用/h=8；页面抓取于2026-12-07，数值可能滞后。汇总复查再现h=8。 |
| 84 | Luxi Yang | 42 | exaly | caution: exaly档案464篇/7102引用/h-index 42；锚点匹配：档案含候选样本Deep Reinforcement Learning Approach for Joint Trajectory Design in Multi-UAV IoT Networks及massive MIMO/NOMA等东南大学无线通信代表作；独立换词复核检索同得464/7102/42。汇总复查再现h=42。 |
| 91 | Han-Sok Suh | 6 | alphaXiv | caution: alphaXiv开页Papers 14、228 Citations、h-index 6、i10 5；锚点DATE 2023 FPGA加速GCN论文作者为ASU/Cornell Seo组Han-Sok Suh，页内Cornell affiliation与FPGA/ML加速器及GNN加速方向一致；换词复核检索同为h=6（摘要引用230）。汇总复查再现h=6。 |
| 96 | Taesic Kim | 33 | alphaXiv | caution: alphaXiv开页Papers 129、4,229 Citations、h-index 33、i10 73；页内列锚点论文An overview of cyber-resilient smart inverters（2023，109引用），University of Missouri副教授、cyber-physical power方向一致；换词复核检索同为h=33，另一旧聚合页h=27为过时口径未采用。汇总复查再现h=33。 |
| 110 | H. O. H. Churchill | 28 | Arkansas Research Expertise | caution: Arkansas Research Expertise开页Publications 118、Citations 6,359、h-index 28；University of Arkansas物理系/Institute for Nanoscience and Engineering与锚点AlN/GaN微霍尔传感器论文单位一致，二维量子材料/传感器件方向匹配；换词复核检索同为h=28、118篇、6,359引用。汇总复查再现h=28。 |

## 留空

以下 100 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定、打开页抽不到数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 3 | Erxiang Ren | 2061 | 19.5 | 近传感器存内计算方向仅见论文与合作者页面，未见可核对的本人h-index档案。 |
| 4 | Quanming Luo | 2436 | 17.0 | LLC与SiC/GaN开关振荡抑制方向未见含h值的本人档案，打开的榜单页抽不到h。 |
| 5 | Zhong Chen | 2700 | 15.3 | SiC CMOS高温器件方向身份可锚定阿肯色/港理工，但常见名下未见可核对的本人h值。 |
| 6 | Li Luo | 3152 | 13.2 | 智能视觉传感器方向为常见名，检索结果多为同名或无关传感工作，无可锚定h档案。 |
| 7 | Dehao Zhao | 3468 | 12.0 | SIW非互易滤波方向仅见一篇机构不符的Scopus h6片段，无法确认是本人故留空。 |
| 9 | Han Xu | 3985 | 10.1 | CMOS图像传感器senputing方向为常见名，未见可与锚点论文绑定的h档案。 |
| 10 | Chun-Chieh Lu | 4049 | 10.0 | 氧化物半导体FeFET方向未见本人h档案，检索命中多为同名或无关铁电工作。 |
| 11 | Liyang Du | 4157 | 10.0 | SiC MOSFET数字有源栅驱动与电流传感方向仅见论文/学位论文，未见h档案。 |
| 12 | Yufei Li | 4285 | 10.0 | 混合多电平变换器模型预测控制方向身份可锚定但常见名下未见可核对h值。 |
| 13 | Cheng Qu | 4351 | 9.6 | 近传感器存内计算方向未见本人h档案，检索多为同名或无关结果。 |
| 14 | Xinze Li | 4645 | 9.0 | 电力电子AI与双有源桥方向的h命中均为同名NLP/蛋白设计作者，无锚定档案。 |
| 15 | Sudharsan Chinnaiyan | 4872 | 8.4 | 高温SiC功率模块与LTCC传感方向仅见论文/ORCID，未见含h值的档案。 |
| 16 | Lijian Ding | 5026 | 8.0 | 合肥工大LLC/SiC并联方向的h25档案实为宁波大学海洋药物同名者，故留空。 |
| 17 | Maimaiti Nazhamaiti | 5073 | 7.9 | 自供能智能视觉系统方向仅见论文记录，未见本人h-index档案。 |
| 18 | Rayna Alizadeh | 5194 | 7.5 | 双面冷却SiC功率模块方向未见含h值的本人档案。 |
| 19 | Riya Paul | 5224 | 7.4 | SiC功率模块与Hall传感接口方向未见可锚定的本人h档案。 |
| 20 | Aolin You | 5447 | 7.0 | 近传感器存内计算去噪方向仅见论文记录，未见本人h-index档案。 |
| 21 | Daniel Zheng Fang | 5504 | 7.0 | Shuffle-CIM存内计算方向仅见论文与ORCID，未见含h值的档案。 |
| 22 | Yuhao Liu | 5960 | 7.0 | AM-CIM关键词识别方向为常见名，h命中均为同名作者，无锚定档案。 |
| 23 | Chris Farnell | 6117 | 6.5 | 锚点为SiC推进驱动/智能逆变器方向，未见与本人一致且可见h数值的来源页，故留空。 |
| 24 | Haijin Su | 6131 | 6.5 | 锚点为红外智能视觉方向，exaly页打开后抽不到h数值，故留空。 |
| 25 | Md Maksudul Hossain | 6149 | 6.5 | 锚点为Ga2O3/SiC紧凑建模方向，未见可见h数值的本人来源页，故留空。 |
| 26 | Shuang Zhao | 6170 | 6.5 | 锚点为SiC MOSFET并联/有源栅驱动方向，常见名且未见可见h数值，故留空。 |
| 27 | Xia Du | 6182 | 6.5 | 锚点为SiC Rogowski电流传感器方向，常见名且未见可见h数值，故留空。 |
| 28 | Xiaoling Li | 6183 | 6.5 | 锚点为10kV SiC功率模块方向，常见名且未见可见h数值，故留空。 |
| 29 | Tong Wang | 6506 | 6.0 | 锚点为Shuffle-CIM存内计算方向，常见名同名消歧页显示多位同名者，故留空。 |
| 30 | Ziwei Li | 6580 | 6.0 | 锚点为超低功耗CMOS图像传感器方向，常见名且未见可见h数值，故留空。 |
| 31 | Yuxiang Chen | 6790 | 5.5 | 锚点为SiC Rogowski电流传感器方向，常见名且未见可见h数值，故留空。 |
| 32 | Zheyu Liu | 6812 | 5.4 | 锚点为近传感器智能视觉方向，检索到的h为台大同名者而非清华锚点本人，故留空。 |
| 33 | Ayesha Hassan | 6838 | 5.1 | 锚点为AlN/GaN霍尔传感器方向，未见可见h数值的本人来源页，故留空。 |
| 34 | Jinan Zhang | 6976 | 5.1 | 锚点为并网逆变器传感器数据攻击检测方向，未见可见h数值，故留空。 |
| 35 | Abu Shahir Md Khalid Hasan | 7248 | 5.0 | 锚点为Ga2O3 MOSFET紧凑建模方向，打开的exaly院系页仅有篇数/引用无h列，故留空。 |
| 36 | Arman Ur Rashid | 7282 | 5.0 | 锚点为SiC功率MOSFET紧凑建模方向，未见可见h数值的本人来源页，故留空。 |
| 37 | BoHyun Ahn | 7293 | 5.0 | 锚点为网络韧性智能逆变器方向，未见可见h数值的本人来源页，故留空。 |
| 38 | Di Mou | 7333 | 5.0 | 锚点为双有源桥变换器调制方向，打开alphaXiv页抽不到h数值，故留空。 |
| 39 | Fangyu Li | 7344 | 5.0 | 锚点为光伏数据完整性攻击方向，exaly档案210篇显系同名合并，故留空。 |
| 40 | Fei Diao | 7347 | 5.0 | 锚点为混合多电平变换器模型预测控制方向，未见可见h数值，故留空。 |
| 41 | Haodong Yang | 7382 | 5.0 | 锚点为SiC MOSFET有源栅驱动方向，常见名且未见可见h数值，故留空。 |
| 42 | Helong Li | 7393 | 5.0 | 锚点为SiC MOSFET并联方向，仅见篇数/引用未见可见h数值，故留空。 |
| 43 | M. Alonso-delPino | 7515 | 5.0 | 锚点为THz硅透镜天线方向，exaly h=14与alphaXiv h=20两源冲突，故留空。 |
| 44 | Sourojit K. Mazumder | 7661 | 5.0 | 锚点为VOC逆变器噪声注入方向，未见可见h数值的本人来源页，故留空。 |
| 45 | Thiago Pereira | 7673 | 5.0 | 多端口谐振DC/DC变换器方向的本人ResearchGate档案已开页核对（68篇/631引用），但页面未抽到h-index，其余同名档案方向不符，故留空。 |
| 46 | Xiaopeng Diao | 7726 | 5.0 | LDO模拟电源管理方向仅找到本人论文与合作者档案，未找到显示h的本人档案，且有医学同名干扰，故留空。 |
| 47 | Xiaozhou Wang | 7728 | 5.0 | 高频LLC谐振DC/DC方向可定位，但同名人物众多（统计、医学等）且未找到本人h档案，故留空。 |
| 48 | Yu-Chuan Shih | 7785 | 5.0 | TSMC铁电FET存储器方向未找到本人h，且存在材料阻变存储等同名或跨阶段记录存疑，故留空。 |
| 49 | Zhongjing Wang | 7826 | 5.0 | University of Arkansas SiC三相T型逆变器母排方向可确认，但无本人h，同名档案为水文冰冻圈方向错配，故留空。 |
| 50 | Fanfan Lin | 7920 | 4.5 | AI for Power Electronics与NeurPecs双有源桥建模方向明确，但仅找到论文与合作者档案，无可见h，故留空。 |
| 51 | Xinghua Yang | 8013 | 4.5 | 近传感器神经网络与存内计算方向同名严重（光纤传感、环境、医学、粒子物理等），无锚点一致的h来源，故留空。 |
| 52 | Zahra Saadatizadeh | 8023 | 4.5 | 三端口DC-DC变换器方向档案匹配（63篇/1,103引用），但未找到可抽取的h数值，故留空。 |
| 53 | Zhiqing Wang | 8029 | 4.5 | LLC谐振变换器与双有源桥方向可定位，但同名众多且无本人h档案，故留空。 |
| 54 | Jianping Xu | 8360 | 4.0 | Southwest Jiaotong University SiC/GaN开关振荡抑制方向虽匹配，但h来源冲突（30与31并存，另有406篇合并档案h=64），故留空。 |
| 55 | Mateo D. Roig Greidanus | 8367 | 4.0 | 并网逆变器传感器数据欺骗检测方向明确（ORCID 28项作品），但未找到显示h的档案，故留空。 |
| 58 | Affan Abbasi | 8451 | 3.6 | SiC低压n/p沟道MOSFET高温表征与SiC SCR ESD方向exaly清单开页显示15篇/186引用/h=8且锚点论文齐全，但两次独立换词复核均未再现同值h且另有碎片化记录（4篇/90引用），故留空。 |
| 59 | Xiuhua Xie | 8633 | 3.6 | LDO稳压器方向仅找到合作者档案，无本人h，且有光电材料同名干扰，故留空。 |
| 60 | Xiaotao Jia | 9155 | 3.5 | 近传感器存内计算与AM-CIM方向的Beihang University档案已开页核对（41篇），但页面无h数值，故留空。 |
| 61 | Asif Faruque | 9360 | 3.0 | University of Arkansas SiC MOSFET表征与高温栅驱动方向明确，但仅找到ORCID与博士论文记录，无可见h，故留空。 |
| 62 | Chih-Hung Nien | 9488 | 3.0 | TSMC铁电FET与HfZrO2铁电存储方向机构与论文均可确认，但未找到显示h的本人档案，故留空。 |
| 63 | David Gonzalez | 9548 | 3.0 | University of Arkansas高温光耦栅驱动隔离方向本人记录很少且无h，检索到的h档案为无线通信同名错配，故留空。 |
| 64 | Huai-Ying Huang | 9759 | 3.0 | TSMC铁电FET/FeRAM方向可由专利与论文定位，但无可见h且兽医病毒等同名干扰明显，故留空。 |
| 65 | Jin Ye | 9883 | 3.0 | University of Georgia电力电子网络物理安全与并网逆变器传感器攻击方向明确，但无本人h，h=2档案为南京大学神经符号AI同名错配，故留空。 |
| 67 | Pei-Jean Liao | 10279 | 3.0 | 锚点为TSMC铁电FET存储方向，公开检索只见论文与会议任职、无可见h数值档案，故留空。 |
| 68 | Qin Li | 10316 | 3.0 | 锚点为ASP-DAC存储墙/网络压缩方向，同名众多且无与锚点一致的h数值档案，故留空。 |
| 69 | Vincent Duen-Huei Hou | 10641 | 3.0 | 锚点为TSMC铁电FET/氧化物半导体方向，检索只见论文记录、无可见h数值，故留空。 |
| 70 | Wen-Ling Lu | 10673 | 3.0 | 锚点为TSMC铁电FET存储方向，检索只见专利与论文线索、无可见h数值档案，故留空。 |
| 71 | Wenzhan Song | 10684 | 3.0 | 锚点为UGA智能电网传感器安全方向，Research.com开页抽不到h且exaly仅7篇碎片与RG151篇冲突，故留空。 |
| 72 | Xiaoqing Song | 10717 | 3.0 | 锚点为阿肯色大学Ga2O3/SiC功率模块方向，可见h档案属同名城市研究者且本人无可见h，故留空。 |
| 73 | Ya-Yun Cheng | 10740 | 3.0 | 锚点为TSMC铁电FET存储方向，检索多为同名医学等记录且无一致h数值，故留空。 |
| 74 | Yi-Ching Liu | 10767 | 3.0 | 锚点为TSMC铁电FET存储方向，检索多为同名医学等记录且无一致h数值，故留空。 |
| 75 | Yonghua Li | 10801 | 3.0 | 锚点为存算一体Shuffle-CIM方向，同名众多且无与锚点一致的h数值档案，故留空。 |
| 76 | Yu-Chien Chiu | 10831 | 3.0 | 锚点为铁电存储器/TSMC方向，检索只见论文与专利记录、无可见h数值，故留空。 |
| 77 | Yu-Kai Chang | 10834 | 3.0 | 锚点为TSMC铁电FET方向，可见h档案属同名运动心理学研究者且本人无可见h，故留空。 |
| 78 | Yu-Ming Hsiang | 10837 | 3.0 | 锚点为TSMC铁电FET存储方向，检索无一致的h数值档案，故留空。 |
| 79 | Yuriy I. Mazur | 10870 | 3.0 | 锚点为阿肯色大学AlN/GaN霍尔传感器方向，检索只见论文与自动生成作品页、无可见h数值，故留空。 |
| 80 | Zhilin Tan | 10912 | 3.0 | 锚点为清华可见-红外视觉处理芯片方向，检索只见该会议论文、无h数值档案，故留空。 |
| 81 | Ziqi Liu | 10932 | 3.0 | 锚点为PLL啁啾雷达通信收发机方向，同名存疑且无与锚点一致的h数值，故留空。 |
| 82 | Ziyang Zhang | 10935 | 3.0 | 锚点为东南大学可扩展cell-free RAN/uRLLC方向，检索只见论文记录、无可见h数值，故留空。 |
| 83 | Feiyang Liu | 10952 | 2.7 | 锚点为与Dongming Wang合作的cell-free massive MIMO方向，同名众多且无一致h数值档案，故留空。 |
| 85 | Xiangyang Wang | 10963 | 2.7 | 锚点为与Dongming Wang合作的cell-free RAN方向，可见h档案均为同名其他领域且数值冲突，故留空。 |
| 86 | Adam J. Pressel | 10973 | 2.5 | 锚点为宽范围开关模式功率放大器方向，检索无一致h数值档案，故留空。 |
| 87 | Alexander S. Jurkov | 10977 | 2.5 | 锚点为MIT系RF功率生成/多逆变器方向，唯一档案为2025-02过时镜像且所标h与引用表推算冲突，故留空。 |
| 88 | Anna Corbitt | 10983 | 2.5 | 锚点为阿肯色大学SiC混合电推进驱动方向，检索只见该论文与获奖报道、无h数值档案，故留空。 |
| 89 | Daniel Zhou | 11009 | 2.5 | 锚点为Princeton功率电子串联电容Buck变换器方向，身份可确认但公开检索未见可见h数值，故留空。 |
| 90 | David M. Otten | 11011 | 2.5 | 锚点为MIT高速电机驱动逆变器方向，公开检索只见论文与专利记录、未见可见h数值，故留空。 |
| 92 | Hui Cao | 11056 | 2.5 | 常见名，锚点为功率变换高频采样方向，检索结果多为同名其他领域且未匹配到带h的本人档案，故留空。 |
| 93 | Moritz Schneider | 11139 | 2.5 | 锚点为ETH Zurich RISC-V微架构时序通道方向，alphaXiv页身份匹配但开页未抽到Metrics/h数值，按开页抽不到h留空。 |
| 94 | Ruya Song | 11173 | 2.5 | 锚点为功率半导体Peltier散热方向，公开检索未匹配到带可见h的本人档案，故留空。 |
| 95 | S. Bosma | 11174 | 2.5 | 锚点为TU Delft THz硅透镜天线方向（Sjoerd Bosma），公开检索只见论文列表、未见可见h数值，故留空。 |
| 97 | Tianyu Liu | 11210 | 2.5 | 常见名，锚点为Shuffle-CIM存内计算方向，公开检索未匹配到带可见h的本人档案且同名混杂，故留空。 |
| 98 | Yafeng Xu | 11243 | 2.5 | 锚点为SIW双频滤波环行器射频方向，公开检索未匹配到带可见h的本人档案，故留空。 |
| 99 | Yuheng Wu | 11266 | 2.5 | 锚点为University of Arkansas SiC T型逆变器母排方向，AD档案身份匹配但摘要h为占位符且开页未抽到h数值，故留空。 |
| 100 | Ziru Li | 11293 | 2.5 | 锚点为Duke MACSen感内处理方向，AD检索摘要虽示h=9但开页未抽到h数值，按开页抽不到h留空。 |
| 101 | Bin Sheng | 11297 | 2.4 | 锚点为Southeast University大规模MIMO方向，公开检索未见带可见h的本人档案且有同名干扰，故留空。 |
| 102 | Mengting Lou | 11331 | 2.4 | 锚点为无蜂窝大规模MIMO/6G覆盖方向，公开检索只见论文记录、未见可见h数值，故留空。 |
| 103 | Weiyi Zhang | 11346 | 2.4 | 常见名，锚点为HyperGS三维高斯渲染处理器方向，检索被同名HyperGS工作混杂且未匹配到带h档案，故留空。 |
| 104 | Zhihao Gu | 11359 | 2.4 | 锚点为无蜂窝CF-RAN/mmWave大规模MIMO方向，公开检索未匹配到带可见h的本人档案，故留空。 |
| 105 | Anand Lalwani | 11435 | 2.1 | 锚点为Stanford AlN/GaN微霍尔传感器方向，公开检索只见档案与论文、未见可见h数值，故留空。 |
| 106 | Antonio Aprile | 11471 | 2.1 | 锚点为2-A LDO模拟方向，公开检索未匹配到带可见h的本人档案，故留空。 |
| 107 | Arman Rashid | 11483 | 2.1 | 锚点为SiC SCR ESD保护器件方向，公开检索只见论文与学位论文、未见可见h数值，故留空。 |
| 108 | Dinesh Baral | 11752 | 2.1 | 锚点为University of Arkansas AlN/GaN微霍尔传感器方向，公开检索未见带可见h的本人档案，故留空。 |
| 109 | Guangcai Yuan | 11906 | 2.1 | 锚点为AM-CIM近传感器存内计算关键词识别方向，公开检索只见论文页、未见可见h数值，故留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立换词检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据，粗筛亦无增益。

## 自检

- 填 10 + 留空 100 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand70.csv` 10 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand70.csv` 与 `docs/hindex-expand70.md` 两文件，未改既有文件，未 build/commit/push。
