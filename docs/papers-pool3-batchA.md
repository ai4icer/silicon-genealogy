# 芯谱论文覆盖第三圈批次A（Razavi / Murmann / Flynn / Hoi Lee）

日期：2026-12-30。基线 commit fe12fd2（7,653 学者 / 2,600 论文）。本批只写 `data/papers_extra_pool3A.csv` 与本文件，未改主表/graph/site，未 commit。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥4 秒（补召回 6 秒、逐 DOI 复核 7 秒起，429 后降速），未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- 召回补充：Razavi 精确匹配止于第 73 位，未补充。Murmann 精确匹配散布至第 795 位、Flynn 至第 948 位、Hoi Lee 至第 298 位，三人各加 `query.container-title` 定向 10 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/A-SSCC/TCAS/ISCAS/RFIC/TMTT，rows=300），Murmann 另加 DAC/ICCAD/TVLSI 3 组。
- venue 口径：container-title 归一至 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC 优先于 ISSCC，VLSI 认 VLSI Technology and Circuits / VLSI Circuits，ESSERC 计 ESSCIRC。
- 目标作者精确匹配（given 首词 + family；Michael Flynn / Michael P Flynn 变体有 Michigan 署名+合著圈确证，入 CSV 用 canonical 名 Michael P. Flynn）。排除 editorial/tutorial/short-course/forum/erratum/综述邀请等非研究论文。
- 消歧：四人候选逐篇核机构署名与合著圈——Razavi 全 UCLA、Murmann Stanford→University of Hawaiʻi at Mānoa（JSSC 主编期 editorial 署名 Hawaii）、Flynn 全 University of Michigan、Hoi Lee 全 UT Dallas（合著圈 Jin Liu / Ziyang Luo / Chen Chen / Qi Cheng 连续，含与 Korea University 合作 1 篇本人署名 UT Dallas）；同名存疑剔除 0 篇。
- 查重对照：`data/graph.json` papers + `data/papers_extra.csv` + `data/cache/metadata.jsonl`（seed_title/work.title/work.doi），既有 DOI 2,492 个、归一标题 2,736 条（去 ISSCC session 编号前缀）；模糊查重 token 预筛 + difflib ≥0.90，命中 0（最高 0.864，为 Flynn ESSCIRC 2024 与图内 JSSC 2025 Digital-Sampling PLL 异版题名，低于阈值保留）。会议版与期刊版同题但均不在图内者两篇都保留（先例）。另与并行批次 pool3B/pool3C 已写 CSV 比对，Murmann 与 Arbabian 等合著 3 篇已被并行批次收录，本批剔除防重复计数。
- topic 按标题关键词：wireline/optical → PLL → sensor/reference → ADC/DAC → power → transceiver/RF → digital/EDA → device → VCO/oscillator → analog/mixed-signal。

## 限流与复核

- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份/作者顺序：**33/97 全部 200 且与候选一致，不一致 0，待复核 64**。
> **复核状态警告（合并前必读）**：CSV 共 97 篇，其中 33 篇逐 DOI 复核一致；其余 64 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，入选清单中标「待补」。合并入主表前应先补完待补篇的逐 DOI 复核，不一致者剔除。
- 429 情况：首轮抓取首请求即 429（UA 含 example.org 占位 mailto 被 polite pool 拒，去除后恢复），其间冷却约 4.5+8+6 分钟共 3 次硬停；Hoi Lee 主查询、Flynn ISCAS 定向各遇 1 次 429，硬停冷却约 4–5 分钟后降速续跑；逐 DOI 复核首轮至 14 篇多次遇 429 硬停冷却，后 VM 重启致 /tmp checkpoint 丢失，抓取与复核全量重跑（候选 130 篇与首轮一致，入选因并行批次去重 100→97）；重跑抓取末段 Murmann ICCAD 定向遇 1 次 429，冷却 6 分钟降速续完。逐 DOI 复核重跑至 33/97 时按协调者指令收尾，未复核篇目标注待补，合并前须补完复核。未绕限流、未轰炸。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**130 篇**；入选 CSV：**97 篇**。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。
- Behzad Razavi：候选 36，入选 28（venue JSSC 6、ISCAS 5、VLSI 5、ESSCIRC 4、TCAS-II 2、TCAS-I 2、ISSCC 2、TMTT 1、CICC 1；年份 2022 8、2026 6、2023 6、2021 4、2025 2、2024 2），剔除 8。
  - 剔除[DOI已有] Jitter-Power Trade-Offs in PLLs（10.1109/tcsi.2021.3057580）
  - 剔除[DOI已有] A 19-GHz PLL with 20.3-fs Jitter（10.23919/vlsicircuits52068.2021.9492419）
  - 剔除[DOI已有] A 56GHz 23mW Fractional-N PLL with 110fs Jitter（10.1109/isscc42614.2022.9731747）
  - 剔除[DOI已有] A 20-GHz PLL With 20.9-fs Random Jitter（10.1109/jssc.2022.3225105）
  - 剔除[DOI已有] A 56-GHz Fractional-N PLL With 110-fs Jitter（10.1109/jssc.2022.3220547）
  - 剔除[非研究：Short Course] Short Course: Introduction to PLLs: Phase Noise, Modeling, and Key Wireless Design Considerations（10.1109/isscc42613.2020.11005952）
  - 剔除[非研究：Short Course] Short Course: Evolution of CMOS Radio Architectures（10.1109/isscc49661.2025.11076115）
  - 剔除[非研究：邀请/综述性（Low-Power Techniques 单作者 ESSCIRC）] Low-Power Techniques for Wireline Systems（10.1109/esscirc53450.2021.9567882）
