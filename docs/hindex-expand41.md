# h-index expand41 (2027-01-01)

- 基线：HEAD b80e452（Expand40 并入后），graph persons 19,557，图内已有 `h_index` 2,881 人，`data/hindex.csv` 主表 2,880 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」章节已尝试者（exact 名比对；「限流未检索」章节不计已尝试）；全图按此口径未尝试者共 1,246 人，其中有战力分 35 人、score 为空师承端点 1,211 人，取前 110 人；35 人有战力分（战力第 2,723–13,511 名，score 0.9–13.2，无人进 Top1000，以 Samsung D-band/GaAs、Xilinx 112 Gb/s、Intel 光互连、JKU Linz 等群作者为主），其余 75 人为 score 为空的师承端点（persons 数组序，学位机构均为 UC Berkeley：Henzinger/Lustig/Kuehlmann/Gastpar/Carmena/Attwood/Courtade/Chunlei Liu/Alvin Cheung/Conolly/Salehi/Pederson/Mei 各组，以师承边学位机构/年份为身份锚点）。Expand40 限流未检索 30 人全部按原口径回到候选前列重试（Steve Perlmutter 在有战力分段第 27 位，其余 29 人为师承端点段前 29 位）。结果：填上 **10 人**，已检索留空 **100 人**，限流未检索 **0 人**（填上+留空=110），填充率 10/110≈9.1%（上轮 Expand40 已检索填充率 10/80=12.5%）；有战力分段填上 2/35，师承端点段填上 8/75。Top1000 内新增 **0 人**（本轮候选最高战力第 2,723 名，无 Top1000 候选），Top1000 覆盖现为 441/1000（44.1%，并入后不变）。输出 `data/hindex_expand41.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,880+10=2,890 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：alphaXiv 4、exaly 2、AD Scientific Index 2、Research.com 1、CORE 排名提交文件所引 Google Scholar 值 1（10 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（资深/冲突个案补查定向查询或打开页面核对，如 Prabal Dutta、Jose M. Carmena、Mario Huemer、Alvin Cheung、Andreas Kuehlmann、Kenneth K. Mei、Haisheng Rong、Shaz Qadeer）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份或师承边学位机构/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL（Shaz Qadeer 一条打开 CORE PDF 原文核对数值后抄该 PDF 链接），不猜 URL。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。
- **限流**：本轮开局并行检索即触发 browser.search 上游限流（search service quota exceeded），改串行单查+冷却后恢复；中途 6 人（Dongjin Jung、Mario Huemer、Julian Karoliny、Steve Perlmutter、Haisheng Rong、Bharat K. Kinariwala）被限流后排队尾重试均成功检索，故本轮无限流未检索者。个别取舍：Prabal Dutta 的 Research.com 记录（238 篇、1987–2025、D-index 54）早于其 2009 年 PhD 二十年、系合并记录留空；Mario Huemer 两源冲突（Bohrium h=33 vs exaly h=26）、Alvin Cheung 两源冲突均留空不取舍；Arthur R. Newton 与图内已有 h 的 A. Richard Newton 为同一人重复节点（同一 Research.com 档案、h=46 已在主表），留空防重复填；Peicheng Liao 的 exaly 光子学档案（92 篇）未见锚点论文/Intel 隶属、身份未确认留空；Haisheng Rong 摘要中一处语境不清的「16 H-index publications」未采用。自检：10 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（6–65）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上 10+留空 100 与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：alphaXiv/exaly/AD Scientific Index/Research.com/CORE 所引 Google Scholar 值覆盖与口径各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（100 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| James Jaussi | Intel Labs PHY Research Lab director identity confirmed (optical I/O, VCSEL transmitter JSSC 2022) but no h-index record visible |
| Hyohyun Nam | Samsung/Dongguk D-band mixer identity confirmed (MWTL 2023) but no own h value visible; the h=9 shown belonged to co-author Dae Young Lee |
| Chi Fung Poon | Xilinx identity confirmed (112-Gb/s in-package transceiver JSSC 2022) but no h-index record visible |
| Kyung Pil Jung | Identity confirmed as Samsung/KAIST PA author but no h-index value visible |
| Jungsik Kim | Samsung GaAs/front-end author identity (IMS/RFIC 2025); visible records belong to a Sogang THz namesake and other same-name authors, no institution-matched h value |
| Christoph Preissl | JKU Linz identity confirmed (DTC frequency synthesizer TCAS-I 2021) but no h-index record visible |
| Seong-Kyun Kim | Samsung D-band/GaAs author in graph papers, but the same name also appears in UCSB/Teledyne and Sungkyunkwan radar groups and no h value was visible; the h=9 shown belonged to co-author Dae Young Lee |
| Chae Jun Lee | Identity confirmed as KAIST D-band author but no h-index value visible |
| Peter Preyler | Identity confirmed as JKU DTC synthesizer author but no h-index value visible |
| Joe Kennedy | Common name with no matching VCSEL author profile or h-index value visible |
| Junyi Qiu | Identity confirmed as VCSEL co-author but no h-index value visible and homonyms in other fields |
| Wenfeng Zhang | Identity confirmed as Xilinx transceiver author but no h-index value visible and homonyms in materials |
| Hyeongjin Kim | Identity confirmed as D-band co-author but no matching h-index profile visible |
| Seung Hun Kim | Identity as KAIST/Samsung RF author plausible but no matching h-index value visible among homonyms |
| Sungjae Oh | Identity as PA/front-end author plausible but no matching h-index value visible |
| Dongjin Jung | Identity confirmed Samsung GaAs front-end module author but no matching h-index value visible and AD profile is a different Texas A&M person |
| Mario Huemer | Identity confirmed JKU Linz signal processing professor but h-index conflicts across sources bohrium 33 versus exaly 26 |
| Dongki Kim | Identity confirmed as D-band co-author but no matching h-index value visible |
| Junho Cho | Identity confirmed as Xilinx transceiver author but no h-index value visible and homonym at Nokia Bell Labs |
| Asma Laraba | Identity confirmed as Xilinx ADC/transceiver author but no h-index value visible |
| Eugene Ho | Identity confirmed as Xilinx transceiver co-author but no h-index value visible |
| Winson Lin | Identity confirmed as Xilinx CDR/transceiver author but no h-index value visible |
| Daniel Zhaoyin Wu | Identity confirmed as transceiver co-author but no h-index value visible |
| Kee Hian Tan | Identity confirmed as Xilinx transceiver author but no h-index value visible |
| Julian Karoliny | Identity confirmed Silicon Austria Labs wireless trustworthiness author but no h-index value visible in results |
| Steve Perlmutter | Identity confirmed University of Washington neural interface researcher but no h-index value visible in results |
| Ranjeet Kumar | Identity confirmed as Intel silicon photonics author but no h-index value visible |
| Peicheng Liao | Exaly photonics profile with 92 papers does not show anchor paper or Intel affiliation so identity not confirmed |
| Haisheng Rong | Identity confirmed Intel Labs silicon photonics senior principal engineer but no clear h-index value visible after supplement search |
| Ilju Na | Identity confirmed as Samsung D-band co-author but no h-index value visible |
| Bernhard Etzlinger | Identity confirmed as JKU wireless researcher but no h-index value visible |
| Roya Khanzadeh | Identity confirmed as JKU trustworthiness co-author but no h-index value visible |
| Hans-Peter Bernhard | Identity confirmed as JKU/Silicon Austria Labs wireless researcher but no h-index value visible |
| Prabal Dutta | UC Berkeley EECS professor identity confirmed, but the Research.com record (238 publications spanning 1987-2025, D-index 54) predates his 2009 PhD by two decades and appears merged, not used |
| Patrick Pannuto | Identity confirmed as UCSD professor advised by Prabal Dutta but no h-index value visible |
| Jonathan Tamir | Identity confirmed as UT Austin MRI researcher from Lustig lab but no h-index value visible |
| Tobias Welp | Identity confirmed as Berkeley PhD under Kuehlmann but no h-index value visible |
| Andreas Kuehlmann | Identity confirmed as Cadence/Berkeley formal verification researcher but no h-index value visible after supplementary search |
| Nathan Boyd Kitchen | Identity confirmed as Berkeley PhD under Kuehlmann but no h-index value visible |
| Donald Chai | Identity confirmed as Berkeley PhD under Kuehlmann but no h-index value visible |
| Michael Gastpar | Identity confirmed EPFL professor ex-UC Berkeley 2003-2011 information theory but alphaXiv profile page shows no h-index value |
| Naveen Goela | Identity confirmed UC Berkeley 2013 PhD under Gastpar but no h-index value visible in results |
| Jiening Zhan | Identity confirmed UC Berkeley 2012 PhD under Gastpar later Google but no h-index value visible in results |
| Galen Reeves | Identity confirmed Duke associate professor UC Berkeley 2011 PhD but alphaXiv profile shows no h-index value in snippet |
| Bobak Anthony Nazer | Identity confirmed Boston University associate professor UC Berkeley 2009 PhD under Gastpar but no h-index value visible in results |
| Anand D. Sarwate | Identity confirmed Rutgers professor UC Berkeley 2008 PhD but no h-index value visible in results |
| Jose M. Carmena | UC Berkeley EECS/neuroscience professor identity confirmed (brain-machine interfaces) but his Research.com page as opened showed no h-index value |
| Archit Gupta | Identity confirmed UC Berkeley 2021 PhD co-advised by Carmena hippocampal code but no h-index value visible in results |
| Vivek Athalye | Identity confirmed Allen Institute senior scientist UC Berkeley PhD under Carmena but no h-index value visible in results |
| Siddharth Dangi | Identity confirmed UC Berkeley 2015 PhD under Carmena later Apple but no h-index value visible in results |
| Suraj Gowda | Identity confirmed UC Berkeley 2015 PhD under Carmena brain-machine interfaces but no h-index value visible in results |
| Brittany Marie McClinton | Identity confirmed UC Berkeley 2011 PhD under Attwood EUV mask roughness later Intel but no h-index value visible in results |
| Weilun Chao | Identity confirmed UC Berkeley 2005 PhD LBNL Center for X-Ray Optics zone plates but no h-index value visible in results |
| Kristine M. Rosfjord | Identity confirmed UC Berkeley 2004 PhD under Attwood later Maryland ECE but no h-index value visible in results |
| Chang Chang | Identity confirmed UC Berkeley 2002 PhD under Attwood EUV coherence but no h-index value visible in results and name is highly ambiguous |
| Regina Soufli | Identity confirmed LLNL EUV multilayer optics physicist Berkeley PhD under Attwood but no h-index value visible in results |
| Max Wei | Identity confirmed UC Berkeley 1995 PhD under Attwood later Intel/LBNL but no h-index value visible in results |
| Khanh B. Nguyen | Identity confirmed UC Berkeley 1994 PhD under Attwood EUV reflective masks but no h-index value visible and name highly ambiguous |
| Syomantak Chaudhuri | Identity confirmed UC Berkeley PhD under Courtade differential privacy but no h-index value visible in results |
| Efe Aras | Identity confirmed UC Berkeley 2023 PhD under Courtade Gaussian entropy inequalities but no h-index value visible in results |
| Shafeeq Ibraheem | Identity confirmed UC Berkeley PhD under Chunlei Liu but no h-index value visible in results |
| Maruf Ahmed | Identity confirmed UC Berkeley 2023 PhD under Chunlei Liu QSM Alzheimer MRI but no h-index value visible in results |
| Zoe Cohen | Identity confirmed UC Berkeley 2023 PhD under Chunlei Liu brain iron QSM but no h-index value visible in results |
| Victor Han | Identity confirmed UC Berkeley 2022 PhD under Chunlei Liu multiphoton MRI but no h-index value visible in results |
| Sang Min Han | Identity confirmed UC Berkeley PhD under Chunlei Liu neural circuit dynamics but no h-index value visible and same-name RF professor exists |
| Alvin Cheung | Identity confirmed UC Berkeley CS professor database systems but h values conflict across sources (63 vs fragmentary exaly) and Research.com page shows no value |
| Linyuan Gong | Identity confirmed UC Berkeley 2025 PhD under Alvin Cheung LLM code methods but no h-index value visible in results |
| Xiaoxuan Liu | Identity confirmed UC Berkeley researcher under Alvin Cheung speculative decoding/database but no h-index value visible in results |
| Chinmoy Saayujya | Identity confirmed UC Berkeley 2025 PhD under Steven Conolly magnetic particle imaging but no h-index value visible in results |
| Quincy Huynh | Identity confirmed UC Berkeley 2023 PhD under Steven Conolly MPI receive frontend but no h-index value visible in results |
| Irene Chen | Identity confirmed UC Berkeley/UCSF assistant professor ML for healthcare MIT 2022 PhD but no h-index value visible in results |
| Samantha Robertson | Identity confirmed UC Berkeley 2023 PhD under Niloufar Salehi algorithmic reliability but no h-index value visible in results |
| Theologos M. Kelessoglou | Identity plausible as Berkeley Pederson-era researcher circa 1989-1990 but no h-index value visible in results |
| George K. Jacob | Identity confirmed UC Berkeley 1987 PhD under Pederson circuit simulation but no h-index value visible in results |
| Ronald S. Gyurcsik | Identity confirmed UC Berkeley 1986 MOS model evaluation work but no h-index value visible in results |
| Ion M. Ratiu | Identity confirmed UC Berkeley 1983 PhD under Pederson VLSI test generation but no h-index value visible in results |
| Sally Liu | Identity confirmed UC Berkeley 1981 PhD under Pederson SPICE MOS3 model but no h-index value visible in results |
| Ellis Cohen | Identity confirmed Berkeley SPICE 2G6 lead developer but no h-index value visible in results |
| Min-Yu Hsueh | Identity confirmed UC Berkeley 1980 PhD under Pederson symbolic layout compaction but no h-index value visible in results |
| Graeme R. Boyle | Identity confirmed UC Berkeley 1978 PhD under Pederson integrated injection logic simulation but no h-index value visible in results |
| Arthur R. Newton | Variant duplicate node of A. Richard Newton (same Research.com profile and h=46 already in the main table); left blank to prevent double-filling |
| Shi P. Fan | Identity confirmed UC Berkeley 1975 PhD under Pederson transistor oscillator analysis but no h-index value visible in results |
| Binoy A. Rosario | Identity confirmed UC Berkeley 1973 PhD under Pederson monolithic VHF oscillators but no h-index value visible in results |
| William J. McCalla | Identity confirmed UC Berkeley 1972 PhD under Pederson integrated bandpass amplifiers but no h-index value visible in results |
| Ian E. Getreu | Identity confirmed UC Berkeley 1972 PhD under Pederson micropower integrated amplifiers but no h-index value visible in results |
| Gary L. Baldwin | Identity confirmed UC Berkeley 1970 PhD under Pederson drift compensation but no h-index value visible in results |
| Richard F. Adams | Identity confirmed UC Berkeley 1968 PhD under Pederson integrated oscillators but no h-index value visible in results |
| William G. Howard, Jr. | Identity confirmed UC Berkeley 1967 PhD under Pederson frequency multiplication division but no h-index value visible in results |
| Arthur J. Brodersen | Identity confirmed UC Berkeley 1966 PhD under Pederson integrated lowpass amplifiers but no h-index value visible in results |
| Graham A. Rigby | Identity confirmed UC Berkeley 1966 PhD under Pederson integrated selective amplifiers but no h-index value visible in results |
| Amnon A. Gaash | Identity confirmed UC Berkeley 1965 PhD under Pederson integrated selective amplifiers but no h-index value visible in results |
| David K. Lynn | Identity confirmed UC Berkeley 1963 PhD under Pederson nearly harmonic oscillators but no h-index value visible in results |
| Lester O. Hill | Identity confirmed UC Berkeley 1963 PhD under Pederson electronic bistability but no h-index value visible in results |
| Robert S. Pepper | Identity confirmed UC Berkeley 1962 PhD under Pederson electronic oscillators but no h-index value visible in results |
| Lawrence P. Huelsman | Identity confirmed UC Berkeley 1960 PhD under Pederson active RC synthesis but no h-index value visible in results |
| Mohammad S. Ghausi | Identity confirmed UC Berkeley 1960 PhD under Pederson feedback amplifiers but no h-index value visible in results |
| Bharat K. Kinariwala | Identity confirmed UC Berkeley 1957 PhD under Pederson broadband matching networks but no h-index value visible in results |
| Rafael Pous | Identity confirmed UC Berkeley 1992 PhD under Kenneth K. Mei measured equation of invariance but no h-index value visible in results |
| Kenneth K. Mei | Identity confirmed UC Berkeley computational electromagnetics professor but no h-index value visible in results after supplement search |
| Hua-Cheng Chang | Identity confirmed UC Berkeley 1990 PhD under Kenneth K. Mei electromagnetic pulse hyperthermia but no h-index value visible in results |
