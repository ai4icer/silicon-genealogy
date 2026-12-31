# 芯谱论文覆盖第六圈批次A补跑（Da Dalt / Jaeha Kim / Negar Reiskarimian / Nauta / Maloberti / Chae）

日期：2026-12-31。本批只写 `data/papers_pool6_batchA2.csv` 与本文件，未改主表/graph/site，未 commit/push。

> 姓名更正：任务书作「Nima Reiskarimian」，`data/graph.json` 与 `data/bios.csv` 中确切拼写为 **Negar Reiskarimian**（MIT，图内 1 篇 JSSC 2021），本批按 Negar 采集；其余 5 人拼写与图内一致（Nicola Da Dalt、Jaeha Kim、Bram Nauta、Franco Maloberti、Youngcheol Chae）。图内现有论文数：Da Dalt 5（2010–2013）、Jaeha Kim 3（2003–2013）、Negar Reiskarimian 1（2021）、Bram Nauta 8（2009–2018）、Franco Maloberti 4（2016–2023）、Youngcheol Chae 9（2021–2026）。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、请求间隔 4.5 秒、未并行；全部请求带 polite-pool mailto 参数且 User-Agent 含 mailto。每位先 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；再按前批补跑清单做 `query.author` + `query.container-title` 定向补召回 rows=300（Da Dalt JSSC/ISSCC/ESSCIRC/CICC/TCAS-I/SSCL；Jaeha Kim JSSC/ISSCC/CICC/VLSI/TCAS-I/ESSCIRC/DAC；Reiskarimian JSSC/ISSCC/RFIC/IMS/TMTT/ESSCIRC；Nauta JSSC/ISSCC/ESSCIRC/CICC/TCAS-I/ISCAS；Maloberti JSSC/TCAS-I/TCAS-II/ESSCIRC/ISCAS/SSCL；Chae JSSC/ISSCC/VLSI/CICC/TCAS-I/ESSCIRC/A-SSCC）；最后每人加 1 组机构限定补召回 rows=1000（Infineon / Seoul National University / MIT / University of Twente / University of Pavia / Yonsei University），零新增候选。检索请求共 50 个，全 200。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions 识别段（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入；container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TBioCAS 只认期刊、GLSVLSI/VLSI-TSA/VLSI-DAT 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal。
- 年份取 published-print（无则 published/published-online/issued），限 2021–2026。目标作者精确匹配（given+family 归一，连字符变体 Jae-Ha/Young-Cheol 一并核查，命中均为无连字符拼写）。排除 editorial/guest editorial/tutorial/short course/plenary/session/forum/erratum 等非研究条目；invited 研究论文保留（Jaeha Kim ASP-DAC 2025 invited 1 篇）。
- 消歧逐篇核机构署名+合著圈：Jaeha Kim 8 篇全 Seoul National University 署名或 SNU 合著圈（Dongsuk Jeon / Deog-Kyoon Jeong / Sigang Ryu / Scientific Analog），同名他人 0 篇入选；Negar Reiskarimian 全 MIT（早期 Columbia 合著圈 Krishnaswamy）；Bram Nauta 全 University of Twente 合著圈（Klumperink/van der Zee/Annema 等）；Franco Maloberti 全 University of Pavia / University of Macau（Martins 合著圈）；Youngcheol Chae 全 Yonsei University 合著圈。Nicola Da Dalt 2021–2026 在口径 venue 内精确匹配 0 篇（主查询+6 组定向+Infineon 机构限定均无命中），入选 0 为实测无命中、非未采集。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 既有 `papers_extra_pool*.csv`：DOI 集合 4,231、归一标题 4,325（去 ISSCC session 编号前缀）。批次内 DOI 无重复、无跨目标学者合著。会议/期刊不同版本（DOI 不同）按前批口径保留。topic 沿用主表 10 类标题关键词口径，未逐篇人工校订。
- 召回风险披露：Youngcheol Chae 主表已有 ISSCC 2021 两篇（10.1109/isscc42613.2021.9366021、10.1109/isscc42613.2021.9365995）本批检索未召回（相关性排序截断，机构限定亦未召回），说明 Chae（及同名较多的 Jaeha Kim）仍可能有少量漏检；已入选篇目本身均经逐 DOI 复核。
- 模型辅助仅作线索，结论以 Crossref 公开元数据逐项核实为准。

## 限流与复核

- 429 情况：**无**。检索 50 请求 + 逐 DOI 复核请求全 200（顺序、间隔 4.5 秒、mailto polite pool）。
- 逐 DOI 复核 `api.crossref.org/works/{doi}`（标题归一比对 + 年份 + 作者数，venue 由 container-title 归一）：**123/123 通过**，已复核 123 篇，待复核 0 篇。

## 候选 / 剔除 / 入选

- venue 命中 + 目标作者精确匹配候选（唯一 DOI）：**145 篇**；入选 CSV：**123 篇**；剔除 22 篇（已有 11、非研究 10、venue 口径外 1）。逐人篇数按合著计，本批无跨目标学者合著，合计与总数一致。
- Nicola Da Dalt：候选 0，入选 0（venue —；年份 —）。剔除 0 篇。
- Jaeha Kim：候选 8，入选 8（venue ASP-DAC 2、TCAS-I 2、TVLSI 1、ESSCIRC 1、TCAS-II 1、OJ-SSCS 1；年份 2025 2、2024 2、2021 2、2026 1、2022 1）。剔除 0 篇。
- Negar Reiskarimian：候选 11，入选 7（venue JSSC 3、RFIC 2、ISSCC 1、MWTL 1；年份 2024 3、2023 2、2026 1、2025 1）。剔除 4 篇。
- Bram Nauta：候选 41，入选 38（venue JSSC 22、TCAS-I 5、ISSCC 2、SSCL 2、TMTT 1、OJ-SSCS 1、VLSI 1、MWTL 1、ESSCIRC 1、ISCAS 1、TCAS-II 1；年份 2025 11、2026 10、2021 7、2023 5、2022 3、2024 2）。剔除 3 篇。
- Franco Maloberti：候选 21，入选 16（venue TCAS-II 6、TCAS-I 3、TBioCAS 2、JSSC 2、MWTL 1、ISCAS 1、TPEL 1；年份 2026 6、2022 3、2021 3、2023 2、2025 1、2024 1）。剔除 5 篇。
- Youngcheol Chae：候选 64，入选 54（venue JSSC 13、VLSI 13、A-SSCC 6、CICC 4、OJ-SSCS 4、TCAS-II 4、SSCL 4、TCAS-I 3、ESSCIRC 2、ISSCC 1；年份 2025 13、2023 10、2026 9、2021 9、2024 7、2022 6）。剔除 10 篇。
- venue 分布：JSSC 40、VLSI 14、TCAS-I 13、TCAS-II 12、OJ-SSCS 6、SSCL 6、A-SSCC 6、CICC 4、ESSCIRC 4、ISSCC 4、MWTL 3、ASP-DAC 2、RFIC 2、ISCAS 2、TBioCAS 2、TMTT 1、TVLSI 1、TPEL 1。
- 年份分布：2025 28、2026 27、2021 21、2023 19、2024 15、2022 13。
- topic 分布：transceiver/RF 40、ADC/DAC 34、sensor/reference 23、analog/mixed-signal 9、wireline/optical 5、PLL 4、power 4、digital/EDA 3、VCO/oscillator 1。