- Boris Murmann：候选 36，入选 13（venue JSSC 4、VLSI 2、TCAS-I 2、ISSCC 1、ICCAD 1、ESSCIRC 1、TED 1、TVLSI 1；年份 2021 4、2024 3、2023 3、2025 2、2022 1），剔除 23。
  - 剔除[DOI已有] A 1024-Channel 268-nW/Pixel 36×36 μm 2 /Channel Data-Compressive Neural Recording IC for High-Bandwi（10.1109/jssc.2023.3344798）
  - 剔除[DOI已有] A 1024-Channel 268 nW/pixel 36x36 μm2/ch Data-Compressive Neural Recording IC for High-Bandwidth Bra（10.23919/vlsitechnologyandcir57934.2023.10185288）
  - 剔除[并行批次B已收] A 56 GS/s 8-bit 0.011 mm2 4x Delta-Interleaved Switched-Capacitor DAC in 16nm FinFET CMOS（10.1109/esscirc55480.2022.9911426）
  - 剔除[并行批次B已收] A 2✖ Time-Interleaved 28-GS/s 8-Bit 0.03-mm 2 Switched-Capacitor DAC in 16-nm FinFET CMOS（10.1109/jssc.2021.3057608）
  - 剔除[并行批次C已收] High-Linearity High-Bandwidth (>20GHz) T&H Front Ends Using Active Bootstrapping and Heterogeneous S（10.1109/iscas46773.2023.10181490）
  - 剔除[非研究：Editorial] Editorial New Associate Editors（10.1109/jssc.2025.3650065）
  - 剔除[非研究：Editorial] Editorial New Associate Editor（10.1109/jssc.2026.3676712）
  - 剔除[非研究：Editorial] Editorial New Associate Editor（10.1109/jssc.2025.3604692）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2025.3599352）
  - 剔除[非研究：Editorial] Message From the Incoming Editor-in-Chief（10.1109/jssc.2025.3579424）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2026.3702017）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2025.3638268）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2026.3730756）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2026.3719417）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2025.3619852）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2026.3667077）
  - 剔除[非研究：Editorial] New Associate Editor（10.1109/jssc.2026.3708636）
  - 剔除[非研究：Forum（F4）] F4: Electronics for a Quantum World（10.1109/isscc42613.2021.9365783）
  - 剔除[非研究：Short Course] Short Course: Introduction to ADCs/DACs: Metrics, Topologies, Trade Space, and Applications（10.1109/isscc42614.2022.11005942）
  - 剔除[非研究：展望/综述性（Toward Generative Silicon）] Toward Generative Silicon: The Next Frontier in Open-Source and AI-Driven Analog Design（10.1109/iscas66217.2026.11562121）
  - 剔除[非研究：综述/路线图（TinyML Roadmap）] TinyML: Current Progress, Research Challenges, and Future Roadmap（10.1109/dac18074.2021.9586232）
  - 剔除[非研究：邀请/教程性（Practical Aspects 单作者 ISCAS）] Practical Aspects of Script-Based Analog Design Using Precomputed Lookup Tables（10.1109/iscas58744.2024.10558027）
  - 剔除[非研究：邀请/综述性（Mixed-Signal Computing 单作者 TVLSI）] Mixed-Signal Computing for Deep Neural Network Inference（10.1109/tvlsi.2020.3020286）
- Michael P. Flynn：候选 40，入选 38（venue JSSC 13、VLSI 11、ESSCIRC 5、ISSCC 4、RFIC 1、TCAS-I 1、TCAS-II 1、CICC 1、TMTT 1；年份 2025 8、2021 8、2026 7、2022 6、2024 5、2023 4），剔除 2。
  - 剔除[DOI已有] A Digital-Sampling PLL With a Second-Order Noise Shaping SAR ADC Phase Detector（10.1109/jssc.2025.3549690）
  - 剔除[非研究：Erratum] Erratum to “A 16-Element Fully Integrated 28-GHz Digital RX Beamforming Receiver”（10.1109/jssc.2021.3088599）
- Hoi Lee：候选 18，入选 18（venue JSSC 8、ISSCC 3、TCAS-II 2、ISCAS 2、A-SSCC 1、CICC 1、ESSCIRC 1；年份 2022 7、2021 6、2024 2、2023 2、2026 1），剔除 0。

