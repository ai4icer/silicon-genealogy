# h-index Expand68（2027-01-02）

基线 HEAD `6704f4a`（Expand67 已并入）。口径沿用 `docs/hindex-expand67.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand67 并入后 persons 24,249、图内已有 `h_index` 3,132 人；按同一排除口径复算未尝试且无 h 池 3,021 人（有 score 79 人、score 空 2,942 人；历批留空已尝试名 17,972 个）。Expand67 论文/师承入图新增学者，故有 score 池再现 79 人，本轮候选 110 人 = 有 score 79 人（按 `weighted.score` 降序、同分姓名升序，最高 Mahipal Dargupally 19.2、战力第 2,067 名，含 Top1000 共 0 人）+ score 空 31 人（图内无论文的师承端点，按论文数降序、同数姓名升序，锚点为导师/学生关系与 bio 学位信息）。本批后余池 2,911 人（有 score 0 人、score 空 2,911 人）；下一轮候选将全部来自 score 空层（除非新论文入图再现有 score 者）。

## 结果总览

- 候选 110 人全部主检索完成（五子批主检索合计 146 次、二次复核检索 19 次；`browser.open` 打开核对 25 次；汇总复查检索 9 次、打开来源页 2 次），限流未检索 0 人，全程未遇 429。
- **最终填上 7 人，留空 103 人，填充率 7/110=6.4%**（上轮 10/110=9.1%）。汇总复查 7 人全部再现原值（5 人检索再现、2 人打开来源页核对再现）、无剔除。
- 基线 graph persons 24,249，图内已有 `h_index` 3,132 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand68.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 455/1000（45.5%）；本批 Top1000 候选 0 人（未尝试且无 h 池中已无 Top1000 学者，最高战力第 2,067 名），并入后仍 455/1000，Top1000 增量 0，距 80% 判据还差 345 人。
- 来源分布（7 条）：exaly 4、alphaxiv 2、Ben-Gurion University研究门户 1。
- 输出 `data/hindex_expand68.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，7 行）。

## 填上 7 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 3 | Dinesh Kushwaha | 6 | exaly | caution: exaly 档案 16 篇/105 引用/h-index 6（打开页表头 CITATIONS/ARTICLES 压扁排版，按文末「16 articles」与引用逐项相加 105 判断）；档案内含图内锚点 Multi-Bit Compute-In Memory Architecture Using a C-2C Ladder Network、An Energy-Efficient High CSNR XNOR and Accumulation Scheme for BNN、A 65nm Compute-in-Memory 7T SRAM Macro 与 SRAM-Based Hybrid Analog Compute-in-Memory Architecture，其余均为 SRAM 存内计算方向，与图内锚点一致；独立换词复核检索再次出现 16/105/h6 同值。汇总复查再现h=6。 |
| 9 | Nitanshu Chauhan | 10 | exaly | caution: exaly 档案 43 篇/262 引用/h-index 10（文档版 2027-01-02，快照 2026-12-18）；档案内含图内锚点 Impact of Random Spatial Fluctuation in Non-Uniform Crystalline Phases on the Device Variation of Ferroelectric FET（2021 EDL）、Negative-to-Positive Differential Resistance Transition in Ferroelectric FET（2022 TUFFC）与 Investigation of Trap-Induced Performance Degradation…in Negative Capacitance FDSOI FET（2021 TED），其余以负电容/铁电 FET 为主，与图内锚点一致；独立换词复核检索再次出现 43/262/h10 同值。汇总复查再现h=10。 |
| 11 | I. A. Papistas | 13 | alphaxiv | caution: alphaXiv 档案（Ioannis A. Papistas）30 篇/引用 817（摘要 805）/h=13/i10=16，现为 axelera.ai R&D 工程师；打开页简介载明其研究 22 nm analog matrix-vector multiplier for neural-network acceleration 并合著 DIANA 混合数字-模拟神经网络 SoC，与图内锚点 2021 CICC 的 22 nm in-Memory Analog Matrix-Vector-Multiplier（imec）一致；独立换词复核检索同值 h=13 再现。汇总复查再现h=13。 |
| 12 | Lalit Mohan Dani | 4 | exaly | caution: exaly 档案 8 篇/27 引用/h-index 4（文档版 2027-01-02，快照 2026-12-18）；档案内含图内锚点 An Efficient and Accurate Variation-Aware Design Methodology for Near-Threshold MOS-Varactor-Based VCO Architectures（2021 TCAD），其余为近阈值 MOS 变容管 VCO/环形振荡器方向，与图内锚点一致；独立换词复核检索再次出现 8/27/h4 同值。汇总复查打开来源页再现h=4。 |
| 22 | Nayakanti Sai Shabarish | 2 | exaly | caution: exaly 档案打开页 3 篇/15 引用/h-index 2（文档版 2027-01-02，快照 2026-12-18；检索摘要为旧快照 2 篇/13 引用，h 同值）；档案内含图内两篇锚点论文 Switching Activity Factor-Based ECSM Characterization (SAFE)（2024 TCAD）与 Aging-Aware Timing Model of CMOS Inverter（2023 TCAD），与图内锚点一致；独立换词复核检索同值 h=2 再现。汇总复查打开来源页再现h=2。 |
| 53 | Nir Shlezinger | 51 | Ben-Gurion University研究门户 | caution: Ben-Gurion University研究门户档案篇数未载（逐年research output 2014–2026）/11,346引用/h-index 51；打开页载明School of Electrical and Computer Engineering副教授，与锚点2023年A-SSCC低功耗波束成形MIMO接收机论文作者身份及通信/信号处理方向一致，打开页未直接列出锚点题名；独立换词复核检索再次出现11,346引用/h=51同值。汇总复查再现h=51。 |
| 54 | S. Dasgupta | 34 | alphaxiv | caution: alphaXiv档案394篇/打开页4,895引用（摘要4,865）/h-index 34/i10=101，篇数口径偏高；档案载明IIT Roorkee电子与通信工程系、低功耗设计与纳米器件建模方向，锚点2021年TED负电容FDSOI FET论文作者S. Dasgupta即该系Sudeb Dasgupta（其发表列表含该锚点及同组FeFET工作），打开页未直接列出锚点题名，旧课程简介h=25为多年旧值不采；独立换词复核检索再次出现394篇/h=34同值。汇总复查再现h=34。 |