剔除清单：
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2026 ISSCC Tutorial: Interference Mitigation Techniques in Wireless Communication Systems（10.1109/isscc49663.2026.11626339，Negar Reiskarimian）
- 剔除[已有（DOI/归一标题查重命中）] 2026 JSSC A 40-nm 26.4 mW, 18.6 MS/s Image Reconstruction Processor for IoT Compressive Sensing（10.1109/jssc.2025.3596162，Youngcheol Chae）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2026 TCAS-I Erratum to "Design of Finger-Shaped CMOS Hall Sensor and Experimental Measurements"（10.1109/tcsi.2026.3731066，Franco Maloberti）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2025 ISSCC Short Course: Mixer-First and N-Path Architectures, Applications, and Research Directions（10.1109/isscc49661.2025.11075869，Bram Nauta）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2025 JSSC Guest Editorial Introduction to the Special Section on the 2025 IEEE International Solid-State Circuits Conference (ISSCC)（10.1109/jssc.2025.3626462，Negar Reiskarimian）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2025 OJ-SSCS IEEE Open Journal of the Solid-State Circuits Society Special Section on Data Converters（10.1109/ojsscs.2025.3561812，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2025 TCAS-II A Sub-1-V Capacitively-Biased Voltage Reference With an Auto-Zeroed Buffer and a TC of 18-ppm/°C（10.1109/tcsii.2024.3454348，Youngcheol Chae）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2024 ISSCC 1.2 Racing Down the Slopes of Moore’s Law（10.1109/isscc49657.2024.10454417，Bram Nauta）
- 剔除[已有（DOI/归一标题查重命中）] 2024 JSSC A 1024-Channel 268-nW/Pixel 36×36 μm <sup>2</sup> /Channel Data-Compressive Neural Recording IC for High-Bandwidth Brain–Computer Interfaces（10.1109/jssc.2023.3344798，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2023 TCAS-I A 10.8-to-37.4 Gb/s Reference-Less FD-Less Single-Loop Quarter-Rate Bang-Bang Clock and Data Recovery Employing Deliberate-Current- Mismatch Wide-Frequency-Acquisition Technique（10.1109/tcsi.2023.3263963，Franco Maloberti）
- 剔除[已有（DOI/归一标题查重命中）] 2023 VLSI A 1024-Channel 268 nW/pixel 36x36 μm<sup>2</sup>/ch Data-Compressive Neural Recording IC for High-Bandwidth Brain-Computer Interfaces（10.23919/vlsitechnologyandcir57934.2023.10185288，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2023 VLSI A 26.4mW, 18.6MS/s Image Reconstruction Processor for IoT Compressive Sensing（10.23919/vlsitechnologyandcir57934.2023.10185357，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2022 JSSC A 0.9-V 28-MHz Highly Digital CMOS Dual-RC Frequency Reference With ±200 ppm Inaccuracy From −40 °C to 85 °C（10.1109/jssc.2021.3135939，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2022 JSSC A Sub-0.25-pJ/bit 47.6-to-58.8-Gb/s Reference-Less FD-Less Single-Loop PAM-4 Bang-Bang CDR With a Deliberate-Current-Mismatch Frequency Acquisition Technique in 28-nm CMOS（10.1109/jssc.2022.3140778，Franco Maloberti）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2022 TCAS-II Overcoming the Transimpedance Limit: A Tutorial on Design of Low-Noise TIA（10.1109/tcsii.2022.3173155，Franco Maloberti）
- 剔除[venue口径外（VLSI-DAT，非VLSI Circuits）] 2022 VLSI Low-power Continuous-time Delta-sigma ADCs（10.1109/vlsi-dat54769.2022.9768088，Youngcheol Chae）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2021 ISSCC F2: Pushing the Frontiers in Accuracy for Data Converters and Analog Circuits（10.1109/isscc42613.2021.9365818，Youngcheol Chae）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2021 ISSCC SE4: ICs in PandemICs（10.1109/isscc42613.2021.9365824，Negar Reiskarimian）
- 剔除[已有（DOI/归一标题查重命中）] 2021 JSSC A 51-pJ/Pixel 33.7-dB PSNR 4× Compressive CMOS Image Sensor With Column-Parallel Single-Shot Compressive Sensing（10.1109/jssc.2021.3071875，Youngcheol Chae）
- 剔除[已有（DOI/归一标题查重命中）] 2021 JSSC Inductorless, Widely Tunable <i>N</i>-Path Shekel Circulators Based on Harmonic Engineering（10.1109/jssc.2021.3063383，Negar Reiskarimian）
- 剔除[已有（DOI/归一标题查重命中）] 2021 RFIC A Sub-0.25pJ/bit 47.6-to-58.8Gb/s Reference-Less FD-Less Single-Loop PAM-4 Bang-Bang CDR with a Deliberately-Current-Mismatch Frequency Acquisition Technique in 28nm CMOS（10.1109/rfic51843.2021.9490486，Franco Maloberti）
- 剔除[非研究条目（editorial/tutorial/plenary/session/forum/erratum）] 2021 RFIC RFIC Plenary Speaker 1: Transceiver Roadmap for 2035 and Beyond（10.1109/rfic51843.2021.9490421，Bram Nauta）