- venue 分布：JSSC 31、VLSI 18、ESSCIRC 11、ISSCC 10、ISCAS 7、TCAS-II 5、TCAS-I 5、CICC 3、TMTT 2、RFIC 1、ICCAD 1、TED 1、A-SSCC 1、TVLSI 1。
- 年份分布：2022 22、2021 22、2023 15、2026 14、2025 12、2024 12。
- topic 分布：transceiver/RF 23、ADC/DAC 20、digital/EDA 14、power 14、analog/mixed-signal 13、wireline/optical 5、VCO/oscillator 3、PLL 2、sensor/reference 2、device 1。
- 注：Murmann 2025 年起任 JSSC 主编，editorial 类 12 篇全剔除；其 EDA 向产出（DAC/ICCAD/TVLSI）已定向补召回。Hoi Lee 2025 年无顶会顶刊候选（Crossref 口径）。

## 作者名归一

共 16 处（均有同组合著/机构证据）：
- Michael Flynn → Michael P. Flynn（7 处）
- Dante Gabriel Muratore → Dante G. Muratore（2 处）
- Atharav Atharav → Atharav（2 处）
- Mohammad Haghigat → Mohammad Reza Haghighat（1 处）
- Mohammad R. Haghighat → Mohammad Reza Haghighat（1 处）
- Ying–Tuan Hsu → Ying-Tuan Hsu（1 处）
- Michael P Flynn → Michael P. Flynn（1 处）
- MoonHyung Jang → Moonhyung Jang（1 处）

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | ESSCIRC | Razavi | A 140-GHz 27-mW Fractional-N Synthesizer with 234-fs Jitter | [10.1109/esserc71398.2026.11782136](https://doi.org/10.1109/esserc71398.2026.11782136) | 待补 |
| 2026 | ESSCIRC | Flynn | An 8pJ/bit Charge-Transfer Analog Compute-In-Memory Processor for Massive MIMO | [10.1109/esserc71398.2026.11781992](https://doi.org/10.1109/esserc71398.2026.11781992) | ✓ |
| 2026 | ISCAS | Razavi | A 6-bit 2.15-GS/s 1.05-mW Flash-Assisted Time-Domain ADC with 0.8-V supply | [10.1109/iscas66217.2026.11562211](https://doi.org/10.1109/iscas66217.2026.11562211) | 待补 |
| 2026 | ISCAS | Razavi | Phase Noise Integration Limits for Jitter Estimation in Wireline Transmitters | [10.1109/iscas66217.2026.11563056](https://doi.org/10.1109/iscas66217.2026.11563056) | 待补 |
| 2026 | ISSCC | Flynn | Medusa: A Quantum-Inspired 200-Variable 1016-Clause Analog k-SAT Solver | [10.1109/isscc49663.2026.11409315](https://doi.org/10.1109/isscc49663.2026.11409315) | ✓ |
| 2026 | JSSC | Flynn | A 175-MHz BW 60-dB SNDR 6th-Order Bandpass Cascaded Time-Interleaved Noise Shaping SAR ADC | [10.1109/jssc.2025.3650429](https://doi.org/10.1109/jssc.2025.3650429) | ✓ |
| 2026 | JSSC | Razavi | A Low-Power 28-GHz Beamforming Receiver With On-Chip LO Synthesis | [10.1109/jssc.2025.3615160](https://doi.org/10.1109/jssc.2025.3615160) | 待补 |
| 2026 | JSSC | Flynn | A Multiply-and-Accumulate SAR-ADC-Based Hybrid Slepian Beamformer | [10.1109/jssc.2026.3651452](https://doi.org/10.1109/jssc.2026.3651452) | ✓ |
| 2026 | JSSC | Hoi Lee | An Integrated Hybrid SC Converter With Capacitor-Assisted Dual-Inductor Output Filter for High Step-Down-Ratio Voltage Conversions | [10.1109/jssc.2026.3753535](https://doi.org/10.1109/jssc.2026.3753535) | 待补 |
| 2026 | JSSC | Flynn | Medusa: A Scalable Quantum-Inspired k -SAT Solver With Make and Break Feedback | [10.1109/jssc.2026.3726445](https://doi.org/10.1109/jssc.2026.3726445) | ✓ |
| 2026 | TCAS-II | Razavi | A 6-bit 2.15-GS/s 1.05-mW Two-Step Time-Domain ADC With Comparator-Based Voltage-to-Time Conversion | [10.1109/tcsii.2026.3750276](https://doi.org/10.1109/tcsii.2026.3750276) | 待补 |
| 2026 | TMTT | Razavi | A Compact Low-Power D-Band Receiver With Integrated LO Generation and Phase Shifting for Beamforming Applications | [10.1109/tmtt.2026.3718851](https://doi.org/10.1109/tmtt.2026.3718851) | 待补 |
| 2026 | VLSI | Flynn | An 8-Element 200-MHz Bandwidth Oversampling Digital Slepian Beamformer | [10.1109/vlsitechnologyandcir65830.2026.11577312](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577312) | ✓ |
| 2026 | VLSI | Flynn | An 83.5dB DR, ${74}\text{pA}_{\text{RMS}}$ Neurotransmitter Sensor Interface with Drift Correction | [10.1109/vlsitechnologyandcir65830.2026.11577651](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577651) | 待补 |
| 2025 | ESSCIRC | Razavi | A $28-\text{GHz} 7.3-\text{mW} /$ Element Beamforming Receiver with on-Chip LO Synthesis | [10.1109/esserc66193.2025.11214013](https://doi.org/10.1109/esserc66193.2025.11214013) | 待补 |
| 2025 | ISSCC | Murmann | 15.2 A 1024-Channel 0.00029mm 2 /ch 74nW/ch Online Spatial Spike-Sorting Chip with Event-Driven Spike Detection and Self-Organizing Map Clustering | [10.1109/isscc49661.2025.10904780](https://doi.org/10.1109/isscc49661.2025.10904780) | 待补 |
| 2025 | ISSCC | Flynn | 25.1 A Physics-Inspired Oscillator-Based Mixed-Signal Optimization Engine for Solving 50-Variable 218-Clause 3-SAT Problems with 100% Solvability and 31.7μs Solution Time | [10.1109/isscc49661.2025.10904814](https://doi.org/10.1109/isscc49661.2025.10904814) | ✓ |
| 2025 | JSSC | Murmann | A Scalable 1024-Channel Ultra-Low-Power Spike Sorting Chip With Event-Driven Detection and Spatial Clustering | [10.1109/jssc.2025.3611139](https://doi.org/10.1109/jssc.2025.3611139) | 待补 |
| 2025 | JSSC | Flynn | An 8-bit 20.7 TOPS/W Multilevel Cell ReRAM Macro With ADC-Assisted Bit-Serial Processing | [10.1109/jssc.2025.3540114](https://doi.org/10.1109/jssc.2025.3540114) | ✓ |
| 2025 | JSSC | Flynn | Daedalus: A Physics-Inspired Mixed-Signal Optimization Engine With Dynamic Continuous-Time Injection for Solving 3-SAT Problems | [10.1109/jssc.2025.3603786](https://doi.org/10.1109/jssc.2025.3603786) | ✓ |
| 2025 | JSSC | Flynn | RXO-LDPC: A Physics-Inspired Relaxation Oscillator-Based Solver Leveraging Six-Body Spin Interactions for Soft Decoding of LDPC Codes | [10.1109/jssc.2025.3561780](https://doi.org/10.1109/jssc.2025.3561780) | ✓ |
| 2025 | RFIC | Flynn | A 17 mW 8-Element 2-Beam Hybrid Slepian Beamforming Receiver with SAR-ADC-Based Charge-Domain Multiply and Accumulation | [10.1109/rfic61188.2025.11082919](https://doi.org/10.1109/rfic61188.2025.11082919) | ✓ |
| 2025 | TCAS-I | Razavi | A Predictive SAR ADC Architecture | [10.1109/tcsi.2025.3525619](https://doi.org/10.1109/tcsi.2025.3525619) | 待补 |
| 2025 | VLSI | Flynn | 128-Channel Multi-Chip Acoustic Hologram Generator | [10.23919/vlsitechnologyandcir65189.2025.11075058](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075058) | ✓ |
| 2025 | VLSI | Flynn | A Calibration-Free 175MHz Bandwidth 60dB SNDR 6th-Order Bandpass Cascaded Time-Interleaved Noise-Shaping SAR ADC with Optimum Zero Placement | [10.23919/vlsitechnologyandcir65189.2025.11075147](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075147) | ✓ |
| 2025 | VLSI | Flynn | An NS-SAR Quantizer-Based Pipeline Incremental Delta-Sigma ADC Using a Current-Regulated Floating Ring Amplifier and Two-Phase Miller Negative-C | [10.23919/vlsitechnologyandcir65189.2025.11075190](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075190) | ✓ |
| 2024 | ESSCIRC | Razavi | A 140-GHz 40-mW Receiver with LO Generation and Phase Shifting for Beamforming Applications | [10.1109/esserc62670.2024.10719409](https://doi.org/10.1109/esserc62670.2024.10719409) | 待补 |
| 2024 | ESSCIRC | Flynn | A 4.3 GHz Digital-Sampling PLL with Noise-Shaping SAR ADC Phase Detector | [10.1109/esserc62670.2024.10719439](https://doi.org/10.1109/esserc62670.2024.10719439) | ✓ |
| 2024 | ESSCIRC | Flynn | A Relaxation Oscillator-Based Probabilistic Combinatorial Optimization Engine for Soft Decoding of LDPC Codes | [10.1109/esserc62670.2024.10719549](https://doi.org/10.1109/esserc62670.2024.10719549) | 待补 |
| 2024 | ICCAD | Murmann | Reinforcement Learning-Enhanced Cloud-Based Open Source Analog Circuit Generator for Standard and Cryogenic Temperatures in 130-nm and 180-nm OpenPDKs | [10.1145/3676536.3676823](https://doi.org/10.1145/3676536.3676823) | 待补 |
| 2024 | JSSC | Hoi Lee | A High-Efficiency 40.68-MHz Single-Stage Dual-Output Regulating Rectifier With ZVS and Synchronous PFM Control for Wireless Powering | [10.1109/jssc.2024.3360916](https://doi.org/10.1109/jssc.2024.3360916) | 待补 |
| 2024 | JSSC | Flynn | A Multimode 157 μW 4-Channel 80 dBA-SNDR Speech Recognition Frontend With Direction-of-Arrival Correction Adaptive Beamformer | [10.1109/jssc.2023.3327967](https://doi.org/10.1109/jssc.2023.3327967) | ✓ |
| 2024 | JSSC | Flynn | An Anti-Aliasing-Filter-Assisted 3rd-Order VCO-Based CTDSM With NS-SAR Quantizer | [10.1109/jssc.2023.3345269](https://doi.org/10.1109/jssc.2023.3345269) | ✓ |
| 2024 | JSSC | Murmann | EMBER: Efficient Multiple-Bits-Per-Cell Embedded RRAM Macro for High-Density Digital Storage | [10.1109/jssc.2024.3387566](https://doi.org/10.1109/jssc.2024.3387566) | 待补 |
| 2024 | TCAS-II | Hoi Lee | A Tri-Mode Reconfigurable DC-DC Converter With Photovoltaic Energy Harvesting for Miniature IoT Batteries | [10.1109/tcsii.2024.3437449](https://doi.org/10.1109/tcsii.2024.3437449) | 待补 |
| 2024 | VLSI | Razavi | A 56-Gb/s 17-mW NRZ Receiver in 0.018 mm2 | [10.1109/vlsitechnologyandcir46783.2024.10631505](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631505) | 待补 |
| 2024 | VLSI | Flynn | A 79.2dB-SNDR Slope-Adaptive Dynamic Zoom-and-Track Incremental $\Delta\Sigma$ Neural Recording Frontend with Resolution-Preservative 192mV/ms Transient Tracking | [10.1109/vlsitechnologyandcir46783.2024.10631447](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631447) | 待补 |
| 2024 | VLSI | Murmann | Medusa: A 0.83/4.6 ${\mu}\mathrm{J}$/Frame 86/91.6%-CIFAR-10 TinyML Processor with Pipelined Pixel Streaming of Bottleneck Layers in 28nm CMOS | [10.1109/vlsitechnologyandcir46783.2024.10631387](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631387) | 待补 |
| 2023 | CICC | Razavi | A 6-bit 10-GS/s 17.6-mW CMOS ADC with 0.8-V supply | [10.1109/cicc57935.2023.10121287](https://doi.org/10.1109/cicc57935.2023.10121287) | 待补 |
| 2023 | ESSCIRC | Razavi | A Low-Power 28-GHz Beamforming Receiver with On-Chip LO Synthesis | [10.1109/esscirc59616.2023.10268710](https://doi.org/10.1109/esscirc59616.2023.10268710) | 待补 |
| 2023 | ESSCIRC | Murmann | EMBER: A 100 MHz, 0.86 mm2, Multiple-Bits-per-Cell RRAM Macro in 40 nm CMOS with Compact Peripherals and 1.0 pJ/bit Read Circuitry | [10.1109/esscirc59616.2023.10268807](https://doi.org/10.1109/esscirc59616.2023.10268807) | 待补 |
| 2023 | ISSCC | Hoi Lee | 30.9 A 90%-Efficiency 40.68MHz Single-Stage Dual-Output Regulating Rectifier with ZVS and Synchronous PFM Control for Wireless Powering | [10.1109/isscc42615.2023.10067331](https://doi.org/10.1109/isscc42615.2023.10067331) | 待补 |
| 2023 | JSSC | Murmann | A 0.6–1.8-mW 3.4-dB NF Mixer-First Receiver With an N-Path Harmonic-Rejection Transformer-Mixer | [10.1109/jssc.2022.3214226](https://doi.org/10.1109/jssc.2022.3214226) | 待补 |
| 2023 | JSSC | Razavi | A 300-GHz 52-mW CMOS Receiver With On-Chip LO Generation | [10.1109/jssc.2023.3257820](https://doi.org/10.1109/jssc.2023.3257820) | 待补 |
| 2023 | JSSC | Hoi Lee | A 40.68-MHz Active Rectifier With Cycle-Based On-/Off-Delay Compensation for High-Current Biomedical Implants | [10.1109/jssc.2022.3192523](https://doi.org/10.1109/jssc.2022.3192523) | 待补 |
| 2023 | JSSC | Razavi | A Study of Injection Locking in Oscillators and Frequency Dividers | [10.1109/jssc.2023.3244910](https://doi.org/10.1109/jssc.2023.3244910) | 待补 |
| 2023 | JSSC | Flynn | An 81.6 dB SNDR 15.625 MHz BW Third-Order CT SDM With a True Time-Interleaving Noise-Shaping Quantizer | [10.1109/jssc.2022.3228760](https://doi.org/10.1109/jssc.2022.3228760) | ✓ |
| 2023 | TCAS-I | Flynn | A Direct Frequency-Interleaving Continuous-Time Bandpass Delta-Sigma ADC | [10.1109/tcsi.2023.3289189](https://doi.org/10.1109/tcsi.2023.3289189) | ✓ |
| 2023 | TCAS-II | Razavi | Performance Bounds of ADC-Based Receivers Due to Clock Jitter | [10.1109/tcsii.2023.3257844](https://doi.org/10.1109/tcsii.2023.3257844) | 待补 |
| 2023 | TED | Murmann | Linearity Performance of Derivative Superposition in GaN HEMTs: A Device-to-Circuit Perspective | [10.1109/ted.2023.3259383](https://doi.org/10.1109/ted.2023.3259383) | 待补 |
| 2023 | VLSI | Flynn | A 0.024mm² 84.2dB-SNDR 1MHz-BW 3 rd -Order VCO-Based CTDSM with NS-SAR Quantizer (NSQ VCO CTDSM) | [10.23919/vlsitechnologyandcir57934.2023.10185345](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185345) | ✓ |
| 2023 | VLSI | Razavi | A 112-Gb/s 58-mW PAM4 Transmitter in 28-nm CMOS Technology | [10.23919/vlsitechnologyandcir57934.2023.10185362](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185362) | 待补 |
| 2023 | VLSI | Flynn | A 150-MS/s Fully Dynamic SAR-Assisted Pipeline ADC Using a Floating Ring Amplifier and Gain-Enhancing Miller Negative-C | [10.23919/vlsitechnologyandcir57934.2023.10185377](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185377) | ✓ |
| 2022 | ESSCIRC | Flynn | 6GS/s 8-channel CIC SAR TI-ADC with Neural Network Calibration | [10.1109/esscirc55480.2022.9911287](https://doi.org/10.1109/esscirc55480.2022.9911287) | ✓ |
| 2022 | ISCAS | Hoi Lee | A 200mA-Load 0.62fs-FOM Active-Capacitor-Assisted Dual-loop Output Capacitorless Low-Dropout Regulator in Standard 65nm CMOS | [10.1109/iscas48785.2022.9937523](https://doi.org/10.1109/iscas48785.2022.9937523) | 待补 |
| 2022 | ISCAS | Hoi Lee | A 3rd Order CT-ΣΔ Modulator with a Hybrid Loop Filter Employing Passive and Continuous-Time Delay Based Integrators | [10.1109/iscas48785.2022.9937919](https://doi.org/10.1109/iscas48785.2022.9937919) | 待补 |
| 2022 | ISCAS | Razavi | Circuit Bandwidth Requirements for NRZ and PAM4 Signals | [10.1109/iscas48785.2022.9937588](https://doi.org/10.1109/iscas48785.2022.9937588) | 待补 |
| 2022 | ISCAS | Razavi | Optimal Distribution of High-Speed Clocks on Transceiver Chips | [10.1109/iscas48785.2022.9937299](https://doi.org/10.1109/iscas48785.2022.9937299) | 待补 |
| 2022 | ISCAS | Razavi | Phase Noise Integration Limits for Jitter Calculation | [10.1109/iscas48785.2022.9937231](https://doi.org/10.1109/iscas48785.2022.9937231) | 待补 |
| 2022 | ISSCC | Hoi Lee | A 2-5MHz Multiple DC Output Hybrid Boost Converter with Scalable CR Boosting Scheme Achievi 1 ng 91% Efficie 1 ncy at a Conversion Ratio of 12 | [10.1109/isscc42614.2022.9731710](https://doi.org/10.1109/isscc42614.2022.9731710) | 待补 |
| 2022 | ISSCC | Hoi Lee | A 2.5-5MHz 87% Peak Efficiency 48V-to-1V Integrated Hybrid DC-DC Converter Adopting Ladder SC Network with Capacitor-Assisted Dual-Inductor Filtering | [10.1109/isscc42614.2022.9731764](https://doi.org/10.1109/isscc42614.2022.9731764) | 待补 |
| 2022 | ISSCC | Razavi | A 300GHz 52mW CMOS Receiver with On-Chip LO Generation | [10.1109/isscc42614.2022.9731745](https://doi.org/10.1109/isscc42614.2022.9731745) | 待补 |
| 2022 | ISSCC | Flynn | A Multimode 157μW 4-Channel 80dBA-SNDR Speech-Recognition Frontend With Self-DOA Correction Adaptive Beamformer | [10.1109/isscc42614.2022.9731571](https://doi.org/10.1109/isscc42614.2022.9731571) | ✓ |
| 2022 | JSSC | Razavi | A 0.4–6 GHz Receiver for Cellular and WiFi Applications | [10.1109/jssc.2022.3146080](https://doi.org/10.1109/jssc.2022.3146080) | 待补 |
| 2022 | JSSC | Hoi Lee | A 48–80-V Input 2-MHz Adaptive ZVT-Assisted Bus Converter With Light-Load Efficiency Improvement | [10.1109/jssc.2021.3130020](https://doi.org/10.1109/jssc.2021.3130020) | 待补 |
| 2022 | JSSC | Razavi | A 56-Gb/s 50-mW NRZ Receiver in 28-nm CMOS | [10.1109/jssc.2021.3109032](https://doi.org/10.1109/jssc.2021.3109032) | 待补 |
| 2022 | JSSC | Razavi | A 56-Gb/s 8-mW PAM4 CDR/DMUX With High Jitter Tolerance | [10.1109/jssc.2022.3153695](https://doi.org/10.1109/jssc.2022.3153695) | 待补 |
| 2022 | JSSC | Hoi Lee | A Wide-Input-Range Low-Profile Adaptive Delay Compensated Hysteretic LED Driver With Enhanced Current Accuracy | [10.1109/jssc.2022.3154371](https://doi.org/10.1109/jssc.2022.3154371) | 待补 |
| 2022 | JSSC | Flynn | An Eight-Element Frequency-Selective Acoustic Beamformer and Bitstream Feature Extractor | [10.1109/jssc.2021.3103727](https://doi.org/10.1109/jssc.2021.3103727) | ✓ |
| 2022 | JSSC | Murmann | CHIMERA: A 0.92-TOPS, 2.2-TOPS/W Edge AI Accelerator With 2-MByte On-Chip Foundry Resistive RAM for Efficient Training and Inference | [10.1109/jssc.2022.3140753](https://doi.org/10.1109/jssc.2022.3140753) | 待补 |
| 2022 | TCAS-I | Razavi | Relation Between INL and ACPR of RF DACs | [10.1109/tcsi.2022.3201491](https://doi.org/10.1109/tcsi.2022.3201491) | 待补 |
| 2022 | TCAS-II | Hoi Lee | A Continuous-Time Sigma-Delta Modulator With Continuous-Time Delay-Based Integrator | [10.1109/tcsii.2021.3127024](https://doi.org/10.1109/tcsii.2021.3127024) | 待补 |
| 2022 | TCAS-II | Flynn | TAICHI: A Tiled Architecture for In-Memory Computing and Heterogeneous Integration | [10.1109/tcsii.2021.3097035](https://doi.org/10.1109/tcsii.2021.3097035) | 待补 |
| 2022 | VLSI | Flynn | An 8-bit 20.7 TOPS/W Multi-Level Cell ReRAM-based Compute Engine | [10.1109/vlsitechnologyandcir46769.2022.9830490](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830490) | 待补 |
| 2022 | VLSI | Flynn | An 81.6dB SNDR 15.625MHz BW 3rd Order CT SDM with a True TI NS Quantizer | [10.1109/vlsitechnologyandcir46769.2022.9830207](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830207) | ✓ |
| 2021 | A-SSCC | Hoi Lee | A 87.2%-Efficiency 27.12MHz Current-Mode Wireless Power Receiver with Ramp-Assisted Energy Delivery Controller for Implantable Devices | [10.1109/a-sscc53895.2021.9634807](https://doi.org/10.1109/a-sscc53895.2021.9634807) | 待补 |
| 2021 | CICC | Hoi Lee | A 5-100V Input Low-Profile Adaptive Delay Compensated Hysteretic LED Driver with Enhanced Current Accuracy | [10.1109/cicc51472.2021.9431561](https://doi.org/10.1109/cicc51472.2021.9431561) | 待补 |
| 2021 | CICC | Flynn | A 650μW 4-channel 83dBA-SNDR Speech Recognition Front-End with Adaptive Beamforming and Feature Extraction | [10.1109/cicc51472.2021.9431579](https://doi.org/10.1109/cicc51472.2021.9431579) | ✓ |
| 2021 | ESSCIRC | Hoi Lee | A 40.68MHz Active Rectifier with Cycle-Based On/Off-Delay Compensation for Biomedical Implants | [10.1109/esscirc53450.2021.9567869](https://doi.org/10.1109/esscirc53450.2021.9567869) | 待补 |
| 2021 | ESSCIRC | Flynn | TaNS-DDRF: A 160-MHz Bandwidth 6-GHz Carrier Frequency Digital-Direct RF Transmitter for Wi-Fi 6E with Targeted Noise-Shaping | [10.1109/esscirc53450.2021.9567820](https://doi.org/10.1109/esscirc53450.2021.9567820) | ✓ |
| 2021 | ISSCC | Flynn | 10.3 A 100MHz-BW 68dB-SNDR Tuning-Free Hybrid-Loop DSM with an Interleaved Bandpass Noise-Shaping SAR Quantizer | [10.1109/isscc42613.2021.9366006](https://doi.org/10.1109/isscc42613.2021.9366006) | ✓ |
| 2021 | ISSCC | Razavi | 11.7 A 56Gb/s 50mW NRZ Receiver in 28nm CMOS | [10.1109/isscc42613.2021.9365997](https://doi.org/10.1109/isscc42613.2021.9365997) | 待补 |
| 2021 | JSSC | Hoi Lee | A 0.65-mW-to-1-W Photovoltaic Energy Harvester With Irradiance-Aware Auto-Configurable Hybrid MPPT Achieving >95% MPPT Efficiency and 2.9-ms FOCV Transient Time | [10.1109/jssc.2020.3042753](https://doi.org/10.1109/jssc.2020.3042753) | 待补 |
| 2021 | JSSC | Hoi Lee | A 1.2-A Dual-Output SC DC–DC Regulator With Continuous Gate-Drive Modulation Achieving ≤0.01-mV/mA Cross Regulation | [10.1109/jssc.2021.3057089](https://doi.org/10.1109/jssc.2021.3057089) | 待补 |
| 2021 | JSSC | Flynn | A 16-Element Fully Integrated 28-GHz Digital RX Beamforming Receiver | [10.1109/jssc.2021.3067504](https://doi.org/10.1109/jssc.2021.3067504) | ✓ |
| 2021 | JSSC | Flynn | A 17.8-MS/s Compressed Sensing Radar Accelerator Using a Spiking Neural Network | [10.1109/jssc.2020.3025864](https://doi.org/10.1109/jssc.2020.3025864) | ✓ |
| 2021 | JSSC | Hoi Lee | A 2-MHz 9–45-V Input High-Efficiency Three-Switch ZVS Step-Up/-Down Hybrid Converter | [10.1109/jssc.2020.3036757](https://doi.org/10.1109/jssc.2020.3036757) | 待补 |
| 2021 | JSSC | Flynn | A Hybrid-Loop Structure and Interleaved Noise-Shaped Quantizer for a Robust 100-MHz BW and 69-dB DR DSM | [10.1109/jssc.2021.3114319](https://doi.org/10.1109/jssc.2021.3114319) | ✓ |
| 2021 | TCAS-I | Murmann | A 7-bit 2 GS/s Time-Interleaved SAR ADC With Timing Skew Calibration Based on Current Integrating Sampler | [10.1109/tcsi.2020.3039252](https://doi.org/10.1109/tcsi.2020.3039252) | 待补 |
| 2021 | TCAS-I | Murmann | An 800 nW Switched-Capacitor Feature Extraction Filterbank for Sound Classification | [10.1109/tcsi.2020.3047035](https://doi.org/10.1109/tcsi.2020.3047035) | 待补 |
| 2021 | TMTT | Flynn | A 6-GHz MU-MIMO Eight-Element Direct Digital Beamforming TX Utilizing FIR H-Bridge DAC | [10.1109/tmtt.2021.3064318](https://doi.org/10.1109/tmtt.2021.3064318) | ✓ |
| 2021 | TVLSI | Murmann | Analog and Mixed-Signal Layout Automation Using Digital Place-and-Route Tools | [10.1109/tvlsi.2021.3105028](https://doi.org/10.1109/tvlsi.2021.3105028) | 待补 |
| 2021 | VLSI | Razavi | A 0.4-6 GHz Receiver for LTE and WiFi | [10.23919/vlsicircuits52068.2021.9492422](https://doi.org/10.23919/vlsicircuits52068.2021.9492422) | 待补 |
| 2021 | VLSI | Razavi | A 27-73 GHz Injection-Locked Frequency Divider | [10.23919/vlsicircuits52068.2021.9492457](https://doi.org/10.23919/vlsicircuits52068.2021.9492457) | 待补 |
| 2021 | VLSI | Flynn | A 300MHz-BW 38mW 37dB/40dB SNDR/DR Frequency-Interleaving Continuous-Time Bandpass Delta-Sigma ADC in 28nm CMOS | [10.23919/vlsicircuits52068.2021.9492383](https://doi.org/10.23919/vlsicircuits52068.2021.9492383) | ✓ |
| 2021 | VLSI | Razavi | A 56-Gb/s 8-mW PAM4 CDR/DMUX with High Jitter Tolerance | [10.23919/vlsicircuits52068.2021.9492414](https://doi.org/10.23919/vlsicircuits52068.2021.9492414) | 待补 |
| 2021 | VLSI | Murmann | CHIMERA: A 0.92 TOPS, 2.2 TOPS/W Edge AI Accelerator with 2 MByte On-Chip Foundry Resistive RAM for Efficient Training and Inference | [10.23919/vlsicircuits52068.2021.9492347](https://doi.org/10.23919/vlsicircuits52068.2021.9492347) | 待补 |