## 留空

以下 103 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定均留空。score 空者战力排名/score 记「—」。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Mahipal Dargupally | 2067 | 19.2 | 锚点为 IIT Roorkee 老化感知时序（SAFE）与电平转换器方向，两次检索仅见论文与机构信息、未见带 h 数值的本人档案，故留空。 |
| 2 | Khoirom Johnson Singh | 2317 | 17.2 | 锚点为 IIT Roorkee 铁电负电容器件方向（现 Dhanamanjuri University），ResearchGate 档案仅见 25 篇出版物、摘要无 h 数值，故留空。 |
| 4 | Zeynep Ece Kizilates | 2958 | 14.0 | 锚点为 Boston University ORBGRAND-AI/SOGRAND 译码器方向，未检索到带 h 数值的作者档案，故留空。 |
| 5 | Ken R. Duffy | 3297 | 12.3 | 锚点为 Northeastern University（原 Maynooth Hamilton Institute）ORBGRAND 方向，两次检索未见本人 h 数值（exaly 命中的 h71 属 Emmett Duffy 系他人），故留空。 |
| 6 | Muriel Medard | 3299 | 12.3 | 锚点为 MIT 网络编码/GRAND 方向，exaly 档案 653 篇/21,722 引用/h=63 且含 SOGRAND、ORBGRAND-AI、JSSC ORBGRAND 等锚点论文，但 AD Scientific Index 同页摘要给出 H-index 85，两源数值冲突，故留空。 |
| 7 | Alperen Yasar | 3327 | 12.1 | 锚点为 Boston University ORBGRAND 译码器方向，检索到的 h=11 属合作者 Arslan Riaz、非本人，本人无带 h 数值的档案，故留空。 |
| 8 | Kevin Galligan | 4306 | 9.5 | 锚点为 Maynooth Hamilton Institute ORBGRAND 乘积码译码方向，未检索到带 h 数值的作者档案，故留空。 |
| 10 | Neha Gupta | 5080 | 7.5 | 锚点为 IIT Roorkee 存内计算/电平转换器方向，姓名常见，researchr 别名页混入 113 条异质记录、另有 IIT Indore 同名 SRAM 学者，无可锚定本人的 h 档案，故留空。 |
| 13 | Shruti Mehrotra | 5916 | 6.7 | 锚点为铁电 FET 闪烁噪声紧凑模型与 NC-CFET 方向，两次检索未见本人 h 数值（检索到的 h=3 属合作者 Abhishek Kumar），故留空。 |
| 14 | Furkan Ercan | 6213 | 6.0 | 锚点为 Boston University/McGill GRAND 与极化码译码方向，alphaXiv 档案 39 篇但打开页抽不到 h 数值，换词检索亦无数值，故留空。 |
| 15 | Jonathan Ngo | 6267 | 6.0 | 锚点为 2023 ISSCC/2025 JSSC ORBGRAND 译码器合著者，姓名常见且检索未见可锚定本人的 h 档案，故留空。 |
| 16 | Michele Caselli | 6307 | 6.0 | 锚点为 University of Parma/imec 模拟存内计算 ci-SAR 与 IGZO DRAM 方向，AD Scientific Index 摘要见 h=10/282 引用/55 篇且机构为 Parma，但打开来源页抽不到数值，按口径留空。 |
| 17 | Wei An | 6389 | 6.0 | 锚点为 MIT（Muriel Medard 组）ORBGRAND 方向，姓名极常见且未见含锚点论文可消歧的 h 档案，故留空。 |
| 18 | Maxim Mattheeuws | 7374 | 5.0 | 锚点为 ETH Zurich FPGA 加速器内存干扰（DATE 2021）方向，两次检索未见带 h 数值的作者档案，故留空。 |
| 19 | Didac Gomez | 7752 | 4.5 | 锚点为 imec 多模态电化学传感器接口 IC（ISSCC 2023）方向，两次检索未见带 h 数值的作者档案，故留空。 |
| 20 | Ajoy Mandal | 7862 | 4.2 | 锚点为 Texas Instruments/IIT Roorkee 老化感知时序（SAFE）方向，检索仅见论文与专利、未见 h 数值，故留空。 |
| 21 | Akshaya Bali | 7864 | 4.2 | 锚点为 Boston University ORBGRAND-AI/SOGRAND 方向，检索到的 h=84 属 Akshaya Bhagavathula 系他人，本人无带 h 数值的档案，故留空。 |
| 23 | Venkatraman Ramakrishnan | 8086 | 4.2 | 锚点为 Onsemi 的老化感知静态时序分析（TCAD 2023/2024 两篇），检索结果被同名诺贝尔奖结构生物学家主导，本人无带 h 数值的锚定档案，故留空。 |
| 24 | M. Ehteshamuddin | 8767 | 3.5 | 锚点为 2024 年 TED 铁电晶体管闪烁噪声紧凑模型，exaly 档案（34 篇/437 引用/h=11）虽含锚点论文，但混入非其作者的癫痫预测 CNN-BiLSTM 论文（作者 Quadri/Akhoon/Loan，28 引用），且 h=11 恰依赖该条目，属合并/污染档案，故留空。 |
| 25 | Neha Mishra | 8817 | 3.5 | 锚点为 2024 年 TED 掺杂氧化铪 FeFET 论文（IIT Roorkee 合作），姓名常见，检索到的同名者为 IIT Hyderabad 高熵材料方向，无锚定到 FeFET 方向的 h 档案，故留空。 |
| 26 | Peter Crary | 8834 | 3.5 | 锚点为 2023 年 A-SSCC 任务特定波束成形 MIMO 接收机，ORCID 仅见 2 篇作品、无 h 数值，未检索到带 h 的作者档案，故留空。 |
| 27 | Ashish Joshi | 9069 | 3.4 | 锚点为 SRAM 存内计算/BNN（ISCAS 2022、TCAS-II 2022），姓名常见，检索到的同名者为庆应大学量子计算方向，本人无锚定 h 档案，故留空。 |
| 28 | Abhishek Acharya | 9095 | 3.0 | 锚点为 SVNIT Surat 的 Si/SiGe 异质结线 TFET（ISCAS 2023），身份可锚定至该校纳米器件方向，但两轮检索均未见带 h 数值的本人档案，故留空。 |
| 29 | Anastasios Malissovas | 9140 | 3.0 | 锚点为 2023 年 ISSCC 多模态电化学传感器接口 IC（TU Delft/imec 生物电子方向），未检索到带 h 数值的作者档案，故留空。 |
| 30 | Duen-Huei Hou | 9402 | 3.0 | 锚点为 TSMC 的单层 WSe2 p/n FET（IEDM 2022），两轮检索仅见论文与专利记录、无带 h 数值的本人档案，故留空。 |
| 31 | Po-Hsun Ho | 10116 | 3.0 | 锚点为 TSMC Corporate Research 的 WSe2 晶体管（IEDM 2022），现 NTHU 助理教授，两轮检索仅见论文列表与单篇引用数、无 h 数值档案，故留空。 |
| 32 | Sneha Sneha | 10319 | 3.0 | 锚点为 2023 年 ISSCC 生物反应器监测电化学传感器接口 IC，姓名特殊但检索无本人学术档案与 h 数值，故留空。 |
| 33 | Swatilekha Majumdar | 10357 | 3.0 | 锚点为 2023 年 ISCAS 的 FeFET 变异性 AiMC 加速器（imec 合作），检索到的 h=26 属合作者 Stefan Cosemans，本人无带 h 数值的档案，故留空。 |
| 34 | Shashank Banchhor | 10734 | 2.7 | 锚点为 IIT Roorkee 负电容 FDSOI FET（TED 2021、TUFFC 2022），ResearchGate 档案仅见 34 篇/234 引用、无 h 数值，两轮检索未见可核对的 h，故留空。 |
| 35 | Jaya Kumar Abotula | 10847 | 2.5 | 锚点为 2024 年 TCAS-II 的 C-2C 梯形网络多比特存内计算，未检索到带 h 数值的本人档案，故留空。 |
| 36 | Lalit M. Dani | 10889 | 2.5 | 锚点为 2022 年 TCAS-II 分离驱动延迟单元多相信号 RO（IIT Roorkee 近阈值 VCO 方向），两轮检索未见带 h 数值的本人档案，且不与图内 Lalit Mohan Dani 条目混填，故留空。 |
| 37 | Subhan Zakir | 10967 | 2.5 | 锚点为 2021 年 MWTL 毫米波三频整流器（LUMS 能量收集方向），未检索到带 h 数值的本人档案，故留空。 |
| 38 | Xiaonan Xing | 11001 | 2.5 | 锚点为 KU Leuven/imec 的 128 通道神经数字化与尖峰分类 SoC（TBioCAS 2026），检索仅见该校人员页与论文、无 h 数值，故留空。 |
| 39 | Jwalant Mishra | 11082 | 2.4 | 锚点为 SRAM 存内计算（ISCAS 2022、TCAS-II 2024），未检索到带 h 数值的本人档案，故留空。 |
| 40 | Rajat Kohli | 11097 | 2.4 | 锚点为 SRAM 存内计算（ISCAS 2022、TCAS-II 2024），未检索到带 h 数值的本人档案，故留空。 |
| 41 | Aditya Doneria | 11139 | 2.1 | 锚点为 2021 年 TED 负电容 FDSOI FET 陷阱退化论文，检索仅见该论文被引记录、无本人 h 档案，故留空。 |
| 42 | Barun Dutta | 11275 | 2.1 | 锚点为 imec 首席科学家、Neuropixels 神经探针与 2024 年 VLSI 1536 通道神经探针，两轮检索仅见机构介绍与论文、无带 h 数值的本人档案，故留空。 |
| 43 | Bram Rooseleer | 11315 | 2.1 | 锚点为 imec/Axelera 模拟存内矩阵向量乘法器（CICC 2021），未检索到带 h 数值的本人档案，故留空。 |
| 44 | Eyyup Tasci | 11581 | 2.1 | 锚点为 2023 年 A-SSCC 任务特定波束成形 MIMO 接收机（BU/Caltech），检索到的 h=11 属合作者 Arslan Riaz，本人无带 h 数值的档案，故留空。 |
| 45 | Hasan Mahmud-UI | 11733 | 2.1 | 锚点为2024年VLSI的1536通道神经探针论文，姓名疑为截断变体（imec方向另见Mahmud-Ul-Hasan），检索到的h=34等属药学等同名他人，无锚定本人的h档案，故留空。 |
| 46 | Jan Putzeys | 11879 | 2.1 | 锚点为imec Neuropixels/神经探针方向，AD档案摘要无h数值、exaly合作者表列义不清且档案混入Herschel天文条目，无可核对的本人h，故留空。 |
| 47 | Jiewei Feng | 11966 | 2.1 | 锚点为Northeastern University的SOGRAND/GRAND译码方向，未检索到带h数值的本人档案，故留空。 |
| 48 | Jose Cisneros Fernandez | 12035 | 2.1 | 锚点为imec/IMB-CNM石墨烯神经传感与神经探针方向，未检索到带h数值的本人档案，故留空。 |
| 49 | M.-H. Na | 12256 | 2.1 | 锚点为2021年CICC的22nm存内模拟矩阵向量乘法器，仅有缩写姓名、身份全名未展开，无可锚定的h档案，故留空。 |
| 50 | Maribel Caceres Rivera | 12281 | 2.1 | 锚点为2024年VLSI神经探针论文、EPFL博士生，检索仅见EPFL人员页，未见带h数值的档案，故留空。 |
| 51 | Matt McDonald | 12311 | 2.1 | 锚点为2024年VLSI神经探针论文，姓名常见且检索结果多为国际关系教授等同名他人，无锚定本人的h档案，故留空。 |
| 52 | Moritz Grundei | 12415 | 2.1 | 锚点为TU Munich的ORBGRAND-AI译码方向，AD档案机构与锚点论文匹配但h字段为空，未见其他h数值，故留空。 |
| 55 | Vaibhav Bansal | 13003 | 2.1 | 锚点为Boston University的GRAND译码芯片方向，未检索到带h数值的本人档案（检索到的h数值属计算机视觉同名者），故留空。 |
| 56 | Wen-Yang Hsu | 13070 | 2.1 | 锚点为imec神经记录电路、师从Alexandre Schmid（EPFL，2018），未检索到带h数值的本人档案且另有同名他人，故留空。 |
| 57 | Yonina C. Eldar | 13300 | 2.1 | 锚点为Weizmann Institute信号处理/MIMO波束成形方向，ScienceDirect/Scopus打开页见1,068篇/55,607引用/h=109，但另一来源见h=108且独立换词复核检索未再现h=109，数值冲突/未再现，故留空。 |
| 58 | Aditya Sharma | 13634 | 1.5 | 锚点为IIT Roorkee存内计算SRAM方向，姓名常见且检索到的alphaXiv h=5属宇宙学同名者，无锚定本人的h档案，故留空。 |
| 59 | Ahrron Kongala | 13641 | 1.5 | 锚点为IIT Roorkee的2025年TCAS-II电平移位器论文，未检索到带h数值的本人档案，故留空。 |
| 60 | Chaudhry Indra Kumar | 13749 | 1.5 | 锚点为IIT Roorkee/DTU的BNN存内计算与SRAM方向，未检索到带h数值的本人档案，故留空。 |
| 61 | Li-Ya Chiu | 14219 | 1.5 | 锚点为NTU的2025年EDL单层WSe₂反相器论文，检索到的同名记录多属肿瘤学方向，无锚定本人的h档案，故留空。 |
| 62 | Ming-Han Chang | 14315 | 1.5 | 锚点为2025年EDL单层WSe₂反相器论文，姓名常见且检索结果多为妇产科等同名他人，无锚定本人的h档案，故留空。 |
| 63 | Muhammad Awais | 14340 | 1.5 | 锚点为LUMS的2021年MWTL三频整流器论文，姓名常见且检索到的h=95/20/18等均属合并档案或同名他人，无锚定本人的h档案，故留空。 |
| 64 | Rajendra Pratap | 14436 | 1.5 | 锚点为IIT Roorkee近阈值标准单元/NEST方向（另有Partap拼写变体），未检索到带h数值的本人档案，故留空。 |
| 65 | Ravi | 14441 | 1.5 | 锚点为2026年TVLSI的NEST标准单元库论文，仅有单名无法锚定身份，无可填h，故留空。 |
| 66 | Shan Deng | 14524 | 1.5 | 锚点为Rochester Institute of Technology的FeFET器件方向，姓名常见且未检索到带h数值的本人档案（检索到的h=9属合作者），故留空。 |
| 67 | Ta-Wei Hsu | 14612 | 1.5 | 锚点为台大光电所 2025 年 EDL 单层 WSe₂ 同质 CMOS 反相器论文，检索仅见该方向论文与作者单位，未见带 h 数值的本人档案，故留空。 |
| 68 | Wasif Tanveer Khan | 14671 | 1.5 | 锚点为 LUMS 电气工程系 2021 年 MWTL 三频毫米波整流器论文，经 exaly 机构页链至作者页打开见 48 篇/915 引用/h=16，但两次换词复核检索均未再现该 h 值（仅再现机构表 34 篇/667 引用），且作者页 URL 未出现在检索结果中，按口径留空。 |
| 69 | Yoontae Jung | 14818 | 1.5 | 锚点为 imec 神经接口方向 2026 年 TBioCAS 128 通道神经数字化 SoC 论文，alphaXiv 打开页为 47 篇/469 引用/h=12，但检索摘要与两次换词复核均为 451 引用/h=11，数值冲突未同值再现，故留空。 |
| 70 | Zheng-Da Huang | 14885 | 1.5 | 锚点为 2025 年 EDL 单层 WSe₂ CMOS 反相器论文（TSMC-NTU 联合研究中心氦离子束光刻支持），未检索到带 h 数值的本人档案，故留空。 |
| 71 | Guobin Wan | 14937 | 1.0 | 锚点为 2024 年 TEMC 星载微波接收机整链抑制比论文，检索到的 h=12 属合作者 Yun Li 的 Bohrium 档案，本人无锚定 h 档案，故留空。 |
| 72 | Navjeet Bagga | 14963 | 1.0 | 锚点为 IIT Bhubaneswar 铁电 FET/负电容 FET 器件建模方向（含 2022 年 TUFFC 锚点论文），公开简介仅载 90 余篇论文，未见 h 数值，故留空。 |
| 73 | Ilia Radashkevich | 15188 | 0.9 | 锚点为 Intel 2024 年 OJ-SSCS 200 Gb/s 以上 PAM4 收发器论文，检索仅见该论文与 IEEE 802.3 演示材料，未见本人 h 数值，故留空。 |
| 74 | Jan Van Houdt | 15198 | 0.9 | 锚点为 imec/KU Leuven 铁电存储与 FeFET 方向（含 2023 年 ISCAS FeFET 变异性论文），检索仅见其 imec 首席科学家身份与 FeFET 工作，未见带 h 数值的档案，故留空。 |
| 75 | Ritik Raj | 15384 | 0.9 | 锚点为 IIT Roorkee 2022 年 ISCAS 65nm 存内计算 7T SRAM 论文，alphaXiv 档案（Georgia Tech 博士生、本科 IIT Roorkee）打开页仅列 17 篇 AI 加速器论文、无指标区且未列锚点论文，抽不到 h 数值，故留空。 |
| 76 | Yosef Ben Ezra | 15531 | 0.9 | 锚点为 Intel/HIT 2024 年 OJ-SSCS PAM4 收发器论文，检索仅见该论文的作者名单，未见本人 h 数值，故留空。 |
| 77 | Arnab Datta | 15589 | 0.6 | 锚点为 2022 年 TUFFC 铁电 FET 负阻转正阻论文，检索到的 exaly 档案（26 篇/1,447 引用/h=17）为蛋白质组学方向同名他人，本人无锚定 h 档案，故留空。 |
| 78 | Guowei Chen | 15619 | 0.6 | 锚点为西安空间微波技术方向 2024 年 TEMC 星载接收机论文，姓名常见，检索到的 h=12 属合作者 Yun Li、另有 Nagoya 大学同名者，未见可锚定本人的 h 数值，故留空。 |
| 79 | Zhenggang Li | 15725 | 0.6 | 锚点为 2024 年 TEMC 星载微波接收机论文，检索到的 h=12 属合作者 Yun Li，另有地球化学方向同名者，未见可锚定本人的 h 数值，故留空。 |
| 80 | Ahmad Ajdar Zadeh Oskouei | — | — | 锚点为 EPFL 2011 年师从 Majed Chergui 做超快光谱，检索出现的 h=54/64 属同页他人 Tobias Kippenberg，未见本人 h 数值，故留空。 |
| 81 | Ahmad Odeh | — | — | 锚点为 EPFL 2013 年师从 Majed Chergui 做超快光谱，检索到的 h=24 属 Ammar Odeh、另有数学教育方向同名者，未见本人 h 数值，故留空。 |
| 82 | Alan Ettlin | — | — | 锚点为 EPFL 2006 年师从 Hannes Bleuler 做机器人运动规划，检索仅见博士论文与 Scrum 从业介绍，未见本人 h 数值，故留空。 |
| 83 | Alexandre Schammass | — | — | 锚点为 EPFL 2003 年师从 Hannes Bleuler 做自传感主动磁轴承，检索仅见博士论文与 2005 年 TCST 论文引用，未见本人 h 数值，故留空。 |
| 84 | Alexis Boletis | — | — | 锚点为 EPFL 2005 年师从 Hannes Bleuler，检索出现的 h=57 属导师 Bleuler 本人，未见本人 h 数值，故留空。 |
| 85 | Ali Sengül | — | — | 锚点为 EPFL 2013 年师从 Hannes Bleuler 做手术机器人与触觉反馈，检索到的 Scopus 条目机构为伊斯坦布尔 Haliç 大学、与锚点不符，未见本人 h 数值，故留空。 |
| 86 | Amal El Nahhas | — | — | 锚点为 EPFL 2010 年师从 Majed Chergui 做超快 X 射线吸收谱，exaly 仅见合作者表中的碎片式记录（4 篇/425 引用、无 h），未见完整本人档案与 h 数值，故留空。 |
| 87 | Amalric Louis Ortlieb | — | — | 锚点为 EPFL 2019 年师从 Hannes Bleuler 做下肢外骨骼，检索仅见博士答辩与外骨骼论文，未见本人 h 数值，故留空。 |
| 88 | Andre Al Haddad | — | — | 锚点为 EPFL 2015 年师从 Majed Chergui、现 PSI SwissFEL 束线科学家，exaly 档案仅 4 篇/约 34 引用/h=2，与其实际发表量明显不符，属碎片档案，故留空。 |
| 89 | Arno Pino Bouwens | — | — | 锚点为 EPFL 师从 Majed Chergui（2013、共同指导）做光学相干显微，检索仅见 EPFL 论文与导师页学生名单，未见本人带 h 数值的档案，故留空。 |
| 90 | Ashwin Lal | — | — | 锚点为 EPFL 师从 Hannes Bleuler（2007）做微纳仪器、后创业，检索仅见 EPFL 论文与创业简介（同页 h 属导师 Bleuler），未见本人 h 数值，故留空。 |
| 91 | Atena Fadaeijouybari | — | — | 锚点为 EPFL 师从 Hannes Bleuler（2021）做可穿戴触觉/身体自我意识，检索仅见博士论文、ORCID 与 EPFL 新闻，未见本人 h 数值，故留空。 |
| 92 | Awos Al Salman | — | — | 锚点为 EPFL 师从 Majed Chergui（2007）做 CdSe 纳米晶，检索仅见 EPFL 论文与组员名单（同页 h54 属 Kippenberg），未见本人 h 数值，故留空。 |
| 93 | Beat Aeschlimann | — | — | 锚点为 EPFL 师从 Hannes Bleuler（2002）做主动磁轴承控制，检索仅见博士论文与磁轴承论文，未见本人 h 数值，故留空。 |
| 94 | Benjamin Bauer | — | — | 锚点为 EPFL 师从 Majed Chergui（2021）做超快光谱，exaly 档案 8 篇/158 引用/h=5 且打开页含锚点论文 Ultrafast Broadband Circular Dichroism in the Deep Ultraviolet 与 Exciton Decay Mechanism in DNA Single Strands，但三次独立换词复核检索均未再现该 h 值，按口径改留空。 |
| 95 | Camilla Bonati | — | — | 锚点为 EPFL 师从 Majed Chergui（2007）做 CdSe/PbSe 量子点超快动力学，检索仅见 EPFL 论文与博士论文（同页 h54 属 Kippenberg），未见本人 h 数值，故留空。 |
| 96 | Cristina Consani | — | — | 锚点为 EPFL 师从 Majed Chergui（2012）做超快光谱，检索到的 exaly 档案混入营养保健品临床、光子晶体波导等异质主题且两档案数值冲突（23 篇/703 引用/h=13 与 46 篇/1,195 引用/h=15），合并档案嫌疑无法排除，故留空。 |
| 97 | Cyril Picard | — | — | 锚点为 EPFL 师从 Jürg Alexander Schiffmann（2021）做离心压缩机数据驱动设计、现 MIT，AD Scientific Index 摘要见 h=9/430 引用/39 篇且含锚点论文，但打开来源页抽不到数值、换词检索亦无其他带 h 档案，按口径留空。 |
| 98 | Daniel Kressner | — | — | 锚点为 EPFL 数值线性代数教授、指导多名学生，Research.com 档案机构与方向匹配但打开页抽不到 h 数值，换词补查亦未见带 h 数值的档案，故留空。 |
| 99 | Daniel Patrick Collins | — | — | 锚点为 EPFL 师从 Serge Vaudenay（2024）做安全消息密码学，检索仅见 EPFL 论文、博士论文与 ORCID，未见本人 h 数值，故留空。 |
| 100 | Daniel Porto | — | — | 锚点为 EPFL 师从 Yves Perriard（2009）做电流测量，姓名较常见且检索到的 exaly h=23 属 Daniel Puerto 等他人，未见可锚定本人的 h 档案，故留空。 |
| 101 | Daniela Maria Zöller | — | — | 锚点为 EPFL 师从 Dimitri Van De Ville（2019）做静息态脑动力学/精神病易感性，检索仅见论文与 UNIGE 出版物列表（exaly h=31 属 Daniel Zeller），未见本人 h 数值，故留空。 |
| 102 | Daria Grosheva | — | — | 锚点为 EPFL 师从 Nicolai Cramer（2019）做 Pd(0) 催化不对称 C–H 官能团化，检索仅见论文与获奖报道，未见本人 h 数值，故留空。 |
| 103 | Daria Krasnozhon | — | — | 锚点为 EPFL 师从 Andras Kis（2016）做 MoS2 射频晶体管，检索仅见论文及 exaly 合作者表中 3 篇/约 2.0K 引用、无本人 h 数值，故留空。 |
| 104 | Dario Alasia | — | — | 锚点为 EPFL 师从 Luc Thévenaz（2006）做光纤电流传感/Brillouin 传感，检索仅见 EPFL 论文与导师页名单（同页 h54 属 Kippenberg），未见本人 h 数值，故留空。 |
| 105 | David Florian Hippert | — | — | 锚点为 EPFL 师从 Hannes Bleuler（2016）做涡流检测/增材制造检测，检索仅见博士论文与导师页名单，未见本人 h 数值，故留空。 |
| 106 | David Grangier | — | — | 锚点为 EPFL 师从 Hervé Bourlard（2008）做信息检索机器学习、后转神经机器翻译，各来源数值冲突且多为碎片档案（elamur/OpenAlex 131 篇/15,280 引用/h=37 打开页可见但无 EPFL 锚点且自注同名未必区分，alphaXiv 摘要 h=43，exaly 39 篇/6,021 引用/h=24 及 8 篇/h=8 碎片），故留空。 |
| 107 | David Imseng | — | — | 锚点为 EPFL 师从 Hervé Bourlard（2013）做多语言/低资源语音识别，检索仅见 Idiap/EPFL 论文，未见本人 h 数值，故留空。 |
| 108 | David Kossler | — | — | 锚点为 EPFL 师从 Nicolai Cramer（2017）做手性环戊二烯钌催化，检索仅见论文与博士论文，未见本人 h 数值，故留空。 |
| 109 | David Kozhaya | — | — | 锚点为 EPFL 师从 Rachid Guerraoui（2016）做分布式系统、后 ABB，AD Scientific Index 摘要 h=10/475 引用但打开页抽不到数值，exaly 档案则为 18 篇/318 引用/h=8，数值冲突，故留空。 |
| 110 | David Nguyen | — | — | 锚点为 EPFL 师从 Dimitri Van De Ville（2019）做光学投影断层小鼠脑成像，姓名极常见且检索仅见锚点论文与 ORCID，未见可锚定本人的 h 档案，故留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 7 + 留空 103 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand68.csv` 7 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand68.csv` 与 `docs/hindex-expand68.md` 两文件，未改既有文件，未 build/commit/push。
