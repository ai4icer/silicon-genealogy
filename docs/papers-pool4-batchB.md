# 芯谱扩论文覆盖第四圈批次 B（Wentzloff / Afshari / Stojanovic / Alon / Niknejad / Sanders / F. Lee / Sengupta / Sen）

日期：2026-12-30。基线 commit a71e13d。本批只写 `data/papers_extra_pool4B.csv` 与本文件，未改主表/graph/site，未 commit/push。**按父任务催收指令提前收尾：主查询 9/9 学者完成，container 定向补充 35/48 组完成，逐 DOI 复核未做（全部待复核，见下）。**

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 2.7 秒，未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`。
  - 首轮 rows=1000：首个请求起连续 5 次 HTTP 429（每次硬停冷却 180 秒、约 15 分钟无进展后按催收指令终止该轮，0 篇采集）。改 rows=200 + mailto 参数后 9/9 一次成功、0 次 429（单探针 rows=5 亦 200，`x-rate-limit-limit: 3/1s`）；故本批召回上限为每人相关性前 200 条，精确匹配末位均在前 200 内（见下），但不保证全召回。
  - David D. Wentzloff：主查询返回 200，精确匹配 61（末位第 62 位），主查询顶会顶刊/专题候选 39，最终入选 31。
  - Ehsan Afshari：主查询返回 200，精确匹配 44（末位第 160 位），主查询顶会顶刊/专题候选 28，最终入选 27。
  - Vladimir Stojanovic：主查询返回 200，精确匹配 88（末位第 186 位），主查询顶会顶刊/专题候选 10，最终入选 19。
  - Elad Alon：主查询返回 200，精确匹配 11（末位第 165 位），主查询顶会顶刊/专题候选 8，最终入选 15。
  - Ali M. Niknejad：主查询返回 200，精确匹配 46（末位第 169 位），主查询顶会顶刊/专题候选 37，最终入选 50。
  - Seth R. Sanders：主查询返回 200，精确匹配 21（末位第 40 位），主查询顶会顶刊/专题候选 2，最终入选 3。
  - Fred C. Lee：主查询返回 200，精确匹配 49（末位第 72 位），主查询顶会顶刊/专题候选 24，最终入选 13。
  - Kaushik Sengupta：主查询返回 194，精确匹配 123（末位第 169 位），主查询顶会顶刊/专题候选 37，最终入选 35。
  - Shreyas Sen：主查询返回 200，精确匹配 122（末位第 131 位），主查询顶会顶刊/专题候选 70，最终入选 60。
- 召回补充：`query.container-title` 定向计划 48 组（ISSCC/JSSC/RFIC/CICC/TMTT/IMS/VLSI/DAC/TCAS/TVLSI/ESSCIRC/A-SSCC/TPEL/TIE/TIA/TVT/TSTE 等，rows=100），实际完成 35 组（Wentzloff 4、Afshari 6、Stojanovic 8、Alon 8、Niknejad 4、Sanders 5/7），候选 255→290 篇；**未完成：Sanders 的 TVLSI/TSTE、Fred C. Lee 5 组、Sengupta 6 组、Sen 4 组**（催收终止，未再查询）。补充轮 0 次 429。
- venue 口径（`docs/data-model.md` 六档）：入选 T1–T5——T1 JSSC/ISSCC/Nature Electronics/IEDM；T2 VLSI/DAC/CICC/ESSCIRC(ESSERC)/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；T3 TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；T4 TPEL/TIE/TVT/TWC/TCOM/TMC/ASP-DAC/OJ-SSCS/IEEE Sensors Journal；T5 其他 IEEE Transactions/Letters、MWSCAS/APCCAS/BCICTS 及 JESTPE。**T6 其他会议/期刊不入**（APEC/IECON/ISLPED/BioCAS 会议、Communications Engineering、ICC/MILCOM/CNS 等已剔除，见剔除清单；电源线 APEC 产出因此不在本批）。VLSI 只认 VLSI Technology and Circuits / Symposium on VLSI Circuits；年份取 Crossref published-print 优先、否则 issued。
- 目标作者精确匹配（given 首词 + family；Ali Niknejad/A. M. Niknejad、David Wentzloff、Fred Lee、Seth Sanders、Vladimir Stojanović 等变体有同组合著/机构证据，CSV 用 canonical 名）。排除 editorial/foreword/tutorial/erratum/author correction/综述 overview 等非研究论文。
- 消歧：Vladimir Stojanovic 同名控制方向作者（中国/塞尔维亚 fuzzy/control/Markov 圈）剔除 9 篇，入选为 Berkeley/Intel analog-wireline 圈；Ehsan Afshari Northeastern 电力方向同名剔除 1 篇，入选为 Michigan THz 圈；Fred C. Lee 入选篇合著圈为 Virginia Tech CPES（Qiang Li 等）且多篇 affiliation 明示 Virginia Tech；Shreyas Sen 入选为 Purdue human-body-communication/安全圈；其余学者姓名区分度高、合著圈与机构一致。
- 查重对照：`data/papers_extra.csv` + 全部 `data/papers_extra_pool*.csv`（待合并批次）+ `data/graph.json` papers + `data/cache/metadata.jsonl`，既有 DOI 3140 个、归一标题 3233 条、cache DOI 1161 个；标题 token Jaccard ≥0.92 模糊查重命中 0。
- topic 按标题关键词（PLL→wireline/optical→ADC/DAC→power→VCO/oscillator→transceiver/RF→sensor/reference→digital/EDA→device→analog/mixed-signal），未逐篇人工校订，ADC/DAC 类本批关键词命中 0。

## 限流与复核（待复核标注）

- Crossref 429：首轮 rows=1000 共 5 次 429（硬停冷却 180 秒/次，终止）；rows=200 主查询 9 请求 + 补充 35 请求 + 探针 1 请求均 200、0 次 429。未绕限流、未并发轰炸。
- **逐 DOI 复核：0/244 已做，244 篇全部待复核**（催收指令「不要再查询」下未跑 `works/{doi}` 复核轮）。CSV 字段直接来自 Crossref 主查询/补充查询返回的同一记录（title/container/年份/作者顺序），evidence_url = DOI 公开页；合并前须逐 DOI 复核标题/container/年份/作者顺序，并补完未完成补充组（Sanders TVLSI/TSTE、F. Lee、Sengupta、Sen）后再定版。
- Magpie 标注：开工时派 daily 组做消歧/venue 第二意见（仅公开学者姓名），实际命中 remote-magpie/amd/DeepSeek-V4.1-Flash 并报 HTTP 429（token_concurrency_rate_limit）失败、无产出、token 用量未返回；其后未重试。本批采集、消歧、分类、写作均由 Muse 本地完成。

## 候选 / 剔除 / 入选

- 候选（主查询+已完成补充，去 DOI 重复）：**290 篇**；入选 CSV：**244 篇**；剔除 46 篇。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。逐学者入选数之和大于入选总数（合著跨学者篇重复计数）。
- David D. Wentzloff：入选 31（venue RFIC 6、ISCAS 5、ISSCC 4、MWSCAS 3、JSSC 2、OJ-SSCS 2、SSCL 2、TCAS-I 2、CICC 1、ESSCIRC 1、TBioCAS 1、TCAS-II 1、TMTT 1；年份 2026 8、2025 3、2024 6、2023 5、2022 4、2021 5）。
- Ehsan Afshari：入选 27（venue TMTT 6、JSSC 5、CICC 4、TCAS-I 3、ESSCIRC 2、ISSCC 2、MWTL 2、IMS 1、OJ-SSCS 1、RFIC 1；年份 2026 4、2025 3、2024 6、2023 6、2022 3、2021 5）。
- Vladimir Stojanovic：入选 19（venue JSSC 4、VLSI 3、CICC 2、ESSCIRC 2、ISSCC 2、EDL 1、OJ-SSCS 1、SSCL 1、TBioCAS 1、TCAD 1、TED 1；年份 2026 2、2024 4、2023 4、2022 2、2021 7）。
- Elad Alon：入选 15（venue ISSCC 3、JSSC 3、ISCAS 2、TCAS-I 2、A-SSCC 1、ESSCIRC 1、TBioCAS 1、TCAS-II 1、VLSI 1；年份 2026 1、2024 1、2023 1、2022 6、2021 6）。
- Ali M. Niknejad：入选 50（venue JSSC 12、SSCL 7、TCAS-I 6、ISSCC 5、RFIC 5、TCAS-II 3、TMTT 3、TBioCAS 2、VLSI 2、A-SSCC 1、ESSCIRC 1、IMS 1、MWTL 1、OJ-SSCS 1；年份 2026 12、2025 14、2024 8、2023 2、2022 5、2021 9）。
- Seth R. Sanders：入选 3（venue TPEL 2、TPWRS 1；年份 2025 1、2024 1、2022 1）。
- Fred C. Lee：入选 13（venue TPEL 9、JESTPE 3、TIE 1；年份 2026 1、2023 2、2022 3、2021 7）。
- Kaushik Sengupta：入选 35（venue ISSCC 6、JSSC 6、MWTL 5、TBioCAS 3、TMTT 3、ESSCIRC 2、IMS 2、CICC 1、IEEE Sensors Journal 1、ISCAS 1、MWSCAS 1、Nature Electronics 1、OJ-SSCS 1、RFIC 1、TAP 1；年份 2026 6、2025 2、2024 7、2023 4、2022 7、2021 9）。
- Shreyas Sen：入选 60（venue IMS 8、CICC 7、TBME 7、OJ-SSCS 6、JSSC 5、DATE 4、ISCAS 4、MWTL 3、TCAD 3、ISSCC 2、MWSCAS 2、TCAS-II 2、ASP-DAC 1、DAC 1、ESSCIRC 1、TAP 1、TBioCAS 1、TCAS-I 1、TIM 1；年份 2026 12、2025 16、2024 4、2023 6、2022 10、2021 12）。

剔除清单：
- 剔除[DOI已有] PLL Fractional Spur’s Impact on FSK Spectrum and a Synthesizable ADPLL for a Bluetooth Transmitter（10.1109/jssc.2023.3236640）
- 剔除[DOI已有] A 480-Multiplication-Factor 13.2-to-17.3GHz Sub-Sampling PLL Achieving 6.6mW Power and -248.1 dB FoM Using a Proportionally Divided Charge Pump（10.1109/isscc42614.2022.9731760）
- 剔除[DOI已有] Open-Source Fully-Synthesizable ADPLL for a Bluetooth Low-Energy Transmitter in 12nm FinFET Technology（10.1109/rfic54546.2022.9863190）
- 剔除[DOI已有] An Automated and Process-Portable Generator for Phase-Locked Loop（10.1109/dac18074.2021.9586318）
- 剔除[DOI已有] Design Considerations for a Sub-25μW PLL with Multi-Phase Output and 1-450MHz Tuning Range（10.1109/iscas51556.2021.9401212）
- 剔除[venue误映射剔除:非TCOM(2023 IEEE Conference on Communications and Network Security (CNS))] RMDM: Using Random Meta-Atoms to Send Directional Misinformation to Eavesdroppers（10.1109/cns59707.2023.10288796）
- 剔除[venue误映射剔除:非TCOM(2024 IEEE International Conference on Communications Workshops (ICC Workshops))] NB-IoT Power-Saving Analysis with Wake-Up Signal and Wake-Up Receiver Implementation（10.1109/iccworkshops59551.2024.10615698）
- 剔除[venue误映射剔除:非TCOM(AEU - International Journal of Electronics and Communications)] Automated design flow for synthesizable ADPLL: From specification to GDS（10.1016/j.aeue.2024.155204）
- 剔除[venue误映射剔除:非TCOM(Communications Engineering)] Body-resonance: transmission line-like wireless links enabling high-speed wearable communication（10.1038/s44172-025-00533-z）
- 剔除[venue误映射剔除:非TCOM(Communications Engineering)] Electro-quasistatic and resonant cavity car body communication（10.1038/s44172-025-00405-6）
- 剔除[venue误映射剔除:非TCOM(Communications Engineering)] Human-structure and human-structure-human interaction in electro-quasistatic regime（10.1038/s44172-024-00333-x）
- 剔除[venue误映射剔除:非TCOM(Communications Engineering)] Sub-THz communication systems: pushing the capabilities of silicon（10.1038/s44172-025-00545-9）
- 剔除[venue误映射剔除:非TCOM(Communications Engineering)] Touchscreen communication (ToSCom): Electro-Quasistatic body communication during touch sensing（10.1038/s44172-025-00380-y）
- 剔除[venue误映射剔除:非TCOM(ICC 2026 - IEEE International Conference on Communications)] Energy-Efficient Digital Baseband Design for 3GPP Rel.19 5G NR LP-SS（10.1109/icc59461.2026.11587104）
- 剔除[venue误映射剔除:非TCOM(MILCOM 2025 - 2025 IEEE Military Communications Conference (MILCOM))] SPEAR+: Streaming-Based Multi-Channel SDR Implementation Using the RFSoC Platform（10.1109/milcom64451.2025.11310057）
- 剔除[口径外:BioCAS会议(非TBioCAS刊)] Bandwidth Enhancement Technique for Magnetic Dual Resonant Coupling for IMD Data Telemetry（10.1109/biocas67066.2025.00091）
- 剔除[口径外:BioCAS会议(非TBioCAS刊)] Characterization of Ring Resonators for Ultrasound Sensing in a 45 nm Monolithic SPCLO Process（10.1109/biocas61083.2024.10798151）
- 剔除[口径外:BioCAS会议(非TBioCAS刊)] Invited: Can Wi-R enable perpetual IoB nodes?（10.1109/biocas58349.2023.10388539）
- 剔除[口径外:BioCAS会议(非TBioCAS刊)] Material property based analysis of Electro-Quasistatic Human-Structure Interactions（10.1109/biocas58349.2023.10388748）
- 剔除[口径外:T6 APEC会议] Magnetic Integration of Four-Transformer Matrix with High Controllable Leakage Inductance using a Five-Leg Magnetic（10.1109/apec43599.2022.9773575）
- 剔除[口径外:T6 APEC会议] Design and Analysis of a High-frequency CLLC Resonant Converter with Medium Voltage insulation for Solid-State-Transformer（10.1109/apec42165.2021.9487101）
- 剔除[口径外:T6 APEC会议] Light Load Efficiency Improvement for CRM-Based Soft-Switching Three-Phase Inverter（10.1109/apec42165.2021.9487464）
- 剔除[口径外:T6 APEC会议] LLC Resonant Converter with 99% Efficiency for Data Center Server（10.1109/apec42165.2021.9487423）
- 剔除[口径外:T6 APEC会议] Modeling and Analysis of Current Mode and V2 Controls with Adaptive Voltage Positioning (AVP) Design（10.1109/apec42165.2021.9487371）
- 剔除[口径外:T6 APEC会议] Soft Start-up of Three Phase CLLC Converter Based on State Trajectory Control（10.1109/apec42165.2021.9487467）
- 剔除[口径外:T6 IECON会议] Modular Multilevel Converters—Part I: Modeling Based on State-Plane Analysis（10.1109/iecon49645.2022.9968698）
- 剔除[口径外:T6 IECON会议] Modular Multilevel Converters—Part II: Control Based on Decoupled Equivalent Circuit Model（10.1109/iecon49645.2022.9968705）
- 剔除[口径外:T6 ISLPED会议] A Technology-Agnostic Method for Digital LDO Synthesis and Layout Automation（10.1145/3665314.3670848）
- 剔除[同名异人:Afshari Northeastern电力方向] An Input-Series Output-Parallel Modular Three-Phase AC–AC Capacitive-Link Power Converter（10.1109/tpel.2021.3085873）
- 剔除[同名异人:Stojanovic控制方向] Asynchronous Fault Detection Observer for 2-D Markov Jump Systems（10.1109/tcyb.2021.3112699）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] ADP-Based Prescribed-Time Control for Nonlinear Time-Varying Delay Systems With Uncertain Parameters（10.1109/tase.2024.3389020）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Enhanced Control of Nonlinear Cyber-Physical Systems: A Higher-Order Relaxation Matrix-Based Convex Optimization Algorithm（10.1109/tase.2025.3584831）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Dynamic Event-Triggered Consensus Control for Interval Type-2 Fuzzy Multi-Agent Systems（10.1109/tcsi.2024.3371492）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Anti-disturbance state estimation for PDT-switched RDNNs utilizing time-sampling and space-splitting measurements（10.1016/j.cnsns.2024.107945）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Relaxed Model Predictive Control of T-S Fuzzy Systems via a New Switching-Type Homogeneous Polynomial Technique（10.1109/tfuzz.2024.3405078）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] An Optimal Iterative Learning Control Approach for Linear Systems With Nonuniform Trial Lengths Under Input Constraints（10.1109/tsmc.2022.3225381）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Fuzzy Fault Detection for Markov Jump Systems With Partly Accessible Hidden Information: An Event-Triggered Approach（10.1109/tcyb.2021.3050209）
- 剔除[同名异人:Stojanovic控制方向(中国/塞尔维亚圈)] Asynchronous Fault Detection for Interval Type-2 Fuzzy Nonhomogeneous Higher Level Markov Jump Systems With Uncertain Transition Probabilities（10.1109/tfuzz.2021.3086224）
- 剔除[非研究:Guest Editorial Introduction t] Guest Editorial Introduction to the Special Section on the 2023 IEEE International Solid-State Circuits Conference (ISSCC)（10.1109/jssc.2023.3311315）
- 剔除[非研究:Tutorial] Tutorial: Recent Circuit Advances for Resilience to Side-Channel Attacks（10.1109/isscc49657.2024.11007238）
- 剔除[非研究:Tutorial] Tutorial: Ultra-Low Power Wireless Receiver Design（10.1109/isscc42613.2021.11005739）
- 剔除[非研究:correction] Erratum to “Fundamental Analysis and Noise Modeling of Switched-Capacitor Converters as AC–AC Signal Amplifiers”（10.1109/tcsi.2026.3725995）
- 剔除[非研究:correction] Author Correction: Human-structure and human-structure-human interaction in electro-quasistatic regime（10.1038/s44172-025-00406-5）
- 剔除[非研究:foreword] Foreword（10.1109/peas58692.2023.10394913）
- 剔除[非研究:综述/邀请overview] High Frequency Resonant Converters: An Overview on the Magnetic Design and Control Methods（10.1109/jestpe.2020.3011166）
- 剔除[非研究:综述/邀请overview] Next Generation of Power Supplies—Design for Manufacturability（10.1109/jestpe.2020.3002857）

- venue 分布：JSSC 34、ISSCC 22、CICC 15、RFIC 13、TCAS-I 13、TMTT 13、IMS 12、ISCAS 12、MWTL 11、OJ-SSCS 11、TPEL 11、ESSCIRC 10、SSCL 9、TBioCAS 9、TBME 7、TCAS-II 7、MWSCAS 6、VLSI 6、DATE 4、TCAD 4、JESTPE 3、TAP 2、A-SSCC 1、ASP-DAC 1、DAC 1、EDL 1、IEEE Sensors Journal 1、Nature Electronics 1、TED 1、TIE 1、TIM 1、TPWRS 1。
- 年份分布：2026 46、2025 39、2024 34、2023 29、2022 40、2021 56。
- tier 分布：T2 88、T1 57、T3 54、T4 25、T5 20。
- topic 分布：transceiver/RF 118、analog/mixed-signal 54、power 25、sensor/reference 21、VCO/oscillator 10、digital/EDA 6、wireline/optical 5、PLL 3、device 2。
- 注：Sanders（3 篇）与 Fred C. Lee（21 篇）主力 venue 含 APEC/ECCE 等 T6 会议且补充组未跑完，覆盖明显不全；Alon/Stojanovic 主查询精确匹配稀疏、靠补充组补至 15/21 篇，仍可能漏检；Sen/Sengupta 补充组未跑。以上均待补查轮次。

## 作者名归一

共 31 处（目标作者变体对齐 canonical 名）：
- Ali Niknejad → Ali M. Niknejad（17 处）
- David Wentzloff → David D. Wentzloff（5 处）
- Vladimir Stojanović → Vladimir Stojanovic（5 处）
- Fred Lee → Fred C. Lee（2 处）
- Seth Sanders → Seth R. Sanders（1 处）
- Fred. C. Lee → Fred C. Lee（1 处）

## 入选清单（evidence_url = DOI 公开页；复核列：待 = 逐 DOI 复核未做）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | CICC | Sen | A 31.1 pJ/b Human Body Communication Transmitter with Standard-basis CDMA for Multi-Node IoB Systems | [10.1109/cicc65509.2026.11509582](https://doi.org/10.1109/cicc65509.2026.11509582) | 待 |
| 2026 | CICC | Sengupta | AI-enabled RFIC | [10.1109/cicc65509.2026.11509583](https://doi.org/10.1109/cicc65509.2026.11509583) | 待 |
| 2026 | ISSCC | Sengupta | 5.3 SPARTA: A Scalable, Programmable and Active mm-Wave Dual-Surface Reflect/Transmit Array with Integrated Gain and Phase Control Allowing Bidirectional Signal Routing Capability for Robust and Reconfigurable mm-Wave Networks at 60GHz | [10.1109/isscc49663.2026.11409017](https://doi.org/10.1109/isscc49663.2026.11409017) | 待 |
| 2026 | ISSCC | Stojanovic | A 212Gb/s/λ 0.91pJ/b Direct-Drive O-Band Monolithic Coherent Transmitter Based on Carrier-Injection-Mode Mach-Zehnder Modulator | [10.1109/isscc49663.2026.11409273](https://doi.org/10.1109/isscc49663.2026.11409273) | 待 |
| 2026 | ISSCC | Sengupta | AI-Enabled End-to-End Design in RFICs with Controllable Architectural Style from 'Classical' to 'Non-Intuitive' for mm-Wave/sub-THz LNAs | [10.1109/isscc49663.2026.11409170](https://doi.org/10.1109/isscc49663.2026.11409170) | 待 |
| 2026 | JSSC | Sen | A 1.87-TELOPS/W 3-D Ising Machine for Accelerated Quantum Monte Carlo With Reconfigurability Using CMOS p-Bits | [10.1109/jssc.2026.3699984](https://doi.org/10.1109/jssc.2026.3699984) | 待 |
| 2026 | JSSC | Niknejad | A 138 Gb/s D-Band 2-D Scalable Transceiver Array With On-Chip Antennas Achieving Sub-1-pJ/b Efficiency in 28-nm Bulk CMOS | [10.1109/jssc.2026.3704818](https://doi.org/10.1109/jssc.2026.3704818) | 待 |
| 2026 | JSSC | Sen | A 54- $\mu$ W Design-Agnostic Clock, Voltage, and EM-Pulse Fault-Injection Attack Detection Using Time-to-Voltage Conversion | [10.1109/jssc.2026.3655593](https://doi.org/10.1109/jssc.2026.3655593) | 待 |
| 2026 | JSSC | Stojanovic | A Direct-Drive Monolithic O-Band Coherent Transmitter Based on Carrier-Injection Mode Mach–Zehnder Modulator | [10.1109/jssc.2026.3742216](https://doi.org/10.1109/jssc.2026.3742216) | 待 |
| 2026 | JSSC | Niknejad | A Performance Comparison Between W-Band Sequential and Doherty Power Amplifiers for Power Back-Off Efficiency Improvement | [10.1109/jssc.2026.3708783](https://doi.org/10.1109/jssc.2026.3708783) | 待 |
| 2026 | JSSC | Niknejad | Design and Implementation of a 200-GHz 200-Pixel 2-D Near-Field Imager | [10.1109/jssc.2025.3644751](https://doi.org/10.1109/jssc.2025.3644751) | 待 |
| 2026 | JSSC | Sengupta | Integrated Low-Power Self-Coherent Kramers--Kronig Millimeter-Wave Receiver With Nonlinear Analog and Mixed-Signal Computing | [10.1109/jssc.2026.3720585](https://doi.org/10.1109/jssc.2026.3720585) | 待 |
| 2026 | JSSC | Sen | TD-dAJC: A 100 MS/s 2 pJ/Pixel Time-Domain Weight and Integrating-MAC-Based Direct Analog to MJPEG Compression for Video Sensor Nodes | [10.1109/jssc.2026.3712196](https://doi.org/10.1109/jssc.2026.3712196) | 待 |
| 2026 | MWSCAS | Wentzloff | A 2.4GHz 51.5μW Receiver Using On-Chip Double-Sideband Generation and Phase Noise Cancellation | [10.1109/mwscas67364.2026.11680606](https://doi.org/10.1109/mwscas67364.2026.11680606) | 待 |
| 2026 | MWSCAS | Wentzloff | A Novel Differential AC-AC Charge Pump Surpassing the Fibonacci Gain per Capacitor Limit | [10.1109/mwscas67364.2026.11680907](https://doi.org/10.1109/mwscas67364.2026.11680907) | 待 |
| 2026 | MWSCAS | Wentzloff | Passive ED Modeling and Temperature Characterization of an ED-First Wake-Up Receiver | [10.1109/mwscas67364.2026.11680674](https://doi.org/10.1109/mwscas67364.2026.11680674) | 待 |
| 2026 | MWTL | Afshari | A 241--271 GHz Sparse MIMO Radar With Antenna-Integrated Transmitter and Receiver Chips | [10.1109/lmwt.2026.3683375](https://doi.org/10.1109/lmwt.2026.3683375) | 待 |
| 2026 | MWTL | Afshari | Beyond Imaging: A 256-GHz Superheterodyne FMCW Radar System for 3-D Imaging and Micro-Doppler-Based Sound Reconstruction | [10.1109/lmwt.2026.3672558](https://doi.org/10.1109/lmwt.2026.3672558) | 待 |
| 2026 | MWTL | Sengupta | RISCAM: A 576-Element 2-D Scalable Reconfigurable Intelligent Surface With Multibeam RF Camera at X-Band for ISAC | [10.1109/lmwt.2026.3676082](https://doi.org/10.1109/lmwt.2026.3676082) | 待 |
| 2026 | OJ-SSCS | Sen | A 50-Mb/s Human Body Communication Receiver With 0.7-pJ/b Front-End and Integrating Clock-Data Recovery in 65-nm CMOS | [10.1109/ojsscs.2026.3727553](https://doi.org/10.1109/ojsscs.2026.3727553) | 待 |
| 2026 | OJ-SSCS | Sen | A Clockless Wake-Up Receiver and Crystal-Less Clock Recovery Architecture for ULP EQS-HBC Nodes | [10.1109/ojsscs.2026.3724807](https://doi.org/10.1109/ojsscs.2026.3724807) | 待 |
| 2026 | OJ-SSCS | Wentzloff | A Nanowatt 2.44-GHz Angle-of-Arrival Detection Receiver Using Time-Interleaved Signal Combining | [10.1109/ojsscs.2026.3758154](https://doi.org/10.1109/ojsscs.2026.3758154) | 待 |
| 2026 | OJ-SSCS | Sen | e-NFC: A Hardware-Enforced Mutual Authentication Architecture for ULP Wearables Using Capacitive EQS-HBC | [10.1109/ojsscs.2026.3687843](https://doi.org/10.1109/ojsscs.2026.3687843) | 待 |
| 2026 | OJ-SSCS | Afshari | Oscillator Phase-Noise Theory: A Generalized Impulse Sensitivity Function Framework | [10.1109/ojsscs.2026.3744588](https://doi.org/10.1109/ojsscs.2026.3744588) | 待 |
| 2026 | RFIC | Niknejad | A 37–43 GHz VSWR-Resilient Load-Isolated Doherty Power Amplifier Achieving 26% Average PAE at 36 Gb/s in 45-nm SOI CMOS | [10.1109/rfic70222.2026.11602207](https://doi.org/10.1109/rfic70222.2026.11602207) | 待 |
| 2026 | RFIC | Wentzloff | A 533µW Fast Duty-Cycled Pulsed-Lo Beam-Steering Receiver | [10.1109/rfic70222.2026.11602301](https://doi.org/10.1109/rfic70222.2026.11602301) | 待 |
| 2026 | RFIC | Niknejad | A 60GHz LNA and PA Achieving 5dB NF and 35.6% Peak PAE in a Gate-All-Around (GAA) CMOS Process with Backside Power Delivery | [10.1109/rfic70222.2026.11602390](https://doi.org/10.1109/rfic70222.2026.11602390) | 待 |
| 2026 | SSCL | Wentzloff | A Low-Power 10 Mbps Squaring-First UWB Receiver Using Frequency Hopping and Two-Tone Modulation | [10.1109/lssc.2026.3716852](https://doi.org/10.1109/lssc.2026.3716852) | 待 |
| 2026 | TBME | Sen | Biophysical Circuit Modeling of Electro-Quasistatic Multi-Human Body Communication | [10.1109/tbme.2025.3631139](https://doi.org/10.1109/tbme.2025.3631139) | 待 |
| 2026 | TBME | Sen | Effect of Nearby Metals on Electro-Quasistatic Human Body Communication | [10.1109/tbme.2025.3616233](https://doi.org/10.1109/tbme.2025.3616233) | 待 |
| 2026 | TBioCAS | Sen | A Fast-Charging Inductive-Capacitive Dual-Mode Orthogonal Orientation-Independent Switched-Mode Wireless Power Transfer System for Battery-Less Implantable Medical Devices in 65 nm CMOS | [10.1109/tbcas.2026.3680951](https://doi.org/10.1109/tbcas.2026.3680951) | 待 |
| 2026 | TBioCAS | Niknejad | Mm-Wave CMOS Biosensor With Integrated Dielectrophoresis for Single-Cell Detection and Characterization | [10.1109/tbcas.2025.3641977](https://doi.org/10.1109/tbcas.2025.3641977) | 待 |
| 2026 | TBioCAS | Alon | MRDust: Wireless Implant Data Uplink & Localization via Magnetic Resonance Image Modulation | [10.1109/tbcas.2025.3598682](https://doi.org/10.1109/tbcas.2025.3598682) | 待 |
| 2026 | TCAS-I | Niknejad | A D-Band ISAC Receiver With Sliding-Notch Filtering for Simultaneous FMCW Radar and OFDM Communication | [10.1109/tcsi.2026.3722778](https://doi.org/10.1109/tcsi.2026.3722778) | 待 |
| 2026 | TCAS-I | Sen | Analysis of Shunt LDO With Physical Security to Power/EM Side-Channel Attacks | [10.1109/tcsi.2026.3659934](https://doi.org/10.1109/tcsi.2026.3659934) | 待 |
| 2026 | TCAS-I | Niknejad | Beam Squint Analysis and Mitigation Using Spatial IDFT for Massive Wideband Arrays | [10.1109/tcsi.2026.3672668](https://doi.org/10.1109/tcsi.2026.3672668) | 待 |
| 2026 | TCAS-I | Wentzloff | Fundamental Analysis and Noise Modeling of Switched-Capacitor Converters as AC–AC Signal Amplifiers | [10.1109/tcsi.2026.3664741](https://doi.org/10.1109/tcsi.2026.3664741) | 待 |
| 2026 | TCAS-I | Niknejad | Spatial-to-Spectral Harmonic-Modulated Arrays for 6G Multi-Beam MIMO | [10.1109/tcsi.2026.3746185](https://doi.org/10.1109/tcsi.2026.3746185) | 待 |
| 2026 | TCAS-I | Niknejad | Theoretical Studies of Sub-THz Active Split-Ring Resonators for Near-Field Imaging | [10.1109/tcsi.2026.3685973](https://doi.org/10.1109/tcsi.2026.3685973) | 待 |
| 2026 | TCAS-II | Niknejad | A Comprehensive High-to-Low Delay Model for NCFET Circuits | [10.1109/tcsii.2026.3665021](https://doi.org/10.1109/tcsii.2026.3665021) | 待 |
| 2026 | TCAS-II | Niknejad | Frequency Stabilization of a 100-GHz VCO Using Resonator-Locked Loops in CMOS 28-nm | [10.1109/tcsii.2026.3660877](https://doi.org/10.1109/tcsii.2026.3660877) | 待 |
| 2026 | TIM | Sen | Systematic Measurement and Characterization of Channel Variability in Body-Resonance Human Body Communication | [10.1109/tim.2026.3731787](https://doi.org/10.1109/tim.2026.3731787) | 待 |
| 2026 | TMTT | Afshari | A 220-GHz BiCMOS Wireless Coherent Transmitter Using Free-Running Oscillators and Kramers–Kronig Technique | [10.1109/tmtt.2025.3637188](https://doi.org/10.1109/tmtt.2025.3637188) | 待 |
| 2026 | TMTT | Sengupta | A 24 × 24 X-Band Reconfigurable Intelligent Surface With Integrated 13-Beam Radio Frequency Camera for Angle-of-Arrival Estimation | [10.1109/tmtt.2026.3748053](https://doi.org/10.1109/tmtt.2026.3748053) | 待 |
| 2026 | TMTT | Wentzloff | A Blocker-Tolerant 5G NR LP-WUS Receiver | [10.1109/tmtt.2026.3654902](https://doi.org/10.1109/tmtt.2026.3654902) | 待 |
| 2026 | TPEL | F. Lee | Prediction and Mitigation of DM Noise From Magnetic Couplings in PFC Converters | [10.1109/tpel.2026.3666178](https://doi.org/10.1109/tpel.2026.3666178) | 待 |
| 2025 | CICC | Sen | A 54μW Design-Agnostic Clock, Voltage, and EM-Pulse Fault-Injection Attack Detection Using Time-to-Voltage Conversion | [10.1109/cicc63670.2025.10983804](https://doi.org/10.1109/cicc63670.2025.10983804) | 待 |
| 2025 | CICC | Sen | TD-dAJC: A 2pJ/Pixel Time-Domain Weight and Integrating-MAC Based Direct-Analog-to-MJPEG Compression for Video Sensor Nodes | [10.1109/cicc63670.2025.10982732](https://doi.org/10.1109/cicc63670.2025.10982732) | 待 |
| 2025 | ESSCIRC | Sen | A 50Mbps 0.7pJ/bit Receiver with Integrating Clock-Data-Recovery Using Body-Resonance HBC for AR/VR and Wearable-AI Nodes | [10.1109/esserc66193.2025.11214063](https://doi.org/10.1109/esserc66193.2025.11214063) | 待 |
| 2025 | ESSCIRC | Wentzloff | An Ultra-Low Power 8-PSK Receiver with Phase-Frequency Error Cancellation Using DSB Modulation | [10.1109/esserc66193.2025.11214028](https://doi.org/10.1109/esserc66193.2025.11214028) | 待 |
| 2025 | IMS | Sen | 60 Mbps Time-Domain Video Transfer Using Body Communication | [10.1109/ims40360.2025.11103885](https://doi.org/10.1109/ims40360.2025.11103885) | 待 |
| 2025 | IMS | Sen | Body-Resonance Human Body Powering | [10.1109/ims40360.2025.11103890](https://doi.org/10.1109/ims40360.2025.11103890) | 待 |
| 2025 | IMS | Sen | Enhanced Channel Capacity Underwater Multi-Diver Communication with Dual-Resonant Magnetoquasistatic Coupling | [10.1109/ims40360.2025.11104046](https://doi.org/10.1109/ims40360.2025.11104046) | 待 |
| 2025 | ISCAS | Wentzloff | A 1/10 DTC Range Reduction Technique in a Fractional-N MDLL Using a Reference Triggered Ring Oscillator | [10.1109/iscas56072.2025.11043798](https://doi.org/10.1109/iscas56072.2025.11043798) | 待 |
| 2025 | ISCAS | Sen | A Real-Time Memory-Less In-Sensor Time-Domain Convolution Processor with Programmable Kernel for Feature Extraction | [10.1109/iscas56072.2025.11043165](https://doi.org/10.1109/iscas56072.2025.11043165) | 待 |
| 2025 | ISCAS | Sengupta | AI-enabled RF-to-THz IC Design Space Discovery and Inverse Design Flow | [10.1109/iscas56072.2025.11043998](https://doi.org/10.1109/iscas56072.2025.11043998) | 待 |
| 2025 | ISCAS | Sen | Measurement and Analysis of System Parameter Effects on Noise in EEG Systems | [10.1109/iscas56072.2025.11044252](https://doi.org/10.1109/iscas56072.2025.11044252) | 待 |
| 2025 | ISSCC | Niknejad | 20.10 A 200GHz 200-Pixel 2D Near-Field Imager for Biomedical Applications | [10.1109/isscc49661.2025.10904598](https://doi.org/10.1109/isscc49661.2025.10904598) | 待 |
| 2025 | ISSCC | Sen | 20.11 A Crystal-Less BodyID with an Asynchronous Clockless Leakage-Powered Wake-Up Receiver and Over-the-Channel Clock Recovery | [10.1109/isscc49661.2025.10904648](https://doi.org/10.1109/isscc49661.2025.10904648) | 待 |
| 2025 | ISSCC | Sengupta | 25.3 AI-Enabled Design Space Discovery and End-to-End Synthesis for RFICs with Reinforcement Learning and Inverse Methods Demonstrating mm-Wave/sub-THz PAs Between 30 and 120GHz | [10.1109/isscc49661.2025.10904600](https://doi.org/10.1109/isscc49661.2025.10904600) | 待 |
| 2025 | ISSCC | Niknejad | 9.2 A 400MHz Symbol-Power-Tracking (SPT) Supply Modulator with SPT-Adaptive-Biasing Network Supporting 5G FR2 CMOS PA | [10.1109/isscc49661.2025.10904614](https://doi.org/10.1109/isscc49661.2025.10904614) | 待 |
| 2025 | ISSCC | Niknejad | A 3x3.3mm Configurable y Photon Spectrometer for Precision Radioguided Cancer Resection | [10.1109/isscc49661.2025.10904503](https://doi.org/10.1109/isscc49661.2025.10904503) | 待 |
| 2025 | JSSC | Niknejad | A Symbol-Based Power-Tracking Supply Modulator Integrated With a 28-GHz CMOS PA for 5G FR2 | [10.1109/jssc.2025.3606814](https://doi.org/10.1109/jssc.2025.3606814) | 待 |
| 2025 | JSSC | Afshari | Broadband Harmonic-Assisted Power and Efficiency Enhancement in a 174–232-GHz SiGe Voltage-Controlled Oscillator | [10.1109/jssc.2024.3494538](https://doi.org/10.1109/jssc.2024.3494538) | 待 |
| 2025 | JSSC | Niknejad | Single-X-Ray Sensitive Energy-Binning Dosimeter for Closed-Loop Cancer External-Beam Radiotherapy | [10.1109/jssc.2025.3529848](https://doi.org/10.1109/jssc.2025.3529848) | 待 |
| 2025 | JSSC | Niknejad | Wideband High-Gain Amplifiers in 45-nm CMOS SOI Operating at 0.56f max: An Analytical Approach on Reversed Feedback Amplifiers | [10.1109/jssc.2025.3554814](https://doi.org/10.1109/jssc.2025.3554814) | 待 |
| 2025 | MWSCAS | Sen | The Circuit Model for Electro-Quasistatic Human Body Communication | [10.1109/mwscas53549.2025.11244535](https://doi.org/10.1109/mwscas53549.2025.11244535) | 待 |
| 2025 | OJ-SSCS | Sen | ATC-Tx: A 21.9 pJ/Sa 110 μ W Direct Pixel-to-PWM Converter and Time-Domain Body Communication Transmitter for Video Sensor Nodes | [10.1109/ojsscs.2025.3642795](https://doi.org/10.1109/ojsscs.2025.3642795) | 待 |
| 2025 | OJ-SSCS | Sen | Exploiting Clock-Slew Dependent Variability in CMOS Digital Circuits Toward Power and EMSCA Resilience | [10.1109/ojsscs.2025.3610567](https://doi.org/10.1109/ojsscs.2025.3610567) | 待 |
| 2025 | OJ-SSCS | Sen | R-STELLAR: A Resilient Synthesizable Signature Attenuation SCA Protection on AES-256 With Built-In Attack-on-Countermeasure Detection | [10.1109/ojsscs.2025.3571334](https://doi.org/10.1109/ojsscs.2025.3571334) | 待 |
| 2025 | RFIC | Niknejad | A 10 to 40 GHz Stacked Push-pull Class-B Power Amplifier in 45-nm CMOS SOI with 20.4 dBm P SAT and Continuously Supporting 72 Gb/s 64-QAM and 10 Gb/s 1024-QAM Signals | [10.1109/rfic61188.2025.11082830](https://doi.org/10.1109/rfic61188.2025.11082830) | 待 |
| 2025 | RFIC | Niknejad | A 140GHz FMCW Radar with 22dB Wideband RF-Domain Multipath Self-Interference Cancellation in 28nm CMOS | [10.1109/rfic61188.2025.11082831](https://doi.org/10.1109/rfic61188.2025.11082831) | 待 |
| 2025 | RFIC | Wentzloff | A 742μW -94.5dBm Sensitivity 5G-NR Wake-Up Receiver | [10.1109/rfic61188.2025.11082949](https://doi.org/10.1109/rfic61188.2025.11082949) | 待 |
| 2025 | SSCL | Niknejad | A 1.54 pJ/b 80 Gb/s D-Band 2-D Scalable Transceiver Array With On-Chip Antennas in 28-nm Bulk CMOS | [10.1109/lssc.2025.3539228](https://doi.org/10.1109/lssc.2025.3539228) | 待 |
| 2025 | SSCL | Niknejad | A 200 GHz Wideband and Low-Power Direct-Downconversion Receiver Element in 16 nm FinFET Technology | [10.1109/lssc.2025.3626442](https://doi.org/10.1109/lssc.2025.3626442) | 待 |
| 2025 | SSCL | Niknejad | A 23–28-GHz Doherty Power Amplifier With a PVT Insensitive Power Detection for Adaptive Biasing | [10.1109/lssc.2025.3528055](https://doi.org/10.1109/lssc.2025.3528055) | 待 |
| 2025 | SSCL | Niknejad | A Sub-THz Harmonic Recycling Single-Stage Frequency Quadrupler in CMOS 28-nm Technology | [10.1109/lssc.2025.3527533](https://doi.org/10.1109/lssc.2025.3527533) | 待 |
| 2025 | TAP | Sen | Enhancing Physical Security of Body Resonance Human Body Communication | [10.1109/tap.2025.3614897](https://doi.org/10.1109/tap.2025.3614897) | 待 |
| 2025 | TBME | Sen | Biophysical Modeling of Capacitive Electro-Quasistatic Human Body Powering | [10.1109/tbme.2025.3547738](https://doi.org/10.1109/tbme.2025.3547738) | 待 |
| 2025 | TBioCAS | Niknejad | Configurable γ Photon Spectrometer to Enable Precision Radioguided Tumor Resection | [10.1109/tbcas.2025.3625580](https://doi.org/10.1109/tbcas.2025.3625580) | 待 |
| 2025 | TCAD | Sen | Approximate DCT and Quantization Techniques for Energy-Constrained Image Sensors | [10.1109/tcad.2024.3434333](https://doi.org/10.1109/tcad.2024.3434333) | 待 |
| 2025 | TMTT | Afshari | A 242-267 GHz Bistatic Superheterodyne Radar System for Precision Terahertz Sensing and Imaging in 65-nm CMOS | [10.1109/tmtt.2025.3548036](https://doi.org/10.1109/tmtt.2025.3548036) | 待 |
| 2025 | TMTT | Afshari | A 360 GHz Wideband CMOS Autodyne FMCW Radar: Theory and Implementation | [10.1109/tmtt.2025.3543335](https://doi.org/10.1109/tmtt.2025.3543335) | 待 |
| 2025 | TMTT | Niknejad | A Broadband K- and Ka-Band Power Amplifier in Bulk Digital 28-nm CMOS | [10.1109/tmtt.2025.3587002](https://doi.org/10.1109/tmtt.2025.3587002) | 待 |
| 2025 | TPEL | Sanders | Generalized Averaged Modeling of Capacitor Voltage Balancing Dynamics in Flying Capacitor Multilevel Converters | [10.1109/tpel.2025.3590064](https://doi.org/10.1109/tpel.2025.3590064) | 待 |
| 2024 | CICC | Sen | A 65nm 21.9pJ/Sa Pixel to PWM Conversion SoC with Time-domain Body Communication for ULP Body-Worn Video Sensor Nodes with Distributed Real-Time Inference | [10.1109/cicc60959.2024.10528984](https://doi.org/10.1109/cicc60959.2024.10528984) | 待 |
| 2024 | DAC | Sen | Invited: Human-Inspired Distributed Wearable AI | [10.1145/3649329.3663513](https://doi.org/10.1145/3649329.3663513) | 待 |
| 2024 | IMS | Niknejad | A Fully-Passive 4-Channel RF Beamformer with Ultra-Low Insertion Loss at 12GHz X/Ku-Band for Low-Power Applications in 28nm CMOS | [10.1109/ims40175.2024.10600253](https://doi.org/10.1109/ims40175.2024.10600253) | 待 |
| 2024 | IMS | Sengupta | A Millimeter-Wave Low-Loss On-Chip Filter Design Using a Wideband Synthesis Method in 90-nm SiGe BiCMOS Process | [10.1109/ims40175.2024.10600430](https://doi.org/10.1109/ims40175.2024.10600430) | 待 |
| 2024 | IMS | Sengupta | IMS Deep Learning Enabled Generalized Synthesis of Multi-Port Electromagnetic Structures and Circuits for mmWave Power Amplifiers | [10.1109/ims40175.2024.10600352](https://doi.org/10.1109/ims40175.2024.10600352) | 待 |
| 2024 | IMS | Sen | Wearable Human Body Communication Channel Measurements in the Body Resonance Regime | [10.1109/ims40175.2024.10600223](https://doi.org/10.1109/ims40175.2024.10600223) | 待 |
| 2024 | ISCAS | Wentzloff | A 1.41µW Motion Sensing Front-End for Passive Infrared Sensors | [10.1109/iscas58744.2024.10557971](https://doi.org/10.1109/iscas58744.2024.10557971) | 待 |
| 2024 | ISCAS | Alon | A 24.6-29.6GHz Hybrid Sub-Sampling PLL with Tri-State Integral Path Achieving 44fs Jitter and -254.8dB FOM in 28nm CMOS | [10.1109/iscas58744.2024.10558449](https://doi.org/10.1109/iscas58744.2024.10558449) | 待 |
| 2024 | ISCAS | Wentzloff | A Capacitor-less Hybrid LDO for Low Frequency Supply Noise Suppression Achieving 99.87% Efficiency and 3.32ps Response Time in 65nm | [10.1109/iscas58744.2024.10558242](https://doi.org/10.1109/iscas58744.2024.10558242) | 待 |
| 2024 | ISCAS | Wentzloff | A Fully Integrated NB-IoT Wake-Up Receiver Utilizing An Optimized OFDM 12-Point FFT Wake-Up Engine | [10.1109/iscas58744.2024.10558577](https://doi.org/10.1109/iscas58744.2024.10558577) | 待 |
| 2024 | ISSCC | Sengupta | 12.2 A mm-Wave/Sub-THz Synthesizer-Free Coherent Receiver with Phase Reconstruction Through Mixed-Signal Kramer-Kronig Processing | [10.1109/isscc49657.2024.10454512](https://doi.org/10.1109/isscc49657.2024.10454512) | 待 |
| 2024 | ISSCC | Stojanovic/Niknejad | 17.3 A Fully Wireless, Miniaturized, Multicolor Fluorescence Image Sensor Implant for Real-Time Monitoring in Cancer Therapy | [10.1109/isscc49657.2024.10454380](https://doi.org/10.1109/isscc49657.2024.10454380) | 待 |
| 2024 | ISSCC | Afshari | 24.4 Sub-THz Ruler: Spectral Bistability in a 235GHz Self-Injection-Locked Oscillator for Agile and Unambiguous Ranging | [10.1109/isscc49657.2024.10454370](https://doi.org/10.1109/isscc49657.2024.10454370) | 待 |
| 2024 | JSSC | Niknejad | A 200-GHz Power Amplifier With 18.7-dBm P sat in 45-nm CMOS SOI: A Model-Based Large-Signal Approach on Cascaded Series-Connected Power Amplification | [10.1109/jssc.2023.3339198](https://doi.org/10.1109/jssc.2023.3339198) | 待 |
| 2024 | JSSC | Afshari | A Fast Back-to-Lock DPLL-Based 192–210-GHz Chirp Generator With +5.9-dBm Peak Output Power for Sub-THz Imaging and Sensing | [10.1109/jssc.2023.3317073](https://doi.org/10.1109/jssc.2023.3317073) | 待 |
| 2024 | JSSC | Afshari | A High-Efficiency High-Power 170-176-GHz Frequency Stabilized Quadrature Radiator | [10.1109/jssc.2023.3276388](https://doi.org/10.1109/jssc.2023.3276388) | 待 |
| 2024 | JSSC | Stojanovic/Niknejad | A Wireless, Multicolor Fluorescence Image Sensor Implant for Real-Time Monitoring in Cancer Therapy | [10.1109/jssc.2024.3435736](https://doi.org/10.1109/jssc.2024.3435736) | 待 |
| 2024 | JSSC | Wentzloff | An Interference-Resilient Bit-Level Duty-Cycled ULP Receiver Leveraging a Dual-Chirp Modulation | [10.1109/jssc.2023.3289406](https://doi.org/10.1109/jssc.2023.3289406) | 待 |
| 2024 | JSSC | Stojanovic/Niknejad | Monolithic Electronic–Biophotonic System-on-Chip for Label-Free Real-Time Molecular Sensing | [10.1109/jssc.2024.3382933](https://doi.org/10.1109/jssc.2024.3382933) | 待 |
| 2024 | JSSC | Afshari | Parallel Versus Serial: Design of an Optical Receiver With Integrated Blue Photodetectors and Digitally Tunable Low-End Cutoff Frequency for MicroLED-Based Parallel Interchip Communication | [10.1109/jssc.2023.3322044](https://doi.org/10.1109/jssc.2023.3322044) | 待 |
| 2024 | JSSC | Sengupta | Physical Layer Security Through Directional Modulation With Spatio-Temporal Millimeter-Wave Transmitter Arrays | [10.1109/jssc.2024.3384373](https://doi.org/10.1109/jssc.2024.3384373) | 待 |
| 2024 | MWSCAS | Sengupta | Deep Learning Enabled Design of RF/mmWave IC and Antennas | [10.1109/mwscas60917.2024.10658956](https://doi.org/10.1109/mwscas60917.2024.10658956) | 待 |
| 2024 | RFIC | Wentzloff | A 0.77mW 1.84nJ/bit Phase Noise Canceling Receiver for QAM and OFDM and Cellular IoT | [10.1109/rfic61187.2024.10599970](https://doi.org/10.1109/rfic61187.2024.10599970) | 待 |
| 2024 | RFIC | Niknejad | A 200 GHz Wideband and Compact Differential LNA Leveraging an Active Balun Input Stage in 16nm FinFET Technology | [10.1109/rfic61187.2024.10599990](https://doi.org/10.1109/rfic61187.2024.10599990) | 待 |
| 2024 | SSCL | Niknejad | A 2-Way W-Band Power Amplifier With an Isolated Combining Output Network for Power Back-Off Efficiency Enhancement in 16-nm FinFet Technology | [10.1109/lssc.2024.3426336](https://doi.org/10.1109/lssc.2024.3426336) | 待 |
| 2024 | SSCL | Wentzloff | A Fully Integrated, Automatically Generated DC–DC Converter Maintaining >75% Efficiency From 398 K Down to 23 K Across Wide Load Ranges in 12-nm FinFET | [10.1109/lssc.2023.3349129](https://doi.org/10.1109/lssc.2023.3349129) | 待 |
| 2024 | TBioCAS | Sengupta | High Sensitivity and High Throughput Magnetic Flow CMOS Cytometers With 2D Oscillator Array and Inter-Sensor Spectrogram Cross-Correlation | [10.1109/tbcas.2024.3367668](https://doi.org/10.1109/tbcas.2024.3367668) | 待 |
| 2024 | TBioCAS | Stojanovic | Toward a Wireless Image Sensor for Real-Time Fluorescence Microscopy in Cancer Therapy | [10.1109/tbcas.2024.3374886](https://doi.org/10.1109/tbcas.2024.3374886) | 待 |
| 2024 | TCAS-II | Sen | Switch Capacitor-Based Time-Varying Transfer Function for FCN and CNN MLSCA-Resistant AES256 in 65-nm CMOS | [10.1109/tcsii.2023.3302258](https://doi.org/10.1109/tcsii.2023.3302258) | 待 |
| 2024 | TMTT | Sengupta | A 36–91 GHz Broadband Beamforming Transmitter Architecture With Phase Error Between 1.2°–2.8° for Joint Communication and Sensing | [10.1109/tmtt.2023.3324428](https://doi.org/10.1109/tmtt.2023.3324428) | 待 |
| 2024 | TMTT | Afshari | An Integrated 100-GHz FMCW Imaging Radar for Low-Cost Drywall Inspection | [10.1109/tmtt.2023.3305076](https://doi.org/10.1109/tmtt.2023.3305076) | 待 |
| 2024 | TMTT | Afshari | Fast-Fourier Time-Domain SAR Reconstruction for Millimeter-Wave FMCW 3-D Imaging | [10.1109/tmtt.2024.3406938](https://doi.org/10.1109/tmtt.2024.3406938) | 待 |
| 2024 | TPWRS | Sanders | Revisiting Power Systems Time-Domain Simulation Methods and Models | [10.1109/tpwrs.2023.3303291](https://doi.org/10.1109/tpwrs.2023.3303291) | 待 |
| 2024 | VLSI | Niknejad | A 76×55 X-Ray Energy Binning Dosimeter for Closed-Loop Cancer Radiotherapy | [10.1109/vlsitechnologyandcir46783.2024.10631452](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631452) | 待 |
| 2023 | CICC | Afshari | A 194-238GHz Fully On-Chip Self-Referenced Frequency Stabilized Radiator for High Range Resolution Imaging | [10.1109/cicc57935.2023.10121310](https://doi.org/10.1109/cicc57935.2023.10121310) | 待 |
| 2023 | CICC | Afshari | A Compact CMOS 363 GHz Autodyne FMCW Radar with 57 GHz Bandwidth for Dental Imaging | [10.1109/cicc57935.2023.10121317](https://doi.org/10.1109/cicc57935.2023.10121317) | 待 |
| 2023 | CICC | Afshari | A Low-Power 20Gb/s 196GHz BPSK Wireless Transmitter with Energy Efficiency FoM of 0.15pJ/bit/cm | [10.1109/cicc57935.2023.10121306](https://doi.org/10.1109/cicc57935.2023.10121306) | 待 |
| 2023 | CICC | Sen | Power and EM SCA Resilience in 65nm AES-256 Exploiting Clock-Slew Dependent Variability in CMOS Digital Circuits | [10.1109/cicc57935.2023.10121240](https://doi.org/10.1109/cicc57935.2023.10121240) | 待 |
| 2023 | DATE | Sen | Long Range Detection of Emanation from HDMI Cables Using CNN and Transfer Learning | [10.23919/date56975.2023.10137263](https://doi.org/10.23919/date56975.2023.10137263) | 待 |
| 2023 | EDL | Stojanovic | Non-Volatile Nano-Electro-Mechanical Switches and Hybrid Circuits in a 16 nm CMOS Back-End-of-Line Process | [10.1109/led.2022.3221701](https://doi.org/10.1109/led.2022.3221701) | 待 |
| 2023 | ESSCIRC | Afshari | A 53-62 GHz Two-channel Differential 6-bit Active Phase Shifter in 55-nm SiGe Technology | [10.1109/esscirc59616.2023.10268736](https://doi.org/10.1109/esscirc59616.2023.10268736) | 待 |
| 2023 | ESSCIRC | Stojanovic | A Monolithically Integrated Electronic-Photonic Front-end Utilizing Micro-ring Modulators for Large-Scale mm-wave Sensing | [10.1109/esscirc59616.2023.10268772](https://doi.org/10.1109/esscirc59616.2023.10268772) | 待 |
| 2023 | ESSCIRC | Sengupta | Ultra Broadband Phased-Array Transmitter with Low Phase Error of 1.24-2.8° across 36-91 GHz Supporting 10.8 Gbps 64QAM in 90 nm SiGe | [10.1109/esscirc59616.2023.10268697](https://doi.org/10.1109/esscirc59616.2023.10268697) | 待 |
| 2023 | ISCAS | Wentzloff | An Open Source Compatible Framework to Fully Autonomous Digital LDO Generation | [10.1109/iscas46773.2023.10181884](https://doi.org/10.1109/iscas46773.2023.10181884) | 待 |
| 2023 | ISCAS | Sen | Is Broken Cable Breaking Your Security? | [10.1109/iscas46773.2023.10181751](https://doi.org/10.1109/iscas46773.2023.10181751) | 待 |
| 2023 | ISSCC | Wentzloff | 15.2 A 2.19µW Self-Powered SoC with Integrated Multimodal Energy Harvesting, Dual-Channel up to −92dBm WRX and Energy-Aware Subsystem | [10.1109/isscc42615.2023.10067337](https://doi.org/10.1109/isscc42615.2023.10067337) | 待 |
| 2023 | JSSC | Sengupta | Deep-Learning-Based Inverse-Designed Millimeter-Wave Passives and Power Amplifiers | [10.1109/jssc.2023.3276315](https://doi.org/10.1109/jssc.2023.3276315) | 待 |
| 2023 | JSSC | Stojanovic | Fully Integrated Electronic-Photonic Ultrasound Receiver Array for Endoscopic Applications in a Zero-Change 45-nm CMOS-SOI Process | [10.1109/jssc.2022.3222829](https://doi.org/10.1109/jssc.2022.3222829) | 待 |
| 2023 | JSSC | Niknejad | GalEPR: A Galvanically Coupled Electron Paramagnetic Resonance Spectrometer for Deep Tissue Hypoxia Diagnosis | [10.1109/jssc.2023.3239406](https://doi.org/10.1109/jssc.2023.3239406) | 待 |
| 2023 | MWSCAS | Sen | Invited: IoB: The Vision of the Internet of Bodies | [10.1109/mwscas57524.2023.10405903](https://doi.org/10.1109/mwscas57524.2023.10405903) | 待 |
| 2023 | OJ-SSCS | Wentzloff | Low-Power Heterodyne Receiver Architectures: Review, Theory, and Examples | [10.1109/ojsscs.2023.3322671](https://doi.org/10.1109/ojsscs.2023.3322671) | 待 |
| 2023 | TAP | Sengupta | Tandem Neural Network Based Design of Multiband Antennas | [10.1109/tap.2023.3276524](https://doi.org/10.1109/tap.2023.3276524) | 待 |
| 2023 | TBioCAS | Sengupta | An Ingestible Pill With CMOS Fluorescence Sensor Array, Bi-Directional Wireless Interface and Packaged Optics for in-Vivo Bio-Molecular Sensing | [10.1109/tbcas.2023.3244570](https://doi.org/10.1109/tbcas.2023.3244570) | 待 |
| 2023 | TCAD | Sen | Improved EM Side-Channel Analysis Attack Probe Detection Range Utilizing Coplanar Capacitive Asymmetry Sensing | [10.1109/tcad.2022.3227077](https://doi.org/10.1109/tcad.2022.3227077) | 待 |
| 2023 | TCAD | Stojanovic | Pretraining Graph Neural Networks for Few-Shot Analog Circuit Modeling and Design | [10.1109/tcad.2022.3217421](https://doi.org/10.1109/tcad.2022.3217421) | 待 |
| 2023 | TCAD | Sen | RF-PSF: A CNN-Based Process Distinction Method Using Inadvertent RF Signatures | [10.1109/tcad.2023.3266370](https://doi.org/10.1109/tcad.2023.3266370) | 待 |
| 2023 | TCAS-I | Afshari | AnGeL: Fully-Automated Analog Circuit Generator Using a Neural Network Assisted Semi-Supervised Learning Approach | [10.1109/tcsi.2023.3295737](https://doi.org/10.1109/tcsi.2023.3295737) | 待 |
| 2023 | TCAS-I | Wentzloff | Modeling and Design of Cold-Start Charge Pumps for Photovoltaic Energy Harvesters | [10.1109/tcsi.2023.3306308](https://doi.org/10.1109/tcsi.2023.3306308) | 待 |
| 2023 | TCAS-I | Alon/Niknejad | Precursor ISI Cancellation Sliding-Block DFE for High-Speed Wireline Receivers | [10.1109/tcsi.2023.3298954](https://doi.org/10.1109/tcsi.2023.3298954) | 待 |
| 2023 | TCAS-II | Wentzloff | A Capacitor-Less Digital LDO Regulator With Synthesizable PID Controller Achieving 99.75% Efficiency and 93.3-ps Response Time in 65 nm | [10.1109/tcsii.2023.3257686](https://doi.org/10.1109/tcsii.2023.3257686) | 待 |
| 2023 | TMTT | Afshari | Variable-Phase-Shift Based High Data Rate Sub-THz FSK Transmitter Design: Theory and Implementation | [10.1109/tmtt.2022.3205332](https://doi.org/10.1109/tmtt.2022.3205332) | 待 |
| 2023 | TPEL | F. Lee | High-Frequency Transformer Design With Medium-Voltage Insulation for Resonant Converter in Solid-State Transformer | [10.1109/tpel.2023.3279030](https://doi.org/10.1109/tpel.2023.3279030) | 待 |
| 2023 | TPEL | F. Lee | PCB-Based Magnetic Integration and Design Optimization for Three-Phase LLC | [10.1109/tpel.2023.3285652](https://doi.org/10.1109/tpel.2023.3285652) | 待 |
| 2022 | A-SSCC | Alon/Niknejad | A D-Band Packaged CMOS Integrated Transmitter for MU-MIMO Applications | [10.1109/a-sscc56115.2022.9980538](https://doi.org/10.1109/a-sscc56115.2022.9980538) | 待 |
| 2022 | CICC | Stojanovic | A $36\times 40$ Wireless Fluorescence Image Sensor for Real-Time Microscopy in Cancer Therapy | [10.1109/cicc53496.2022.9772779](https://doi.org/10.1109/cicc53496.2022.9772779) | 待 |
| 2022 | CICC | Sen | A Digital Cascoded Signature Attenuation Countermeasure with Intelligent Malicious Voltage Drop Attack Detector for EM/Power SCA Resilient Parallel AES-256 | [10.1109/cicc53496.2022.9772853](https://doi.org/10.1109/cicc53496.2022.9772853) | 待 |
| 2022 | CICC | Wentzloff | ULP Receivers in Self-Powered Industrial loT Applications: Challenges and Prospects | [10.1109/cicc53496.2022.9772793](https://doi.org/10.1109/cicc53496.2022.9772793) | 待 |
| 2022 | DATE | Sen | EM SCA & FI Self-Awareness and Resilience with Single On-chip Loop & ML Classifiers | [10.23919/date54114.2022.9774588](https://doi.org/10.23919/date54114.2022.9774588) | 待 |
| 2022 | ESSCIRC | Niknejad | A Low-Power and Energy-Efficient D-Band CMOS Four-Channel Receiver with Integrated LO Generation for Digital Beamforming Arrays | [10.1109/esscirc55480.2022.9911448](https://doi.org/10.1109/esscirc55480.2022.9911448) | 待 |
| 2022 | ESSCIRC | Afshari | A Review on the State-of-the-Art THz FMCW Radars Implemented on Silicon: Invited | [10.1109/esscirc55480.2022.9911504](https://doi.org/10.1109/esscirc55480.2022.9911504) | 待 |
| 2022 | ESSCIRC | Sengupta | Reconfigurable Intelligent Surfaces Enabled by Silicon Chips for Secure and Robust mmWave and THz Wireless Communication | [10.1109/esscirc55480.2022.9911320](https://doi.org/10.1109/esscirc55480.2022.9911320) | 待 |
| 2022 | IEEE Sensors Journal | Sengupta | A Packaged Multiplexed Fluorescent Biomolecular Sensor Array and Ultralow-Power Wireless Interface in CMOS for Ingestible Electronic Applications | [10.1109/jsen.2022.3216455](https://doi.org/10.1109/jsen.2022.3216455) | 待 |
| 2022 | IMS | Afshari | A 100 GHz Fully Integrated FMCW Imaging Radar in 110 nm CMOS with Fundamental Oscillation Above fmax/2 for Drywall Inspection | [10.1109/ims37962.2022.9865568](https://doi.org/10.1109/ims37962.2022.9865568) | 待 |
| 2022 | IMS | Sen | Detection of Rogue Devices using Unintended Near and Far-field Emanations with Spectral and Temporal Signatures | [10.1109/ims37962.2022.9865347](https://doi.org/10.1109/ims37962.2022.9865347) | 待 |
| 2022 | IMS | Sen | RF-PSF: Zero-Trust Radio Frequency Process Specific Functions as Process Distinction Method | [10.1109/ims37962.2022.9865379](https://doi.org/10.1109/ims37962.2022.9865379) | 待 |
| 2022 | ISCAS | Alon | A Ring-Oscillator Sub-Sampling PLL With Hybrid Loop Using Generator-Based Design Flow | [10.1109/iscas48785.2022.9937615](https://doi.org/10.1109/iscas48785.2022.9937615) | 待 |
| 2022 | ISSCC | Wentzloff | A $110\mu \mathrm{W}$ 2.5kb/s −103dBm-Sensitivity Dual-Chirp Modulated ULP Receiver Achieving −41dB SIR | [10.1109/isscc42614.2022.9731616](https://doi.org/10.1109/isscc42614.2022.9731616) | 待 |
| 2022 | JSSC | Afshari | A 220-GHz Energy-Efficient High-Data-Rate Wireless ASK Transmitter Array | [10.1109/jssc.2021.3133512](https://doi.org/10.1109/jssc.2021.3133512) | 待 |
| 2022 | JSSC | Sengupta | A 4 × 4 Steerable 14-dBm EIRP Array on CMOS at 0.41 THz With a 2-D Distributed Oscillator Network | [10.1109/jssc.2022.3183163](https://doi.org/10.1109/jssc.2022.3183163) | 待 |
| 2022 | JSSC | Sengupta | A 44–64-GHz mmWave Broadband Linear Doherty PA in Silicon With Quadrature Hybrid Combiner and Non-Foster Impedance Tuner | [10.1109/jssc.2022.3171570](https://doi.org/10.1109/jssc.2022.3171570) | 待 |
| 2022 | JSSC | Alon | An Eight-Core 1.44-GHz RISC-V Vector Processor in 16-nm FinFET | [10.1109/jssc.2021.3118046](https://doi.org/10.1109/jssc.2021.3118046) | 待 |
| 2022 | JSSC | Alon | An Output Bandwidth Optimized 200-Gb/s PAM-4 100-Gb/s NRZ Transmitter With 5-Tap FFE in 28-nm CMOS | [10.1109/jssc.2021.3109562](https://doi.org/10.1109/jssc.2021.3109562) | 待 |
| 2022 | JSSC | Sen | CS-Audio: A 16 pJ/b 0.1–15 Mbps Compressive Sensing IC With DWT Sparsifier for Audio-AR | [10.1109/jssc.2022.3155366](https://doi.org/10.1109/jssc.2022.3155366) | 待 |
| 2022 | JSSC | Sen | Syn-STELLAR: An EM/Power SCA-Resilient AES-256 With Synthesis-Friendly Signature Attenuation | [10.1109/jssc.2021.3113335](https://doi.org/10.1109/jssc.2021.3113335) | 待 |
| 2022 | MWTL | Sengupta | A Compact SiGe Stacked Common-Base Dual-Band PA With 20/18.8 dBm P sat at 36/64 GHz Supporting Concurrent Modulation | [10.1109/lmwc.2022.3161965](https://doi.org/10.1109/lmwc.2022.3161965) | 待 |
| 2022 | MWTL | Sen | A Quantitative Analysis of Physical Security and Path Loss With Frequency for IBOB Channel | [10.1109/lmwc.2022.3163077](https://doi.org/10.1109/lmwc.2022.3163077) | 待 |
| 2022 | MWTL | Sengupta | Deep Learning-Enabled Inverse Design of 30–94 GHz Psat,3dB SiGe PA Supporting Concurrent Multiband Operation at Multi-Gb/s | [10.1109/lmwc.2022.3161979](https://doi.org/10.1109/lmwc.2022.3161979) | 待 |
| 2022 | MWTL | Sen | Electromagnetic Analysis of Integrated On-Chip Sensing Loop for Side-Channel and Fault-Injection Attack Detection | [10.1109/lmwc.2022.3161001](https://doi.org/10.1109/lmwc.2022.3161001) | 待 |
| 2022 | RFIC | Wentzloff | A 320μW Receiver with -58dB SIR Leveraging a Time-Varying N-Path Filter | [10.1109/rfic54546.2022.9863165](https://doi.org/10.1109/rfic54546.2022.9863165) | 待 |
| 2022 | RFIC | Sengupta | Active Tunable Millimeter-wave Reflective Surface across 57-64 GHz for Blockage Mitigation and Physical Layer Security | [10.1109/rfic54546.2022.9863076](https://doi.org/10.1109/rfic54546.2022.9863076) | 待 |
| 2022 | TBME | Sen | Bio-Physical Modeling of Galvanic Human Body Communication in Electro-Quasistatic Regime | [10.1109/tbme.2022.3176541](https://doi.org/10.1109/tbme.2022.3176541) | 待 |
| 2022 | TBME | Sen | Understanding the Role of Magnetic and Magneto-Quasistatic Fields in Human Body Communication | [10.1109/tbme.2022.3174959](https://doi.org/10.1109/tbme.2022.3174959) | 待 |
| 2022 | TBioCAS | Wentzloff | A 3.1-5.2GHz, Energy-Efficient Single Antenna, Cancellation-Free, Bitwise Time-Division Duplex Transceiver for High Channel Count Optogenetic Neural Interface | [10.1109/tbcas.2021.3139891](https://doi.org/10.1109/tbcas.2021.3139891) | 待 |
| 2022 | TCAS-I | Niknejad | Noise Measure Revisited for Design of Amplifiers Close to Activity Limits | [10.1109/tcsi.2022.3157622](https://doi.org/10.1109/tcsi.2022.3157622) | 待 |
| 2022 | TCAS-II | Alon | Accurate Statistical BER Analysis of DFE Error Propagation in the Presence of Residual ISI | [10.1109/tcsii.2021.3099767](https://doi.org/10.1109/tcsii.2021.3099767) | 待 |
| 2022 | TCAS-II | Niknejad | Design of an Inductor-Less 72-GHz 2:1 CMOS CML Frequency Divider With Dual-Core VCO | [10.1109/tcsii.2022.3167791](https://doi.org/10.1109/tcsii.2022.3167791) | 待 |
| 2022 | TIE | F. Lee | Load Detection and Power Flow Control Algorithm For an Omnidirectional Wireless Power Transfer System | [10.1109/tie.2021.3063981](https://doi.org/10.1109/tie.2021.3063981) | 待 |
| 2022 | TPEL | F. Lee | Balance Techniques and PCB Winding Magnetics for Common-Mode EMI Noise Reduction in Three-Phase AC–DC Converters | [10.1109/tpel.2021.3115457](https://doi.org/10.1109/tpel.2021.3115457) | 待 |
| 2022 | TPEL | F. Lee | Improved Balance Technique for Common-Mode Noise Suppression of PCB-Based PFC | [10.1109/tpel.2021.3124505](https://doi.org/10.1109/tpel.2021.3124505) | 待 |
| 2022 | TPEL | Sanders | Modeling and Comparison of Passive Component Volume of Hybrid Resonant Switched-Capacitor Converters | [10.1109/tpel.2022.3160675](https://doi.org/10.1109/tpel.2022.3160675) | 待 |
| 2022 | VLSI | Stojanovic | 5.12 Tbps Co-Packaged FPGA and Silicon Photonics Interconnect I/O | [10.1109/vlsitechnologyandcir46769.2022.9830221](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830221) | 待 |
| 2022 | VLSI | Alon | A 200Gb/s PAM-4 Transmitter with Hybrid Sub-Sampling PLL in 28nm CMOS Technology | [10.1109/vlsitechnologyandcir46769.2022.9830237](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830237) | 待 |
| 2022 | VLSI | Niknejad | A Galvanically Coupled Electron Paramagnetic Resonance Spectrometer for Deep Tissue Hypoxia Diagnosis | [10.1109/vlsitechnologyandcir46769.2022.9830508](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830508) | 待 |
| 2021 | ASP-DAC | Sen | Energy-Efficient Deep Neural Networks with Mixed-Signal Neurons and Dense-Local and Sparse-Global Connectivity | [10.1145/3394885.3431614](https://doi.org/10.1145/3394885.3431614) | 待 |
| 2021 | CICC | Sen | A 16 pJ/bit 0.1-15Mbps Compressive Sensing IC with on-chip DWT Sparsifier for Audio Signals | [10.1109/cicc51472.2021.9431569](https://doi.org/10.1109/cicc51472.2021.9431569) | 待 |
| 2021 | CICC | Afshari | An Energy Efficient Fully Integrated 20Gbps OOK Wireless Transmitter at 220GHz | [10.1109/cicc51472.2021.9431436](https://doi.org/10.1109/cicc51472.2021.9431436) | 待 |
| 2021 | CICC | Stojanovic | Fully Integrated Electronic-Photonic Sensor for Label-Free Refractive Index Sensing in Advanced Zero-Change CMOS-SOI Process | [10.1109/cicc51472.2021.9431463](https://doi.org/10.1109/cicc51472.2021.9431463) | 待 |
| 2021 | DATE | Sen | Enhanced Detection Range for EM Side-channel Attack Probes utilizing Co-planar Capacitive Asymmetry Sensing | [10.23919/date51398.2021.9474155](https://doi.org/10.23919/date51398.2021.9474155) | 待 |
| 2021 | DATE | Sen | OpenSerDes: An Open Source Process-Portable All-Digital Serial Link | [10.23919/date51398.2021.9474250](https://doi.org/10.23919/date51398.2021.9474250) | 待 |
| 2021 | ESSCIRC | Alon | A 16mm2 106.1 GOPS/W Heterogeneous RISC-V Multi-Core Multi-Accelerator SoC in Low-Power 22nm FinFET | [10.1109/esscirc53450.2021.9567768](https://doi.org/10.1109/esscirc53450.2021.9567768) | 待 |
| 2021 | ESSCIRC | Stojanovic | Electronic-Photonic Cryogenic Egress Link | [10.1109/esscirc53450.2021.9567813](https://doi.org/10.1109/esscirc53450.2021.9567813) | 待 |
| 2021 | IMS | Sen | Channel Modeling for Physically Secure Electro-Quasistatic In-Body to Out-of-Body Communication with Galvanic Tx and Multimodal Rx | [10.1109/ims19712.2021.9575020](https://doi.org/10.1109/ims19712.2021.9575020) | 待 |
| 2021 | IMS | Sen | High Accuracy RF-PUF for EM Security through Physical Feature Assistance using Public Wi-Fi Dataset | [10.1109/ims19712.2021.9574917](https://doi.org/10.1109/ims19712.2021.9574917) | 待 |
| 2021 | ISCAS | Sen | DIRAC: Dynamic-IRregulAr Clustering Algorithm with Incremental Learning for RF-Based Trust Augmentation in IoT Device Authentication | [10.1109/iscas51556.2021.9401403](https://doi.org/10.1109/iscas51556.2021.9401403) | 待 |
| 2021 | ISSCC | Alon/Niknejad | 14.1 A 71-to-86GHz Packaged 16-Element by 16-Beam Multi-User Beamforming Integrated Receiver in 28nm CMOS | [10.1109/isscc42613.2021.9365999](https://doi.org/10.1109/isscc42613.2021.9365999) | 待 |
| 2021 | ISSCC | Wentzloff | 14.8 A Fully Integrated 62-to-69GHz Crystal-Less Transceiver with 12 Channels Tuned by a Transmission-Line- Referenced FLL in 0.13µm BiCMOS | [10.1109/isscc42613.2021.9365827](https://doi.org/10.1109/isscc42613.2021.9365827) | 待 |
| 2021 | ISSCC | Sengupta | 18.2 CMOS-Driven Pneumatic-Free Scalable Microfluidics and Fluid Processing with Label-Free Cellular and Bio-Molecular Sensing Capability for an End-to-End Point-of-Care System | [10.1109/isscc42613.2021.9365843](https://doi.org/10.1109/isscc42613.2021.9365843) | 待 |
| 2021 | ISSCC | Wentzloff | 21.3 A Fully Integrated 2.7µW -70.2dBm-Sensitivity Wake-Up Receiver with Charge-Domain Analog Front-End, -16.5dB-SIR, FEC and Cryptographic Checksum | [10.1109/isscc42613.2021.9365806](https://doi.org/10.1109/isscc42613.2021.9365806) | 待 |
| 2021 | ISSCC | Sengupta | 22.1 THz Prism: One-Shot Simultaneous Multi-Node Angular Localization Using Spectrum-to-Space Mapping with 360-to-400GHz Broadband Transceiver and Dual-Port Integrated Leaky-Wave Antennas | [10.1109/isscc42613.2021.9366041](https://doi.org/10.1109/isscc42613.2021.9366041) | 待 |
| 2021 | ISSCC | Afshari | 22.4 A 250GHz Autodyne FMCW Radar in 55nm BiCMOS with Micrometer Range Resolution | [10.1109/isscc42613.2021.9365759](https://doi.org/10.1109/isscc42613.2021.9365759) | 待 |
| 2021 | ISSCC | Sen | 36.2 An EM/Power SCA-Resilient AES-256 with Synthesizable Signature Attenuation Using Digital-Friendly Current Source and RO-Bleed-Based Integrated Local Feedback and Global Switched-Mode Control | [10.1109/isscc42613.2021.9365978](https://doi.org/10.1109/isscc42613.2021.9365978) | 待 |
| 2021 | ISSCC | Alon | 4.3 An Eight-Core 1.44GHz RISC-V Vector Machine in 16nm FinFET | [10.1109/isscc42613.2021.9365789](https://doi.org/10.1109/isscc42613.2021.9365789) | 待 |
| 2021 | ISSCC | Alon | 8 An Output-Bandwidth-Optimized 200Gb/s PAM-4 100Gb/s NRZ Transmitter with 5-Tap FFE in 28nm CMOS | [10.1109/isscc42613.2021.9366012](https://doi.org/10.1109/isscc42613.2021.9366012) | 待 |
| 2021 | JESTPE | F. Lee | Inverse Charge Constant On-Time Control With Ultrafast Transient Performance | [10.1109/jestpe.2020.2973151](https://doi.org/10.1109/jestpe.2020.2973151) | 待 |
| 2021 | JESTPE | F. Lee | Transient Control and Soft Start-Up for 1-MHz LLC Converter With Wide Input Voltage Range Using Simplified Optimal Trajectory Control | [10.1109/jestpe.2020.2973660](https://doi.org/10.1109/jestpe.2020.2973660) | 待 |
| 2021 | JESTPE | F. Lee | Two-Stage 48-V VRM With Intermediate Bus Voltage Optimization for Data Centers | [10.1109/jestpe.2020.2976107](https://doi.org/10.1109/jestpe.2020.2976107) | 待 |
| 2021 | JSSC | Alon/Niknejad | A 71-to-86-GHz 16-Element by 16-Beam Multi-User Beamforming Integrated Receiver Sub-Array for Massive MIMO | [10.1109/jssc.2021.3118641](https://doi.org/10.1109/jssc.2021.3118641) | 待 |
| 2021 | JSSC | Wentzloff | A Crystal-Less BLE Transmitter With Clock Recovery From GFSK-Modulated BLE Packets | [10.1109/jssc.2020.3046610](https://doi.org/10.1109/jssc.2020.3046610) | 待 |
| 2021 | JSSC | Niknejad | Design of High-Linearity Mixer-First Receivers for mm-Wave Digital MIMO Arrays | [10.1109/jssc.2021.3101984](https://doi.org/10.1109/jssc.2021.3101984) | 待 |
| 2021 | JSSC | Sengupta | THz Prism: One-Shot Simultaneous Localization of Multiple Wireless Nodes With Leaky-Wave THz Antennas and Transceivers in CMOS | [10.1109/jssc.2021.3115407](https://doi.org/10.1109/jssc.2021.3115407) | 待 |
| 2021 | MWTL | Sengupta | 80–110-GHz Broadband Linear PA With 33% Peak PAE and Comparison of Stacked Common Base and Common Emitter PA in InP | [10.1109/lmwc.2021.3067233](https://doi.org/10.1109/lmwc.2021.3067233) | 待 |
| 2021 | MWTL | Sengupta | A 44 To 64 GHz Broadband 90° Hybrid Doherty PA With Quasi Non-Foster Tuner in 0.13 μm SiGe | [10.1109/lmwc.2021.3067241](https://doi.org/10.1109/lmwc.2021.3067241) | 待 |
| 2021 | MWTL | Sen | A Multipole Approach Toward On-Chip Metal Routing for Reduced EM Side-Channel Leakage | [10.1109/lmwc.2021.3062809](https://doi.org/10.1109/lmwc.2021.3062809) | 待 |
| 2021 | MWTL | Niknejad | An Ultrasensitive 14-GHz 1.12-mW EPR Spectrometer in 28-nm CMOS | [10.1109/lmwc.2021.3060730](https://doi.org/10.1109/lmwc.2021.3060730) | 待 |
| 2021 | Nature Electronics | Sengupta | Secure space–time-modulated millimetre-wave wireless links that are resilient to distributed eavesdropper attacks | [10.1038/s41928-021-00664-z](https://doi.org/10.1038/s41928-021-00664-z) | 待 |
| 2021 | OJ-SSCS | Stojanovic/Niknejad | Lab-on-Chip for Everyone: Introducing an Electronic-Photonic Platform for Multiparametric Biosensing Using Standard CMOS Processes | [10.1109/ojsscs.2021.3118336](https://doi.org/10.1109/ojsscs.2021.3118336) | 待 |
| 2021 | OJ-SSCS | Sengupta | Visible and Near-IR Nano-Optical Components and Systems in CMOS | [10.1109/ojsscs.2021.3116563](https://doi.org/10.1109/ojsscs.2021.3116563) | 待 |
| 2021 | RFIC | Wentzloff | A $300\mu \mathrm{W}$ Bluetooth-Low-Energy Backchannel Receiver Employing a Discrete-Time Differentiator-Based Coherent GFSK Demodulation | [10.1109/rfic51843.2021.9490429](https://doi.org/10.1109/rfic51843.2021.9490429) | 待 |
| 2021 | RFIC | Wentzloff | A 2.1mW −109dBm NB-IoT Wake-Up Receiver | [10.1109/rfic51843.2021.9490494](https://doi.org/10.1109/rfic51843.2021.9490494) | 待 |
| 2021 | RFIC | Afshari | A Compact 196 GHz FSK Transmitter for Point-to-Point Wireless Communication with Novel Direct Modulation Technique | [10.1109/rfic51843.2021.9490475](https://doi.org/10.1109/rfic51843.2021.9490475) | 待 |
| 2021 | SSCL | Niknejad | An Enhanced Mixer-First Receiver With Distortion Cancellation, Achieving 80-dB/decade RF Selectivity and +8-dBm B1dB for Adjacent Channel Blockers | [10.1109/lssc.2021.3059588](https://doi.org/10.1109/lssc.2021.3059588) | 待 |
| 2021 | SSCL | Stojanovic/Niknejad | Fully Integrated Electronic–Photonic Biosensor for Label-Free Real-Time Molecular Sensing in Advanced Zero-Change CMOS-SOI Process | [10.1109/lssc.2021.3124234](https://doi.org/10.1109/lssc.2021.3124234) | 待 |
| 2021 | TBME | Sen | Advanced Biophysical Model to Capture Channel Variability for EQS Capacitive HBC | [10.1109/tbme.2021.3074138](https://doi.org/10.1109/tbme.2021.3074138) | 待 |
| 2021 | TBME | Sen | In-the-Wild Interference Characterization and Modelling for Electro-Quasistatic-HBC With Miniaturized Wearables | [10.1109/tbme.2021.3082078](https://doi.org/10.1109/tbme.2021.3082078) | 待 |
| 2021 | TBioCAS | Sengupta | CMOS-Based Electrokinetic Microfluidics With Multi-Modal Cellular and Bio-Molecular Sensing for End-to-End Point-of-Care System | [10.1109/tbcas.2021.3136165](https://doi.org/10.1109/tbcas.2021.3136165) | 待 |
| 2021 | TCAS-I | Afshari | A Transimpedance-to-Noise Optimized Analog Front-End With High PSRR for Pulsed ToF Lidar Receivers | [10.1109/tcsi.2021.3089098](https://doi.org/10.1109/tcsi.2021.3089098) | 待 |
| 2021 | TCAS-I | Afshari | Applications of Artificial Intelligence on the Modeling and Optimization for Analog and Mixed-Signal Circuits: A Review | [10.1109/tcsi.2021.3065332](https://doi.org/10.1109/tcsi.2021.3065332) | 待 |
| 2021 | TCAS-I | Alon | LAYGO: A Template-and-Grid-Based Layout Generation Engine for Advanced CMOS Technologies | [10.1109/tcsi.2020.3046524](https://doi.org/10.1109/tcsi.2020.3046524) | 待 |
| 2021 | TCAS-II | Sen | Analysis and Design Considerations for Achieving the Fundamental Limits of Phase Noise in mmWave Oscillators With On-Chip MEMS Resonator | [10.1109/tcsii.2020.3030074](https://doi.org/10.1109/tcsii.2020.3030074) | 待 |
| 2021 | TED | Stojanovic | Toward Monolithically Integrated Hybrid CMOS-NEM Circuits | [10.1109/ted.2021.3122404](https://doi.org/10.1109/ted.2021.3122404) | 待 |
| 2021 | TMTT | Sengupta | A 42–62 GHz Transformer-Based Broadband mm-Wave InP PA With Second-Harmonic Waveform Engineering and Enhanced Linearity | [10.1109/tmtt.2020.3037092](https://doi.org/10.1109/tmtt.2020.3037092) | 待 |
| 2021 | TMTT | Niknejad | A Dual-Injection Technique for mm-Wave Injection-Locked Frequency Multipliers | [10.1109/tmtt.2021.3110999](https://doi.org/10.1109/tmtt.2021.3110999) | 待 |
| 2021 | TMTT | Niknejad | Analysis and Design of Submilliwatt Interference-Tolerant Receivers Leveraging N-Path Filter-Based Translational Positive Feedback | [10.1109/tmtt.2021.3076823](https://doi.org/10.1109/tmtt.2021.3076823) | 待 |
| 2021 | TPEL | F. Lee | Analysis and Control of Critical Conduction Mode High-Frequency Single-Phase Transformerless PV Inverter | [10.1109/tpel.2021.3078135](https://doi.org/10.1109/tpel.2021.3078135) | 待 |
| 2021 | TPEL | F. Lee | LCCL-LC Resonant Converter and Its Soft Switching Realization for Omnidirectional Wireless Power Transfer Systems | [10.1109/tpel.2020.3024757](https://doi.org/10.1109/tpel.2020.3024757) | 待 |
| 2021 | TPEL | F. Lee | Neutral-Point Voltage Balancing Methods of Series-Half-Bridge LLC Converter for Solid State Transformer | [10.1109/tpel.2020.3035150](https://doi.org/10.1109/tpel.2020.3035150) | 待 |
| 2021 | TPEL | F. Lee | Quasi-Two-Level Bridgeless PFC Rectifier for Cascaded Unidirectional Solid State Transformer | [10.1109/tpel.2021.3071381](https://doi.org/10.1109/tpel.2021.3071381) | 待 |
| 2021 | VLSI | Stojanovic | Fully Integrated Electronic-Photonic Ultrasound Receiver Array for Endoscopic Imaging Applications in a Zero-Change 45nm CMOS-SOI Process | [10.23919/vlsicircuits52068.2021.9492412](https://doi.org/10.23919/vlsicircuits52068.2021.9492412) | 待 |
| 2021 | VLSI | Stojanovic | Monolithic Microring-based WDM Optical I/O for Heterogeneous Computing | [10.23919/vlsicircuits52068.2021.9492382](https://doi.org/10.23919/vlsicircuits52068.2021.9492382) | 待 |