## 入选清单（evidence_url = DOI 公开页；复核列：✓ = 逐 DOI 复核通过，待 = 待复核）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | CICC | Youngcheol Chae | An 85.1dB-SNDR 1MHz-BW Noise-Shaping SAR ADC with kT/C Noise-Shaping and 96fF Sampling Capacitor | [10.1109/cicc65509.2026.11509542](https://doi.org/10.1109/cicc65509.2026.11509542) | ✓ |
| 2026 | JSSC | Bram Nauta | A 1-8 GHz, 190MHz BB BW Mixer-First Receiver With Bootstrapped Mixer Switches Achieving Over 16dBm In-Band IIP <sub>3</sub> | [10.1109/jssc.2025.3606117](https://doi.org/10.1109/jssc.2025.3606117) | ✓ |
| 2026 | JSSC | Bram Nauta | A 12.8-GS/s 16×-Interleaved SAR ADC With 38-GHz Input Bandwidth and &gt;6.3 ENOB for 1–32 GHz in 22 nm FDSOI | [10.1109/jssc.2026.3760332](https://doi.org/10.1109/jssc.2026.3760332) | ✓ |
| 2026 | JSSC | Bram Nauta | A 300- <i>μ</i> W BLE-Compliant Packet-Based Data-Agnostic Clock-Harvesting RX Achieving −85/−70 dBm Sensitivity for ±40/±15 ppm Accuracy | [10.1109/jssc.2026.3718973](https://doi.org/10.1109/jssc.2026.3718973) | ✓ |
| 2026 | JSSC | Bram Nauta | A 475-nW Area-Efficient Programmable Analog Feature Extraction Filterbank for Audio Classification | [10.1109/jssc.2026.3655426](https://doi.org/10.1109/jssc.2026.3655426) | ✓ |
| 2026 | JSSC | Youngcheol Chae | A Continuous-Time Zoom ADC With Coarse Noise-Shaping ADC and Interstage Low-Pass Filter | [10.1109/jssc.2025.3636273](https://doi.org/10.1109/jssc.2025.3636273) | ✓ |
| 2026 | JSSC | Youngcheol Chae | A Flying Push-Pull Current Neurostimulator With Body-Coupled Powering and Full-Duplex Communication for Multi-Site Stimulation | [10.1109/jssc.2026.3731165](https://doi.org/10.1109/jssc.2026.3731165) | ✓ |
| 2026 | JSSC | Bram Nauta | A Programmable Resolution Digital-to-Frequency or Period Converter With Sawtooth-Based Jitter Reduction | [10.1109/jssc.2025.3591756](https://doi.org/10.1109/jssc.2025.3591756) | ✓ |
| 2026 | JSSC | Youngcheol Chae | A Resistive Dynamically Biased Comparator With Flying Capacitors Achieving 118- <i>μ</i> V <sub>rms</sub> Input-Referred Noise at 1-GS/s in 28-nm FD-SOI | [10.1109/jssc.2026.3754053](https://doi.org/10.1109/jssc.2026.3754053) | ✓ |
| 2026 | JSSC | Youngcheol Chae | A SPAD Flash LiDAR Sensor With Push-Pull Analog Counter Achieving a 0.12% Depth Precision at a 70 m Depth Range | [10.1109/jssc.2026.3655000](https://doi.org/10.1109/jssc.2026.3655000) | ✓ |
| 2026 | JSSC | Bram Nauta | A “No Gain” Direct-Conversion IQ RF-to-Bits Receiver Without Active Linear Amplification | [10.1109/jssc.2025.3611114](https://doi.org/10.1109/jssc.2025.3611114) | ✓ |
| 2026 | JSSC | Negar Reiskarimian | Gain-Boosted N-Path Receiver With Harmonic Suppression and Scalable Clock Bootstrapping | [10.1109/jssc.2026.3676868](https://doi.org/10.1109/jssc.2026.3676868) | ✓ |
| 2026 | JSSC | Bram Nauta | Ultra-Low-Power Dynamic-Bias Comparators With Self-Clocked Latch in 65-nm CMOS | [10.1109/jssc.2025.3612157](https://doi.org/10.1109/jssc.2025.3612157) | ✓ |
| 2026 | JSSC | Bram Nauta | Wideband Simultaneous IM <sub> <b>2</b> </sub> and IM <sub> <b>3</b> </sub> Cancellation in FDSOI Resistive Step RF Attenuators | [10.1109/jssc.2025.3634465](https://doi.org/10.1109/jssc.2025.3634465) | ✓ |
| 2026 | MWTL | Franco Maloberti | A 32-Gb/s Continuous Time Linear Equalizer With Programmable Active Inductors Technique for Wide Channel Loss Compensation | [10.1109/lmwt.2026.3683504](https://doi.org/10.1109/lmwt.2026.3683504) | ✓ |
| 2026 | OJ-SSCS | Youngcheol Chae | Ultrafast Time-Compressive CMOS Image Sensors Based on Multitap Charge Modulators for Filming Light-In Flight | [10.1109/ojsscs.2026.3660622](https://doi.org/10.1109/ojsscs.2026.3660622) | ✓ |
| 2026 | TCAS-I | Franco Maloberti | Design of Finger-Shaped CMOS Hall Sensor and Experimental Measurements | [10.1109/tcsi.2026.3709612](https://doi.org/10.1109/tcsi.2026.3709612) | ✓ |
| 2026 | TCAS-I | Bram Nauta | When Is Analog Filtering and Frequency Translation by Aliasing Before A/D Conversion Power Efficient?—A Systematic Comparison | [10.1109/tcsi.2026.3734394](https://doi.org/10.1109/tcsi.2026.3734394) | ✓ |
| 2026 | TCAS-II | Franco Maloberti | A 12-bit 1.25-GS/s 164.3-dB FoM <sub>S</sub> Pipelined SAR ADC Featuring a Split SAR Stage With Input-Independent Transfer Switch | [10.1109/tcsii.2026.3735311](https://doi.org/10.1109/tcsii.2026.3735311) | ✓ |
| 2026 | TCAS-II | Franco Maloberti | A 12-bit 78.8-dB SFDR 625-MS/s Two-Step Pipelined-SAR ADC With Self-Adaptive Common-Mode Capacitor Multiplier | [10.1109/tcsii.2026.3719296](https://doi.org/10.1109/tcsii.2026.3719296) | ✓ |
| 2026 | TCAS-II | Franco Maloberti | A 6.12- <i>μ</i> W Low-Power 68-dB SNDR Delta--Sigma ADC With Novel Buffer-Based Integrators | [10.1109/tcsii.2026.3736913](https://doi.org/10.1109/tcsii.2026.3736913) | ✓ |
| 2026 | TCAS-II | Franco Maloberti | A 9-b 3–7.5-GHz 2.53-LSB-INL High-Linearity Phase Interpolator With CMOS-Signal-Targeted Calibration in 65-nm for High-Speed Data Links | [10.1109/tcsii.2026.3678518](https://doi.org/10.1109/tcsii.2026.3678518) | ✓ |
| 2026 | TMTT | Bram Nauta | Low-Spur Wideband Phase-Noise Suppression Technique for a Multiphase Ring Oscillator | [10.1109/tmtt.2026.3746674](https://doi.org/10.1109/tmtt.2026.3746674) | ✓ |
| 2026 | TVLSI | Jaeha Kim | Weighted Coding Scheme for Noise Reduction in Silicon Interposer of HBM | [10.1109/tvlsi.2025.3629742](https://doi.org/10.1109/tvlsi.2025.3629742) | ✓ |
| 2026 | VLSI | Youngcheol Chae | A 16-Channel Neural Recording IC with Spike-Driven Adaptive-Basis Compressive Sensing | [10.1109/vlsitechnologyandcir65830.2026.11577254](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577254) | ✓ |
| 2026 | VLSI | Youngcheol Chae | A 1MHz-BW 90.1dB-SNDR CT Zoom ADC with Mismatch Error Shaping Preserving Full-Scale Input Range | [10.1109/vlsitechnologyandcir65830.2026.11577370](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577370) | ✓ |
| 2026 | VLSI | Youngcheol Chae | A SPAD-Based iToF Flash LiDAR Sensor with a Coarse-Fine Operation Scheme Robust Against Strong Background Light | [10.1109/vlsitechnologyandcir65830.2026.11577413](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577413) | ✓ |
| 2025 | ASP-DAC | Jaeha Kim | Invited paper: Modeling and Simulation of Silicon Photonics Systems in SystemVerilog/XMODEL | [10.1145/3658617.3703934](https://doi.org/10.1145/3658617.3703934) | ✓ |
| 2025 | ASP-DAC | Jaeha Kim | WITCH: WeIghTed Coding Scheme for Crosstalk Reduction in High Bandwidth Memory | [10.1145/3658617.3697752](https://doi.org/10.1145/3658617.3697752) | ✓ |
| 2025 | CICC | Youngcheol Chae | A Resistive Dynamic Bias Comparator with Flying Capacitors Achieving 129µVrms Input-Referred Noise at 1GS/s in 28nm FD-SOI | [10.1109/cicc63670.2025.10983013](https://doi.org/10.1109/cicc63670.2025.10983013) | ✓ |
| 2025 | ESSCIRC | Youngcheol Chae | A 111-μW 100.8-dB DR Audio Continuous-Time Delta-Sigma Modulator Using Positive Feedback Amplifier | [10.1109/esserc66193.2025.11214012](https://doi.org/10.1109/esserc66193.2025.11214012) | ✓ |
| 2025 | ISSCC | Bram Nauta | A 12.8GS/s Sub-Sampling ADC Front-End With 38GHz Input Bandwidth and &gt;39dB SNDR for 1 to 32GHz in 22nm FDSOI | [10.1109/isscc49661.2025.10904786](https://doi.org/10.1109/isscc49661.2025.10904786) | ✓ |
| 2025 | ISSCC | Youngcheol Chae | SPAD Flash LiDAR with Chopped Analog Counter for 76m Range and 120klx Background Light | [10.1109/isscc49661.2025.10904623](https://doi.org/10.1109/isscc49661.2025.10904623) | ✓ |
| 2025 | JSSC | Bram Nauta | A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and &gt;39-dB SNDR for 1–32 GHz in 22-nm FDSOI | [10.1109/jssc.2025.3598874](https://doi.org/10.1109/jssc.2025.3598874) | ✓ |
| 2025 | JSSC | Bram Nauta | A Capacitive Stacking Mixer-First Receiver With Higher Order Capacitive Feedback | [10.1109/jssc.2024.3524278](https://doi.org/10.1109/jssc.2024.3524278) | ✓ |
| 2025 | JSSC | Bram Nauta | A Dual-Alternating-Slope Digital-to-Time Converter Leveraging Mismatch to Improve Delay Step Size | [10.1109/jssc.2024.3464236](https://doi.org/10.1109/jssc.2024.3464236) | ✓ |
| 2025 | JSSC | Bram Nauta | A Programmable Filtering and Frequency Translation by Aliasing IF Receiver With Alias and Harmonic Rejection | [10.1109/jssc.2024.3481879](https://doi.org/10.1109/jssc.2024.3481879) | ✓ |
| 2025 | JSSC | Youngcheol Chae | An Intrinsically Linear Multi-Rate Continuous-Time Zoom ADC Achieving 97.4-dB DR and 105.7-dB SFDR in 50-kHz Signal Bandwidth | [10.1109/jssc.2024.3407137](https://doi.org/10.1109/jssc.2024.3407137) | ✓ |
| 2025 | JSSC | Bram Nauta | Analysis and Design of a Low-Loss 1–10 GHz Capacitive Stacking <i>N</i>-Path Filter/Mixer | [10.1109/jssc.2024.3407241](https://doi.org/10.1109/jssc.2024.3407241) | ✓ |
| 2025 | OJ-SSCS | Youngcheol Chae | Recent Advances in Energy-Efficient and Temperature-Resilient Sensor Interfaces | [10.1109/ojsscs.2025.3634970](https://doi.org/10.1109/ojsscs.2025.3634970) | ✓ |
| 2025 | OJ-SSCS | Youngcheol Chae | Review of Energy Efficient Circuits Optimized for Single-Photon Avalanche Diodes in Medical Imaging Applications | [10.1109/ojsscs.2025.3648964](https://doi.org/10.1109/ojsscs.2025.3648964) | ✓ |
| 2025 | OJ-SSCS | Bram Nauta | Single-Trim Highly Accurate Frequency Reference Techniques | [10.1109/ojsscs.2025.3636845](https://doi.org/10.1109/ojsscs.2025.3636845) | ✓ |
| 2025 | RFIC | Negar Reiskarimian | A Harmonic-Suppressing Gain-Boosted N-Path Receiver with Clock Bootstrapping for IoT Applications | [10.1109/rfic61188.2025.11082864](https://doi.org/10.1109/rfic61188.2025.11082864) | ✓ |
| 2025 | SSCL | Bram Nauta | Dual-Junction Monolithically Integrated Monitoring Photodiode With a Two-Stage 18 GHz 18 pA/√Hz TIA in 22-nm FDSOI | [10.1109/lssc.2025.3615656](https://doi.org/10.1109/lssc.2025.3615656) | ✓ |
| 2025 | TCAS-I | Bram Nauta | A 0.4–0.9 V Supply Voltage-Flexible Third-Order Passive ΔΣ Modulator With Switched-Capacitor Loop Filter Achieving 71.9 dB Peak SNDR at 4 MHz Bandwidth | [10.1109/tcsi.2025.3536610](https://doi.org/10.1109/tcsi.2025.3536610) | ✓ |
| 2025 | TCAS-I | Youngcheol Chae | A 500-kS/s Continuous-Time Linear-Exponential Incremental ADC Achieving 90.1-dB DR and 103.1-dB SFDR | [10.1109/tcsi.2025.3529727](https://doi.org/10.1109/tcsi.2025.3529727) | ✓ |
| 2025 | TCAS-I | Youngcheol Chae | An 11-bit 360-MS/s Pipelined SAR ADC With Feedback Factor Compensation Using a Dynamic Negative-C-Assisted Residue Amplifier | [10.1109/tcsi.2024.3496490](https://doi.org/10.1109/tcsi.2024.3496490) | ✓ |
| 2025 | TCAS-I | Franco Maloberti | Analog Foreground Calibration of High-Resolution SAR ADC | [10.1109/tcsi.2025.3567445](https://doi.org/10.1109/tcsi.2025.3567445) | ✓ |
| 2025 | TCAS-I | Bram Nauta | Selectivity Versus Noise Trade-Offs in Resistively Driven Passive Switched-Capacitor Infinite Impulse Response Low-Pass Filters | [10.1109/tcsi.2025.3531706](https://doi.org/10.1109/tcsi.2025.3531706) | ✓ |
| 2025 | TCAS-II | Youngcheol Chae | A 10-Bit 500-MS/s Pipelined SAR ADC With Feedback Factor Compensation in 6-nm FinFET | [10.1109/tcsii.2025.3554297](https://doi.org/10.1109/tcsii.2025.3554297) | ✓ |
| 2025 | TCAS-II | Youngcheol Chae | A 10-GS/s 6-bit 0.014 mm <sup>2</sup> Switched-Capacitor DAC with Clock-Free DAC Core in 28-nm CMOS | [10.1109/tcsii.2025.3624058](https://doi.org/10.1109/tcsii.2025.3624058) | ✓ |
| 2025 | VLSI | Bram Nauta | A 0.5-0.8V 10-85 MS/s 12-Bit SAR ADC in 22nm FDSOI Utilizing an Inverter-Based Comparator Architecture | [10.23919/vlsitechnologyandcir65189.2025.11074903](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074903) | ✓ |
| 2025 | VLSI | Youngcheol Chae | A 10kHz-BW, 86.7dB-SNDR, 176.8dB-FoM, LNA-Embedded CT $\mathbf{\Delta}\mathbf{\Sigma}$ ADC for Closed-Loop Neural Recording | [10.23919/vlsitechnologyandcir65189.2025.11075123](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075123) | ✓ |
| 2025 | VLSI | Youngcheol Chae | A 91.2dB-SNDR 250kHz-BW CT Zoom ADC Achieving a 6-Bit Linear Zoom-in with Interstage LPF and 1.5-Bit DAC | [10.23919/vlsitechnologyandcir65189.2025.11075130](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075130) | ✓ |
| 2025 | VLSI | Youngcheol Chae | A Fully Balanced Biphasic Neurostimulator with Body-Coupled Powering and Full-Duplex Communication Via Baseband Load Shift Keying | [10.23919/vlsitechnologyandcir65189.2025.11075221](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075221) | ✓ |
| 2024 | ESSCIRC | Jaeha Kim | A 1.22fJ/cycle 17T Pseudo-Static True Single-Phase Clock Flip-Flop in 14nm FinFET CMOS | [10.1109/esserc62670.2024.10719564](https://doi.org/10.1109/esserc62670.2024.10719564) | ✓ |
| 2024 | ESSCIRC | Youngcheol Chae | A 13b 40MS/s SAR ADC with Robust kT/C Noise Cancellation using a Feedback Auxiliary Amplifier | [10.1109/esserc62670.2024.10719571](https://doi.org/10.1109/esserc62670.2024.10719571) | ✓ |
| 2024 | ISCAS | Franco Maloberti | A Delta-Sigma-Based Computing-In-Memory Macro Targeting Edge Computation | [10.1109/iscas58744.2024.10558023](https://doi.org/10.1109/iscas58744.2024.10558023) | ✓ |
| 2024 | ISSCC | Negar Reiskarimian | 5.2 0.25-to-4GHz Harmonic-Resilient Receiver with Built-In HR at Antenna and BB Achieving +14/+16.5dBm 3<sup>rd</sup>/5<sup>th</sup> IB Harmonic B1dB | [10.1109/isscc49657.2024.10454516](https://doi.org/10.1109/isscc49657.2024.10454516) | ✓ |
| 2024 | ISSCC | Bram Nauta | 5.5 A Stacking Mixer-First Receiver Achieving &gt;20dBm Adjacent-Channel IIP3 Consuming less than 25mW | [10.1109/isscc49657.2024.10454419](https://doi.org/10.1109/isscc49657.2024.10454419) | ✓ |
| 2024 | JSSC | Youngcheol Chae | A Highly Digital 143.2-dB DR Sub-1° Phase Error Impedance Monitoring IC With Pulsewidth Modulation Frontend | [10.1109/jssc.2023.3348119](https://doi.org/10.1109/jssc.2023.3348119) | ✓ |
| 2024 | JSSC | Negar Reiskarimian | Implementation and Application of Harmonic Reset Switching in Passive Mixers | [10.1109/jssc.2024.3462296](https://doi.org/10.1109/jssc.2024.3462296) | ✓ |
| 2024 | MWTL | Bram Nauta | Low TC<sub>L</sub>, High-Q Inductors in Standard CMOS | [10.1109/lmwt.2023.3338538](https://doi.org/10.1109/lmwt.2023.3338538) | ✓ |
| 2024 | RFIC | Negar Reiskarimian | A Blocker-Tolerant mm-Wave MIMO Receiver with Spatial Notch Filtering Using Non-Reciprocal Phase-Shifters for 5G Applications | [10.1109/rfic61187.2024.10599961](https://doi.org/10.1109/rfic61187.2024.10599961) | ✓ |
| 2024 | SSCL | Youngcheol Chae | A 23.9-μW 13.6-Bit Period Modulation-Based Capacitance-to-Digital Converter With Dynamic Current Mirror Front-End | [10.1109/lssc.2024.3382813](https://doi.org/10.1109/lssc.2024.3382813) | ✓ |
| 2024 | SSCL | Youngcheol Chae | A Compact Phase-Domain Delta–Sigma Time-to-Digital Converter With 8.5-ps Resolution for LiDAR Applications | [10.1109/lssc.2024.3382594](https://doi.org/10.1109/lssc.2024.3382594) | ✓ |
| 2024 | TCAS-I | Jaeha Kim | Fractionally-Spaced Equalizers as Clock and Data Recovery Loops | [10.1109/tcsi.2024.3392842](https://doi.org/10.1109/tcsi.2024.3392842) | ✓ |
| 2024 | VLSI | Youngcheol Chae | A 30fps $\mathbf{64}\times \mathbf{64}$ CMOS Flash LiDAR Sensor with Push-Pull Analog Counter Achieving 0.1% Depth Uncertainty at 70m Detection Range | [10.1109/vlsitechnologyandcir46783.2024.10631325](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631325) | ✓ |
| 2024 | VLSI | Youngcheol Chae | A 7.2inch 5.5Mpixel 600mW SPAD X-Ray Detector with 116.7 dB Dynamic Range | [10.1109/vlsitechnologyandcir46783.2024.10631519](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631519) | ✓ |
| 2024 | VLSI | Youngcheol Chae | A Wireless Neurostimulator Using Body-Coupled Link for Multisite Stimulation in Freely Behaving Animals | [10.1109/vlsitechnologyandcir46783.2024.10631531](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631531) | ✓ |
| 2023 | A-SSCC | Youngcheol Chae | A 23.9 µW 13.6-bit Period Modulation-Based Capacitance-to-Digital Converter with Dynamic Current Mirror Front-end Achieving Capacitor Range of 1 to 68 pF | [10.1109/a-sscc58667.2023.10347985](https://doi.org/10.1109/a-sscc58667.2023.10347985) | ✓ |
| 2023 | A-SSCC | Youngcheol Chae | An 11bit 360MS/s Pipelined SAR ADC with Dynamic Negative-C Assisted Residue Amplifier | [10.1109/a-sscc58667.2023.10347949](https://doi.org/10.1109/a-sscc58667.2023.10347949) | ✓ |
| 2023 | A-SSCC | Youngcheol Chae | An 8.5ps Resolution, $2000\mu\mathrm{m}^{2}$ Phase-Domain Delta-Sigma TDC for Lidar Applications | [10.1109/a-sscc58667.2023.10347976](https://doi.org/10.1109/a-sscc58667.2023.10347976) | ✓ |
| 2023 | CICC | Youngcheol Chae | A 243μW 97.4dB-DR 50kHz-BW Multi-Rate CT Zoom ADC with Inherent DAC Mismatch Tolerance | [10.1109/cicc57935.2023.10121244](https://doi.org/10.1109/cicc57935.2023.10121244) | ✓ |
| 2023 | ESSCIRC | Bram Nauta | A 50μW 2.45GHz Direct-Conversion RX with On-Chip LO with -84dBm Sensitivity for 1Mb/s GFSK | [10.1109/esscirc59616.2023.10268743](https://doi.org/10.1109/esscirc59616.2023.10268743) | ✓ |
| 2023 | ISCAS | Bram Nauta | Inverter Chain Buffer Optimization for N-path Filter Switch Drivers and Validation through Simulations in 22nm FD-SOI Technology | [10.1109/iscas46773.2023.10181574](https://doi.org/10.1109/iscas46773.2023.10181574) | ✓ |
| 2023 | JSSC | Youngcheol Chae | A 0.5-ms 47.5-nJ Resistor-to-Digital Converter for Resistive BTEX Sensor Achieving 0.1-to-5 ppb Resolution | [10.1109/jssc.2022.3197549](https://doi.org/10.1109/jssc.2022.3197549) | ✓ |
| 2023 | JSSC | Youngcheol Chae | A 113.3-dB Dynamic Range 600 Frames/s SPAD X-Ray Detector With Seamless Global Shutter and Time-Encoded Extrapolation Counter | [10.1109/jssc.2023.3302849](https://doi.org/10.1109/jssc.2023.3302849) | ✓ |
| 2023 | JSSC | Youngcheol Chae | A 65-dB-SNDR Pipelined SAR ADC Using PVT-Robust Capacitively Degenerated Dynamic Amplifier | [10.1109/jssc.2023.3235521](https://doi.org/10.1109/jssc.2023.3235521) | ✓ |
| 2023 | JSSC | Bram Nauta | A Predistortion-Less Digital MIMO Transmitter With DTC-Based Quadrature Imbalance Compensation | [10.1109/jssc.2023.3255741](https://doi.org/10.1109/jssc.2023.3255741) | ✓ |
| 2023 | JSSC | Bram Nauta | A Single-Trim Frequency Reference System With 0.7 ppm/°C From −63 °C to 165 °C Consuming 210 μW at 70 MHz | [10.1109/jssc.2023.3261600](https://doi.org/10.1109/jssc.2023.3261600) | ✓ |
| 2023 | JSSC | Negar Reiskarimian | Harmonic-Resilient Fully Passive Mixer-First Receiver for Software-Defined Radios | [10.1109/jssc.2023.3316594](https://doi.org/10.1109/jssc.2023.3316594) | ✓ |
| 2023 | MWTL | Negar Reiskarimian | Realization of Low-Loss Fully Passive Harmonic Rejection N-Path Filters | [10.1109/lmwt.2023.3271909](https://doi.org/10.1109/lmwt.2023.3271909) | ✓ |
| 2023 | OJ-SSCS | Youngcheol Chae | Design Techniques for Energy-Efficient Analog-to-Digital Converters | [10.1109/ojsscs.2023.3311418](https://doi.org/10.1109/ojsscs.2023.3311418) | ✓ |
| 2023 | TBioCAS | Franco Maloberti | An Implantable Wireless System for Remote Hemodynamic Monitoring of Heart Failure Patients | [10.1109/tbcas.2023.3273711](https://doi.org/10.1109/tbcas.2023.3273711) | ✓ |
| 2023 | TCAS-I | Franco Maloberti | A Hybrid Single-Inductor Bipolar Triple-Output DC–DC Converter With High-Quality Positive Outputs for AMOLED Displays | [10.1109/tcsi.2022.3211100](https://doi.org/10.1109/tcsi.2022.3211100) | ✓ |
| 2023 | TCAS-I | Bram Nauta | Hardware Implementations for Voice Activity Detection: Trends, Challenges and Outlook | [10.1109/tcsi.2022.3225717](https://doi.org/10.1109/tcsi.2022.3225717) | ✓ |
| 2023 | TCAS-II | Youngcheol Chae | A 0.9-V 6400-μm <sup>2</sup> Resistor-Based Temperature Sensor With a One-Point Trimmed 3σ Inaccuracy of ±0.64 °C from −50°C to 125 °C | [10.1109/tcsii.2023.3268166](https://doi.org/10.1109/tcsii.2023.3268166) | ✓ |
| 2023 | VLSI | Youngcheol Chae | A Highly-Digital PWM-Based Impedance Monitoring IC with 143.2dB DR and 17.7fF<sub>rms</sub> Resolution | [10.23919/vlsitechnologyandcir57934.2023.10185363](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185363) | ✓ |
| 2022 | A-SSCC | Youngcheol Chae | A 103.8-dB DR 25ps-to-35ns Resolution Time-to-Digital Converter with Dynamic Ring Oscillator for LiDAR Applications | [10.1109/a-sscc56115.2022.9980728](https://doi.org/10.1109/a-sscc56115.2022.9980728) | ✓ |
| 2022 | A-SSCC | Youngcheol Chae | A 6-bit 5.12-GS/s Flash ADC with Track-and-Hold Embedded Dynamic Preamplifier in 28nm CMOS | [10.1109/a-sscc56115.2022.9980652](https://doi.org/10.1109/a-sscc56115.2022.9980652) | ✓ |
| 2022 | JSSC | Youngcheol Chae | A 0.033-mm<sup>2</sup> 21.5-aF to 114.9-aF Resolution Continuous-Time Δ Σ Capacitance-to-Digital Converter Achieving Parasitic Capacitance Immunity Up to 480 pF | [10.1109/jssc.2022.3184531](https://doi.org/10.1109/jssc.2022.3184531) | ✓ |
| 2022 | JSSC | Bram Nauta | A 22-nm FDSOI CMOS Low-Noise Active Balun Achieving &lt; −44-dBc HD3 Up To 1.5-V<sub>p-p</sub> Output Swing Over 0.01–5.4-GHz for Direct RF Sampling Applications | [10.1109/jssc.2021.3103204](https://doi.org/10.1109/jssc.2021.3103204) | ✓ |
| 2022 | JSSC | Youngcheol Chae | A Miniaturized Wireless Neural Implant With Body-Coupled Power Delivery and Data Transmission | [10.1109/jssc.2022.3202795](https://doi.org/10.1109/jssc.2022.3202795) | ✓ |
| 2022 | JSSC | Bram Nauta | Low-Power High-Linearity Mixer-First Receiver Using Implicit Capacitive Stacking With 3× Voltage Gain | [10.1109/jssc.2021.3091942](https://doi.org/10.1109/jssc.2021.3091942) | ✓ |
| 2022 | TBioCAS | Franco Maloberti | An Energy-Efficient Bridge-to-Digital Converter for Implantable Pressure Monitoring Systems | [10.1109/tbcas.2022.3187828](https://doi.org/10.1109/tbcas.2022.3187828) | ✓ |
| 2022 | TCAS-I | Bram Nauta | Reconstructing Aliased Frequency Spectra by Using Multiple Sample Rates | [10.1109/tcsi.2021.3131273](https://doi.org/10.1109/tcsi.2021.3131273) | ✓ |
| 2022 | TCAS-II | Youngcheol Chae | A 1.5 V 2 GS/s 82.1 dB-SFDR Track and Hold Circuit Based on the Time-Divided Post-Distortion Cancelation Technique | [10.1109/tcsii.2022.3204031](https://doi.org/10.1109/tcsii.2022.3204031) | ✓ |
| 2022 | TCAS-II | Jaeha Kim | A 2.5–32 Gb/s Gen 5-PCIe Receiver With Multi-Rate CDR Engine and Hybrid DFE | [10.1109/tcsii.2022.3153396](https://doi.org/10.1109/tcsii.2022.3153396) | ✓ |
| 2022 | TCAS-II | Franco Maloberti | An Analog Multiplier Controlled Buck-Boost Converter | [10.1109/tcsii.2022.3189537](https://doi.org/10.1109/tcsii.2022.3189537) | ✓ |
| 2022 | TCAS-II | Franco Maloberti | An Incremental-ΔΣ ADC With 106-dB DR for Reconfigurable Class-D Audio Amplifiers | [10.1109/tcsii.2021.3130426](https://doi.org/10.1109/tcsii.2021.3130426) | ✓ |
| 2022 | VLSI | Youngcheol Chae | A 50 MS/s 65 dB-SNDR Pipelined SAR ADC using Capacitively Degenerated Two-Stage Dynamic Amplifier | [10.1109/vlsitechnologyandcir46769.2022.9830300](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830300) | ✓ |
| 2021 | A-SSCC | Youngcheol Chae | A 0.033-mm<sup>2</sup> 21.5-aF Resolution Continuous-Time Delta-Sigma Capacitance-to-Digital Converter with Parasitic Capacitance Immunity up to 480pF | [10.1109/a-sscc53895.2021.9634768](https://doi.org/10.1109/a-sscc53895.2021.9634768) | ✓ |
| 2021 | CICC | Youngcheol Chae | A Negative R-Assisted Amplifier on the Virtual Ground and Its Applications | [10.1109/cicc51472.2021.9431568](https://doi.org/10.1109/cicc51472.2021.9431568) | ✓ |
| 2021 | JSSC | Bram Nauta | 2.4-GHz Highly Selective IoT Receiver Front End With Power Optimized LNTA, Frequency Divider, and Baseband Analog FIR Filter | [10.1109/jssc.2020.3031493](https://doi.org/10.1109/jssc.2020.3031493) | ✓ |
| 2021 | JSSC | Bram Nauta | A 0.7–5.7 GHz Reconfigurable MIMO Receiver Architecture for Analog Spatial Notch Filtering Using Orthogonal Beamforming | [10.1109/jssc.2020.3028811](https://doi.org/10.1109/jssc.2020.3028811) | ✓ |
| 2021 | JSSC | Youngcheol Chae | A 134- <i>μ</i> W 99.4-dB SNDR Audio Continuous-Time Delta-Sigma Modulator With Chopped Negative-R and Tri-Level FIR-DAC | [10.1109/jssc.2020.3032152](https://doi.org/10.1109/jssc.2020.3032152) | ✓ |
| 2021 | JSSC | Youngcheol Chae | A 64 × 64 SPAD-Based Indirect Time-of-Flight Image Sensor With 2-Tap Analog Pulse Counters | [10.1109/jssc.2021.3094524](https://doi.org/10.1109/jssc.2021.3094524) | ✓ |
| 2021 | JSSC | Bram Nauta | A Baseband-Matching-Resistor Noise-Canceling Receiver With a Three-Stage Inverter-Only OpAmp for High In-Band IIP3 and Wide IF Applications | [10.1109/jssc.2020.3040148](https://doi.org/10.1109/jssc.2020.3040148) | ✓ |
| 2021 | JSSC | Franco Maloberti | A Hybrid Single-Inductor Bipolar-Output DC–DC Converter With Floating Negative Output for AMOLED Displays | [10.1109/jssc.2021.3062092](https://doi.org/10.1109/jssc.2021.3062092) | ✓ |
| 2021 | JSSC | Bram Nauta | A Single-Trim Frequency Reference Achieving ±120 ppm Accuracy From −50 °C to 170 °C | [10.1109/jssc.2021.3090682](https://doi.org/10.1109/jssc.2021.3090682) | ✓ |
| 2021 | JSSC | Franco Maloberti | A Time-Interleaved 2 <sup>nd</sup> -Order ΔΣ Modulator Achieving 5-MHz Bandwidth and 86.1-dB SNDR Using Digital Feed-Forward Extrapolation | [10.1109/jssc.2021.3060859](https://doi.org/10.1109/jssc.2021.3060859) | ✓ |
| 2021 | JSSC | Bram Nauta | Energy Efficient Startup of Crystal Oscillators Using Stepwise Charging | [10.1109/jssc.2021.3061032](https://doi.org/10.1109/jssc.2021.3061032) | ✓ |
| 2021 | OJ-SSCS | Jaeha Kim | Fast Validation of Mixed-Signal SoCs | [10.1109/ojsscs.2021.3122397](https://doi.org/10.1109/ojsscs.2021.3122397) | ✓ |
| 2021 | SSCL | Youngcheol Chae | A 0.6-V 86.5-dB DR 40-kHz BW Inverter-Based Continuous-Time Delta–Sigma Modulator With PVT-Robust Body-Biasing | [10.1109/lssc.2021.3119641](https://doi.org/10.1109/lssc.2021.3119641) | ✓ |
| 2021 | SSCL | Youngcheol Chae | A 348-μW 68.8-dB SNDR 20-MS/s Pipelined SAR ADC With a Closed-Loop Two-Stage Dynamic Amplifier | [10.1109/lssc.2021.3114318](https://doi.org/10.1109/lssc.2021.3114318) | ✓ |
| 2021 | SSCL | Bram Nauta | A Predistortion-Less Digital Transmitter With −50-dB ACLR Exploiting Output Conductance Linearization | [10.1109/lssc.2021.3112034](https://doi.org/10.1109/lssc.2021.3112034) | ✓ |
| 2021 | TCAS-I | Youngcheol Chae | A 2.1 mW 2 MHz-BW 73.8 dB-SNDR Buffer-Embedded Noise-Shaping SAR ADC | [10.1109/tcsi.2021.3109991](https://doi.org/10.1109/tcsi.2021.3109991) | ✓ |
| 2021 | TCAS-I | Jaeha Kim | A Time-Based Pipelined ADC Using Integrate-and-Fire Multiplying-DAC | [10.1109/tcsi.2021.3079338](https://doi.org/10.1109/tcsi.2021.3079338) | ✓ |
| 2021 | TCAS-II | Bram Nauta | Power Efficiency Model for MIMO Transmitters Including Memory Polynomial Digital Predistortion | [10.1109/tcsii.2020.3028493](https://doi.org/10.1109/tcsii.2020.3028493) | ✓ |
| 2021 | TPEL | Franco Maloberti | A 2.4-GHz CMOS Differential Class-DE Rectifier With Coupled Inductors | [10.1109/tpel.2021.3061703](https://doi.org/10.1109/tpel.2021.3061703) | ✓ |
| 2021 | VLSI | Youngcheol Chae | A 0.6V 86.5dB-DR 40kHz-BW Inverter-Based Continuous-Time Delta-Sigma Modulator with PVT-Robust Body-Biasing Technique | [10.23919/vlsicircuits52068.2021.9492519](https://doi.org/10.23919/vlsicircuits52068.2021.9492519) | ✓ |
| 2021 | VLSI | Youngcheol Chae | A 47.5nJ Resistor-to-Digital Converter for Detecting BTEX with 0.06ppb-Resolution | [10.23919/vlsicircuits52068.2021.9492408](https://doi.org/10.23919/vlsicircuits52068.2021.9492408) | ✓ |
