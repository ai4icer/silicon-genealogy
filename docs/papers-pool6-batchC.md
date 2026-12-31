# 芯谱论文覆盖第六圈批次C（Roy / Asanovic / Sullivan / Jin Liu / Darabi / Joshua R. Smith）

日期：2026-12-31。本批只写 `data/papers_extra_pool6C.csv` 与本文件，未改主表/graph/site，未 commit。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、未并行，所有请求带 polite-pool mailto 参数且 User-Agent 含 mailto。主查询 8 个（`query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000）：6 人各 1 个，其中 Jin Liu、Joshua R. Smith 主查询即加 `query.affiliation` 机构限定（University of Texas at Dallas / University of Washington）；Kaushik Roy、Charles R. Sullivan 主查询同名噪声大（历史学家等同名作者占前排），补加机构限定主查询各 1 个（Purdue University / Dartmouth College）。再按易漏 venue 做定向补召回 48 组（`query.author` + `query.container-title`，同名多者加 `query.affiliation`，rows=300）：Roy DAC/TCAD/IEDM/DATE/TCAS-II/JSSC/VLSI/SSCL/TED/EDL 10 组；Asanovic DAC/JSSC/VLSI/ESSCIRC 4 组；Sullivan TPEL/TIE/CICC/JSSC/ISSCC 5 组；Jin Liu JSSC/ISSCC/CICC/VLSI/ESSCIRC/TCAS-I/TCAS-II/TPEL/SSCL/A-SSCC/ISCAS 11 组；Darabi JSSC/ISSCC/RFIC/IMS/TMTT/MWTL/SSCL/ESSCIRC 8 组；Smith IEEE Sensors Journal/TWC/TMC/TCOM/TAP/TMTT/TPEL/TIE/ISCAS/TCAS-I 10 组。实际成功 56 请求（主查询 8 + 定向 48）。
- 主查询精确匹配末位位置：Roy 第 808 位（机构限定版第 945 位）、Asanovic 第 74 位（total-results 仅 88，全集已回）、Sullivan 第 174 位（机构限定版第 169 位）、Jin Liu 第 988 位（机构限定，相关篇集中在前 14 位、其后为同名噪声）、Darabi 第 212 位、Smith 第 995 位（机构限定，相关篇在前 39 位）。定向补召回为 Roy 新增 DATE 8 篇等主查询未召回/未归一的篇目；Jin Liu、Smith、Darabi 定向无新增入选。Roy/Jin Liu/Smith 主查询末位靠后，召回完整性仍有残余风险（见文末说明）。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions 识别段（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入（如 GLSVLSI、ISLPED、APEC、COMPEL、IEEE Open Journal of Power Electronics、DCAS、BCICTS、JETCAS、TCAS for AI、MobiCom、RFID 会议、APS 天线会）。container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、ISCAS 先于 TCAS-I/II、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、GLSVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；DATE 容器名含 `&amp;` 的写法已归一识别。
- 年份取 published-print（无则 published/online/issued），限 2021–2026。目标作者精确匹配（given+family，去重音归一，如 Asanović→Asanovic）；Sullivan 认 Charles R. Sullivan 与 Charles Sullivan 两种注册写法，入 CSV 用图内 canonical 名 Charles R. Sullivan，其余目标作者同用 canonical 名（Joshua R. Smith 为图内新人物）。排除 editorial/guest editorial/tutorial/session overview/Lightning Talk/Reply to Comments/correction 等非研究条目；invited 研究/综述论文保留。
- 消歧逐篇核机构署名+合著圈：Roy 入选篇署名 Purdue University ECE（2021 年 DAC/DATE×2/SSCL×2/TCAD/TCAS-I 共 7 篇 Crossref 无机构字段，合著圈 Chakraborty/Ankit/Agrawal/Kosta/Raghunathan/Ponghiran 为其 Purdue 组确证；同名 NCAT 的 Kaushik Roy 1 篇剔除）；Asanovic 候选全 UC Berkeley（4 篇无机构字段，合著 Nikolic/Shao/Amid/Ou 确证）；Sullivan 入选篇署名 Dartmouth College/Thayer School（TPEL 2021 Design Flexibility 1 篇无机构字段，合著 Hanson/Perreault 磁件圈确证）；Jin Liu 入选篇署名 University of Texas at Dallas（同名中南大学 TIE 1 篇、哈尔滨工程大学 TCAS-II 1 篇剔除）；Darabi 候选署名 Broadcom（San Jose/Irvine）或 UCLA ECE（无机构字段篇合著 Abidi/Murphy/Yang 确证）；Joshua R. Smith 入选 2 篇署名 University of Washington（ECE/Allen School），其余同名作者均落在非入选 venue、未入候选。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 全部既有 `papers_extra_pool*.csv`（含并行落盘的 pool6A/pool6B）+ `papers_extra_scholar_batchB.csv`：DOI 集合 4,183、归一标题 4,252（去 ISSCC session 编号前缀）；另做模糊标题查重（长度预筛 + difflib，≥0.80 命中 0 篇）。批次内 DOI 无重复，六人之间无共同合著篇。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），明显误判处人工校订（Roy 存内计算/神经形态类归 digital/EDA、铁电/HZO/磁阻综述归 device，Sullivan 磁件与 Smith 能量采集 DC-DC 归 power，Smith 静电离合器归 analog/mixed-signal）。
- 模型辅助仅作线索，结论以公开元数据核实为准。

## 限流与复核

- 429 情况：**1 次**。首轮主查询前 4 请求（Roy/Asanovic/Sullivan/Jin Liu）200、间隔约 5.2 秒，第 5 请求（Darabi 主查询）返回 HTTP 429，随即硬停、未重试；冷却约 4 分钟后降速（间隔 8 秒）续跑 Darabi/Smith 主查询与 Roy/Sullivan 机构限定主查询 4 请求全 200，定向 48 组间隔 6 秒全 200，未再遇 429。与并行批次（pool6A/B）共享同一出口是可能原因。
- 逐 DOI 复核 `api.crossref.org/works/{doi}`：**0/45 已复核，45 篇全部待复核**（本批未做）。CSV 字段来自 Crossref 检索 API 同一注册库记录（标题/container/年份/作者顺序），evidence_url = DOI 公开页；合并入主表前须补逐 DOI 复核，不一致者剔除。

## 候选 / 剔除 / 入选

- venue 命中 + 目标作者精确匹配候选（唯一 DOI）：**84 篇**；入选 CSV：**45 篇**；剔除 39 篇（已有 34、同名机构不符 3、非研究 2）。逐人篇数按合著计，本批无跨目标学者合著，合计与总数一致。
- Kaushik Roy（Purdue University ECE）：候选 36，入选 33（venue DATE 8、DAC 6、SSCL 3、TCAD 3、TVLSI 3、ISCAS 2、TCAS-I 2、EDL 1、ASP-DAC 1、ESSCIRC 1、CICC 1、TED 1、ICCAD 1；年份 2021 7、2022 9、2023 4、2024 2、2025 6、2026 5）。剔除已有 1、同名 1、非研究 1。
- Krste Asanovic（UC Berkeley EECS）：候选 9，入选 0（venue —；年份 —）。候选 9 篇全部已在库（papers_extra.csv），入选 0 非无论文。
- Charles R. Sullivan（Dartmouth College Thayer School）：候选 13，入选 9（venue TPEL 9；年份 2021 1、2022 1、2023 4、2024 1、2026 2）。剔除已有 4。
- Jin Liu（UT Dallas ECE）：候选 13，入选 1（venue ISCAS 1；年份 2022 1）。剔除已有 10、同名 2；其 UT Dallas 顶会顶刊篇此前已大部入库。
- Hooman Darabi（Broadcom / UCLA）：候选 11，入选 0（venue —；年份 —）。剔除已有 10、非研究 1，入选 0 非无论文。
- Joshua R. Smith（University of Washington ECE/Allen School）：候选 2，入选 2（venue TMECH 1、TCAS-I 1；年份 2023 1、2026 1）。T1–T4 口径内仅 2 篇（其 RFID/反向散射主力产出在 MobiCom/RFID 会议等 T5/T6 venue，不入本批）。
- venue 分布：TPEL 9、DATE 8、DAC 6、SSCL 3、TCAD 3、ISCAS 3、TCAS-I 3、TVLSI 3、EDL 1、TMECH 1、ASP-DAC 1、ESSCIRC 1、CICC 1、TED 1、ICCAD 1。
- 年份分布：2021 8、2022 11、2023 9、2024 3、2025 6、2026 8。
- topic 分布：digital/EDA 30、power 10、device 3、analog/mixed-signal 1、ADC/DAC 1。

剔除清单：
- 剔除[同名机构不符（NCAT，非 Purdue）] 2023 IEEE Sensors Journal Occupancy and Thermal Preference-Based HVAC Control Strategy Using Multisensor Network（10.1109/jsen.2023.3264474，Kaushik Roy）
- 剔除[同名机构不符（中南大学，非 UT Dallas）] 2025 TIE An Anti-Degradation Chaotic Map and Its Statistical Robustness Analysis（10.1109/tie.2025.3581189，Jin Liu）
- 剔除[同名机构不符（哈尔滨工程大学，非 UT Dallas）] 2022 TCAS-II Extreme Multistability in a Hopfield Neural Network Based on Two Biological Neuronal Systems（10.1109/tcsii.2022.3183340，Jin Liu）
- 剔除[已有（graph.json DOI）] 2025 JSSC Design Considerations of High- Frequency-Reference Fractional- N PLL: Architecture and Nonidealities（10.1109/jssc.2025.3548028，Hooman Darabi）
- 剔除[已有（graph.json DOI）] 2023 JSSC A Calibration-Free Fractional- <i>N</i> Analog PLL With Negligible DSM Quantization Noise（10.1109/jssc.2023.3263075，Hooman Darabi）
- 剔除[已有（graph.json DOI）] 2022 ISSCC A Sub-100MHz Reference-Driven 25-to-28GHz Fractional-N PLL with −250dB FoM（10.1109/isscc42614.2022.9731628，Hooman Darabi）
- 剔除[已有（graph.json DOI）] 2022 JSSC A Harmonic-Mixing PLL Architecture for Millimeter-Wave Application（10.1109/jssc.2022.3209614，Hooman Darabi）
- 剔除[已有（graph.json DOI）] 2021 RFIC An FBAR Driven −261dB FOM Fractional-N PLL（10.1109/rfic51843.2021.9490409，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2026 ISSCC A Fully Integrated Bidirectional 5-Level Isolated DC-DC Converter with 42.5% Efficiency and 170mW/mm <sup>2</sup> Transformer Power Density（10.1109/isscc49663.2026.11409225，Charles R. Sullivan）
- 剔除[已有（papers_extra.csv DOI）] 2026 JSSC A Fully Integrated, Bidirectional, Isolated DC--DC Converter With Distributed 5-Level Driver and Multi-Winding Transformer（10.1109/jssc.2026.3731154，Charles R. Sullivan）
- 剔除[已有（papers_extra.csv DOI）] 2026 JSSC Cygnus: A Heterogeneous Octa-Core RISC-V Vector Processor for Digital Signal Processing Applications（10.1109/jssc.2026.3676416，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2026 ESSCIRC KODIAK: RVV Vector Processor Chiplet Featuring Outer-Product Matrix Engine, Chip-to-Chip Link, and UCIe Interface in Intel16（10.1109/esserc71398.2026.11782159，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2026 JSSC An Integrated Hybrid SC Converter With Capacitor-Assisted Dual-Inductor Output Filter for High Step-Down-Ratio Voltage Conversions（10.1109/jssc.2026.3753535，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2025 VLSI Cygnus: A 1 GHz Heterogeneous Octa-Core RISC-V Vector Processor for DSP（10.23919/vlsitechnologyandcir65189.2025.11075041，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2024 JSSC A High-Efficiency 40.68-MHz Single-Stage Dual-Output Regulating Rectifier With ZVS and Synchronous PFM Control for Wireless Powering（10.1109/jssc.2024.3360916，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2023 TCAS-I Second-Order Transimpedance Amplifiers in Mixer-First Receivers: Design for Optimum Blocker Tolerance（10.1109/tcsi.2023.3244925，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2023 ISSCC 30.9 A 90<sub>%</sub>-Efficiency 40.68MHz Single-Stage Dual-Output Regulating Rectifier with ZVS and Synchronous PFM Control for Wireless Powering（10.1109/isscc42615.2023.10067331，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2023 JSSC A 40.68-MHz Active Rectifier With Cycle-Based On-/Off-Delay Compensation for High-Current Biomedical Implants（10.1109/jssc.2022.3192523，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 JSSC An Eight-Core 1.44-GHz RISC-V Vector Processor in 16-nm FinFET（10.1109/jssc.2021.3118046，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2022 DAC Hammer（10.1145/3489517.3530672，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2022 JSSC Design and Analysis of an Electrical Balance Duplexer With Independent and Concurrent Dual-Band TX-RX Isolation（10.1109/jssc.2021.3135509，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2022 JSSC Envelope Tracking Supply Modulator with Trellis-Search-Based Switching and 160-MHz Capability（10.1109/jssc.2021.3128394，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2022 ISSCC A 2-5MHz Multiple DC Output Hybrid Boost Converter with Scalable CR Boosting Scheme Achievi 1 ng 91% Efficie 1 ncy at a Conversion Ratio of 12（10.1109/isscc42614.2022.9731710，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 ISSCC A 2.5-5MHz 87% Peak Efficiency 48V-to-1V Integrated Hybrid DC-DC Converter Adopting Ladder SC Network with Capacitor-Assisted Dual-Inductor Filtering（10.1109/isscc42614.2022.9731764，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 TCAS-II A Continuous-Time Sigma-Delta Modulator With Continuous-Time Delay-Based Integrator（10.1109/tcsii.2021.3127024，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 JSSC A Wide-Input-Range Low-Profile Adaptive Delay Compensated Hysteretic LED Driver With Enhanced Current Accuracy（10.1109/jssc.2022.3154371，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 ISCAS A 3<sup>rd</sup> Order CT-ΣΔ Modulator with a Hybrid Loop Filter Employing Passive and Continuous-Time Delay Based Integrators（10.1109/iscas48785.2022.9937919，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2022 ISCAS A 200mA-Load 0.62fs-FOM Active-Capacitor-Assisted Dual-loop Output Capacitorless Low-Dropout Regulator in Standard 65nm CMOS（10.1109/iscas48785.2022.9937523，Jin Liu）
- 剔除[已有（papers_extra.csv DOI）] 2021 ASP-DAC Mixed Precision Quantization for ReRAM-based DNN Inference Accelerators（10.1145/3394885.3431554，Kaushik Roy）
- 剔除[已有（papers_extra.csv DOI）] 2021 TPEL Unified Models for Coupled Inductors Applied to Multiphase PWM Converters（10.1109/tpel.2021.3088083，Charles R. Sullivan）
- 剔除[已有（papers_extra.csv DOI）] 2021 ISCAS Vertically Integrated Computing Labs Using Open-Source Hardware Generators and Cloud-Hosted FPGAs（10.1109/iscas51556.2021.9401515，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2021 ISSCC 4.3 An Eight-Core 1.44GHz RISC-V Vector Machine in 16nm FinFET（10.1109/isscc42613.2021.9365789，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2021 ESSCIRC A 16mm<sup>2</sup> 106.1 GOPS/W Heterogeneous RISC-V Multi-Core Multi-Accelerator SoC in Low-Power 22nm FinFET（10.1109/esscirc53450.2021.9567768，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2021 DAC Gemmini: Enabling Systematic Deep-Learning Architecture Evaluation via Full-Stack Integration（10.1109/dac18074.2021.9586216，Krste Asanovic）
- 剔除[已有（papers_extra.csv DOI）] 2021 RFIC An Electrical Balance Duplexer for FDD Radios that Isolates TX from RX Independently in Two Bands（10.1109/rfic51843.2021.9490459，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2021 CICC Envelope-Tracking Supply Modulator with Trellis Search-Based Switching and 160MHz Capability（10.1109/cicc51472.2021.9431477，Hooman Darabi）
- 剔除[已有（papers_extra.csv DOI）] 2021 CICC Coupled Inductors for Fast-Response High-Density Power Delivery: Discrete and Integrated（10.1109/cicc51472.2021.9431437，Charles R. Sullivan）
- 剔除[非研究条目（DAC Lightning Talk）] 2023 DAC Lightning Talk: A Perspective on Neuromorphic Computing（10.1109/dac56929.2023.10247997，Kaushik Roy）
- 剔除[非研究条目（Reply to Comments）] 2021 TCAS-I Reply to Comments on “Architectural Evolution of Integrated M-Phase High-Q Bandpass Filters”（10.1109/tcsi.2020.3042407，Hooman Darabi）

## 召回残余风险说明

- Roy、Jin Liu、Smith 主查询精确匹配末位靠后（808/988/995），且三人同名作者极多；本批以机构限定主查询 + 机构限定定向补召回对冲，定向组内相关篇均排在前列，但不保证全召回。合并时可再以 ORCID/OpenAlex author id 复查三人。
- Asanovic 主查询 total-results 88 全集已回、Darabi 精确匹配仅 11 篇且全在前 212 位，两人召回基本完整；Sullivan 机构限定版精确匹配末位第 169 位，基本完整。

## 入选清单（evidence_url = DOI 公开页；复核列：✓ = 逐 DOI 复核通过，待 = 待复核）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | DATE | Kaushik Roy | Late Breaking Results: Input Loss Curvature as a Predictor of Sample Vulnerability to Hardware-Noise | [10.23919/date69613.2026.11539272](https://doi.org/10.23919/date69613.2026.11539272) | 待 |
| 2026 | DATE | Kaushik Roy | MIRAGE:MRAM-Based Near ADC-Less Compute-In-Memory Macro for Deep Learning Acceleration | [10.23919/date69613.2026.11539274](https://doi.org/10.23919/date69613.2026.11539274) | 待 |
| 2026 | EDL | Kaushik Roy | Ferroelectric-Based Selector-Less In-Memory Computing in Capacitive Crossbars | [10.1109/led.2026.3748957](https://doi.org/10.1109/led.2026.3748957) | 待 |
| 2026 | SSCL | Kaushik Roy | HyFPCiM: A 65-nm 417- <i>μ</i> W Error-Sensitivity-Aware FP8 Compute-in-Memory Macro | [10.1109/lssc.2026.3688988](https://doi.org/10.1109/lssc.2026.3688988) | 待 |
| 2026 | TCAD | Kaushik Roy | 2D-ThermAl: Physics-Informed Framework for Thermal Analysis of Circuits Using Generative AI | [10.1109/tcad.2025.3642715](https://doi.org/10.1109/tcad.2025.3642715) | 待 |
| 2026 | TMECH | Joshua R. Smith | Bidirectional Electrostatic Clutch-Based Mechanical Multiplexer | [10.1109/tmech.2026.3762455](https://doi.org/10.1109/tmech.2026.3762455) | 待 |
| 2026 | TPEL | Charles R. Sullivan | MagNetX: Data-Driven Time-Domain Foundation Models for Power Magnetics in Transient | [10.1109/tpel.2026.3685464](https://doi.org/10.1109/tpel.2026.3685464) | 待 |
| 2026 | TPEL | Charles R. Sullivan | Power-via-Magnetics: Optimal Design for Ultrathin Vertical Multiphase Coupled Inductors | [10.1109/tpel.2026.3692067](https://doi.org/10.1109/tpel.2026.3692067) | 待 |
| 2025 | ASP-DAC | Kaushik Roy | HCiM: ADC-Less Hybrid Analog-Digital Compute in Memory Accelerator for Deep Learning Workloads | [10.1145/3658617.3697572](https://doi.org/10.1145/3658617.3697572) | 待 |
| 2025 | DAC | Kaushik Roy | TAXI: Traveling Salesman Problem Accelerator with X-bar-based Ising Macros Powered by SOT-MRAMs and Hierarchical Clustering | [10.1109/dac63849.2025.11132522](https://doi.org/10.1109/dac63849.2025.11132522) | 待 |
| 2025 | DATE | Kaushik Roy | Intelligent Sensing-to-Action for Robust Autonomy at the Edge: Opportunities and Challenges | [10.23919/date64628.2025.10993258](https://doi.org/10.23919/date64628.2025.10993258) | 待 |
| 2025 | ESSCIRC | Kaushik Roy | A 65nm 5 TOPS/W Digital CIM Accelerator with Reconfigurable Precision and Temporal Pipelining for Spiking Neural Networks | [10.1109/esserc66193.2025.11214115](https://doi.org/10.1109/esserc66193.2025.11214115) | 待 |
| 2025 | ISCAS | Kaushik Roy | AlphaBlend: Hardware-Algorithm Co-design with Mixed-Alphabet Set Multipliers for DNN Workloads | [10.1109/iscas56072.2025.11043242](https://doi.org/10.1109/iscas56072.2025.11043242) | 待 |
| 2025 | TCAS-I | Kaushik Roy | WAGONN: Weight Bit Agglomeration in Crossbar Arrays for Reduced Impact of Interconnect Resistance on DNN Inference Accuracy | [10.1109/tcsi.2025.3531758](https://doi.org/10.1109/tcsi.2025.3531758) | 待 |
| 2024 | DAC | Kaushik Roy | Ev-Edge: Efficient Execution of Event-based Vision Algorithms on Commodity Edge Platforms | [10.1145/3649329.3655966](https://doi.org/10.1145/3649329.3655966) | 待 |
| 2024 | DATE | Kaushik Roy | Unearthing the Potential of Spiking Neural Networks | [10.23919/date58400.2024.10546699](https://doi.org/10.23919/date58400.2024.10546699) | 待 |
| 2024 | TPEL | Charles R. Sullivan | Mini-LEGO CPU Voltage Regulator | [10.1109/tpel.2023.3337171](https://doi.org/10.1109/tpel.2023.3337171) | 待 |
| 2023 | CICC | Kaushik Roy | A 65 nm 1.4-6.7 TOPS/W Adaptive-SNR Sparsity-Aware CIM Core with Load Balancing Support for DL workloads | [10.1109/cicc57935.2023.10121243](https://doi.org/10.1109/cicc57935.2023.10121243) | 待 |
| 2023 | ISCAS | Kaushik Roy | Low-Power Real-Time Sequential Processing with Spiking Neural Networks | [10.1109/iscas46773.2023.10181703](https://doi.org/10.1109/iscas46773.2023.10181703) | 待 |
| 2023 | TCAS-I | Joshua R. Smith | A ±0.5-mV-Minimum-Input DC-DC Converter With Stepwise Adiabatic Gate-Drive and Efficient Timing Control for Thermoelectric Energy Harvesting | [10.1109/tcsi.2022.3219402](https://doi.org/10.1109/tcsi.2022.3219402) | 待 |
| 2023 | TED | Kaushik Roy | Interfacial Layer Engineering in Sub-5-nm HZO: Enabling Low-Temperature Process, Low-Voltage Operation, and High Robustness | [10.1109/ted.2023.3270397](https://doi.org/10.1109/ted.2023.3270397) | 待 |
| 2023 | TPEL | Charles R. Sullivan | Analysis and Experimental Investigation of High-Frequency Magnetic Flux Distribution in Mn-Zn Ferrite Cores | [10.1109/tpel.2022.3200954](https://doi.org/10.1109/tpel.2022.3200954) | 待 |
| 2023 | TPEL | Charles R. Sullivan | Core Energy Capacitance of NiZn Inductors | [10.1109/tpel.2022.3232477](https://doi.org/10.1109/tpel.2022.3232477) | 待 |
| 2023 | TPEL | Charles R. Sullivan | How MagNet: Machine Learning Framework for Modeling Power Magnetic Material Characteristics | [10.1109/tpel.2023.3309232](https://doi.org/10.1109/tpel.2023.3309232) | 待 |
| 2023 | TPEL | Charles R. Sullivan | Why MagNet: Quantifying the Complexity of Modeling Power Magnetic Material Characteristics | [10.1109/tpel.2023.3291084](https://doi.org/10.1109/tpel.2023.3291084) | 待 |
| 2023 | TVLSI | Kaushik Roy | X-Former: In-Memory Acceleration of Transformers | [10.1109/tvlsi.2023.3282046](https://doi.org/10.1109/tvlsi.2023.3282046) | 待 |
| 2022 | DAC | Kaushik Roy | A cross-layer approach to cognitive computing | [10.1145/3489517.3530642](https://doi.org/10.1145/3489517.3530642) | 待 |
| 2022 | DAC | Kaushik Roy | Efficiency attacks on spiking neural networks | [10.1145/3489517.3530443](https://doi.org/10.1145/3489517.3530443) | 待 |
| 2022 | DAC | Kaushik Roy | NAX | [10.1145/3489517.3530476](https://doi.org/10.1145/3489517.3530476) | 待 |
| 2022 | DATE | Kaushik Roy | HyperX: A Hybrid RRAM-SRAM partitioned system for error recovery in memristive Xbars | [10.23919/date54114.2022.9774549](https://doi.org/10.23919/date54114.2022.9774549) | 待 |
| 2022 | DATE | Kaushik Roy | Towards ADC-Less Compute-In-Memory Accelerators for Energy Efficient Deep Learning | [10.23919/date54114.2022.9774573](https://doi.org/10.23919/date54114.2022.9774573) | 待 |
| 2022 | ICCAD | Kaushik Roy | Design Space and Memory Technology Co-Exploration for In-Memory Computing Based Machine Learning Accelerators | [10.1145/3508352.3549453](https://doi.org/10.1145/3508352.3549453) | 待 |
| 2022 | ISCAS | Jin Liu | A Diode-Based D-2D DAC Architecture with Leakage Current Compensation for Ultra-low Power Application | [10.1109/iscas48785.2022.9937958](https://doi.org/10.1109/iscas48785.2022.9937958) | 待 |
| 2022 | TCAD | Kaushik Roy | Neuro-Ising: Accelerating Large-Scale Traveling Salesman Problems via Graph Neural Network Guided Localized Ising Solvers | [10.1109/tcad.2022.3164330](https://doi.org/10.1109/tcad.2022.3164330) | 待 |
| 2022 | TPEL | Charles R. Sullivan | Measurement Methods for High-Frequency Characterizations of Permeability, Permittivity, and Core Loss of Mn-Zn Ferrite Cores | [10.1109/tpel.2022.3189671](https://doi.org/10.1109/tpel.2022.3189671) | 待 |
| 2022 | TVLSI | Kaushik Roy | Compute-in-Memory Technologies and Architectures for Deep Learning Workloads | [10.1109/tvlsi.2022.3203583](https://doi.org/10.1109/tvlsi.2022.3203583) | 待 |
| 2022 | TVLSI | Kaushik Roy | On Noise Stability and Robustness of Adversarially Trained Networks on NVM Crossbars | [10.1109/tvlsi.2022.3193312](https://doi.org/10.1109/tvlsi.2022.3193312) | 待 |
| 2021 | DAC | Kaushik Roy | On the Intrinsic Robustness of NVM Crossbars Against Adversarial Attacks | [10.1109/dac18074.2021.9586202](https://doi.org/10.1109/dac18074.2021.9586202) | 待 |
| 2021 | DATE | Kaushik Roy | Exploring Spike-Based Learning for Neuromorphic Computing: Prospects and Perspectives | [10.23919/date51398.2021.9473964](https://doi.org/10.23919/date51398.2021.9473964) | 待 |
| 2021 | DATE | Kaushik Roy | Hybrid Analog-Spiking Long Short-Term Memory for Energy Efficient Computing on Edge Devices | [10.23919/date51398.2021.9473953](https://doi.org/10.23919/date51398.2021.9473953) | 待 |
| 2021 | SSCL | Kaushik Roy | A 35.5-127.2 TOPS/W Dynamic Sparsity-Aware Reconfigurable-Precision Compute-in-Memory SRAM Macro for Machine Learning | [10.1109/lssc.2021.3093354](https://doi.org/10.1109/lssc.2021.3093354) | 待 |
| 2021 | SSCL | Kaushik Roy | IMPULSE: A 65-nm Digital Compute-in-Memory Macro With Fused Weights and Membrane Potential for Spike-Based Sequential Learning Tasks | [10.1109/lssc.2021.3092727](https://doi.org/10.1109/lssc.2021.3092727) | 待 |
| 2021 | TCAD | Kaushik Roy | RxNN: A Framework for Evaluating Deep Neural Networks on Resistive Crossbars | [10.1109/tcad.2020.3000185](https://doi.org/10.1109/tcad.2020.3000185) | 待 |
| 2021 | TCAS-I | Kaushik Roy | Magnetoresistive Circuits and Systems: Embedded Non-Volatile Memory to Crossbar Arrays | [10.1109/tcsi.2021.3069682](https://doi.org/10.1109/tcsi.2021.3069682) | 待 |
| 2021 | TPEL | Charles R. Sullivan | Design Flexibility of a Modular Low-Loss High-Frequency Inductor Structure | [10.1109/tpel.2021.3076774](https://doi.org/10.1109/tpel.2021.3076774) | 待 |
