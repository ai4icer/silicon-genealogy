# 芯谱论文覆盖第五圈批次A（Pavan / Chen / Craninckx / Mazzanti / Stauth / Palermo / Nikolic / King Liu / Hong）

日期：2026-12-30。基线 commit 60fc5f6。本批只写 `data/papers_extra_pool5A.csv` 与本文件，未改主表/graph/site，未 commit。

> **部分完成警告（合并前必读）**：Crossref 请求在第 42 个请求时返回 HTTP 429，按硬停规则立即停止、未再发出任何 Crossref 请求。因此本批为部分结果：Pavan / Chen / Craninckx / Mazzanti / Stauth 五人主查询与定向补召回完成；Palermo 主查询完成、定向差最后 1 组（OJ-SSCS）；**Nikolic、King Liu 两人主查询未发出（本批入选 0，不代表无论文）**；Hong 主查询未发出，仅有其他学者查询中顺带召回且经机构消歧确证的 4 篇。逐 DOI 复核因硬停未做，184 篇全部标「待」。补跑清单见文末，合并入主表前应先补完未查学者与逐 DOI 复核。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、请求间隔 ≥4.2 秒，未并行；所有请求带 polite-pool mailto 参数且 User-Agent 含 mailto。每位先 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；再按易漏 venue 做 `query.author` + `query.container-title` 定向补召回 rows=300（Pavan SSCL/TCAS-II/ISCAS/ESSCIRC/OJ-SSCS/CICC；Chen SSCL/TCAS-II/CICC/ESSCIRC/VLSI/RFIC；Craninckx ESSCIRC/RFIC/IMS/SSCL/MWTL/TCAS-II；Mazzanti IMS/RFIC/MWTL/SSCL/ESSCIRC/TMTT；Stauth TPEL/JSSC/ISSCC/TCAS-I/CICC/ESSCIRC；Palermo JSSC/ISSCC/VLSI/CICC/TCAS-I/OJ-SSCS，其中 OJ-SSCS 组触发 429 未完成）。实际成功 41 请求（主查询 6 + 定向 35），第 42 请求 429 硬停。
- 主查询精确匹配末位位置：Pavan 第 158 位、Chen 第 856 位、Craninckx 第 490 位、Mazzanti 第 868 位、Stauth 第 36 位、Palermo 第 810 位，均在 rows=1000 内；Chen/Mazzanti/Palermo 末位靠后，召回完整性风险高于其他人，补跑时建议加机构限定复查。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions 识别段（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入（如 MWSCAS/APCCAS、BioCAS 会议、JESTPE、TBME、GLSVLSI/VLSI-TSA）。container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TBioCAS 只认期刊不认 BioCAS 会议。
- 年份取 published-print（无则 published/online/issued），限 2021–2026。目标作者精确匹配（given+family）；变体 1 篇：J. Craninckx（VLSI 2021，合著圈 Lagos/Markulic/Hershberg/Dermit/Shrivas/Martens 与其 JSSC 2022 版一致，作者首字母按同圈全名记录展开）。Stauth 图内 canonical 为 Jason Thaine Stauth，本批 CSV 按任务口径用 Jason T. Stauth；其余目标作者用图内 canonical，新作者用 Crossref 全名。排除 editorial/guest editorial/special section 导读/tutorial/session overview/correction/erratum/讣告等非研究条目；invited 研究/综述论文保留。
- 消歧逐篇核机构署名+合著圈：Pavan 全 IIT Madras（1 篇署名 Toronto Design Center、合著圈 IIT Madras 确证）；Chen 全 USC（Ming Hsieh ECE）；Craninckx 全 imec Leuven；Mazzanti 全 University of Pavia；Stauth 全 Dartmouth（Thayer School）；Palermo 全 Texas A&M；Hong 4 篇全 Fudan University（State Key Laboratory of Integrated Chips and Systems）。同名他人（如 Paolo Pavan、Franco Mazzanti）未入候选。排除名单作者合著命中 0 篇。
- 查重对照 `data/papers_extra.csv` + `data/graph.json` papers + 既有 `papers_extra_pool*.csv`：DOI 集合 3,384、归一标题 3,475（去 ISSCC session 编号前缀）；另做模糊标题查重（词项预筛 + difflib，≥0.80 命中 1 篇：Chen ISSCC 2021 MDLL 与已有 JSSC 2022 MDLL 为会议/期刊不同版本、DOI 不同，保留）。批次内 DOI 无重复；与并行 pool5 其他批次的合并去重待合并时做（落盘时仓内尚无其他 pool5 文件）。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- 模型辅助仅作线索，结论以公开元数据核实为准。

## 限流与复核

- 429 情况：**1 次**。前 41 请求全 200（带 mailto 的 polite pool），第 42 请求（Palermo OJ-SSCS 定向）返回 429，随即硬停，未重试、未换端点、未降速续跑；与并行批次共享同一出口是可能原因。
- 逐 DOI 复核 `api.crossref.org/works/{doi}`：**0/184 已复核，184 篇全部待复核**（硬停后未再发请求）。CSV 字段来自 Crossref 检索 API 同一注册库记录（标题/container/年份/作者顺序），evidence_url = DOI 公开页；合并前须补逐 DOI 复核，不一致者剔除。

## 候选 / 剔除 / 入选

- venue 命中 + 目标作者精确匹配候选（唯一 DOI，含 J. Craninckx 变体 1 篇）：**201 篇**；入选 CSV：**184 篇**；剔除 17 篇（已有 10、非研究 7）。逐人篇数按合著计，本批无跨目标学者合著，合计与总数一致。
- Shanthi Pavan：候选 29，入选 27（venue TCAS-I 11、TCAS-II 6、ISCAS 5、JSSC 3、ESSCIRC 1、SSCL 1；年份 2021 5、2022 7、2023 5、2024 3、2025 4、2026 3）。剔除已有 1、非研究 1。
- Mike Shuo-Wei Chen：候选 30，入选 25（venue ISSCC 7、CICC 5、JSSC 4、ESSCIRC 2、VLSI 2、ASP-DAC 2、DAC 2、RFIC 1；年份 2021 6、2022 8、2023 5、2024 3、2025 2、2026 1）。剔除已有 2、非研究 3；另有首字母/简称变体 ISSCC 2021 SE3 panel（Mike Chen，USC 署名）为非研究 session、未入候选。
- Jan Craninckx：候选 40，入选 35（venue JSSC 10、ESSCIRC 7、VLSI 5、ISSCC 2、TCAS-I 2、OJ-SSCS 1、SSCL 1、CICC 1、A-SSCC 1、IEEE Sensors Journal 1、ISCAS 1、RFIC 1、TCAS-II 1、TMTT 1；年份 2021 15、2022 7、2023 5、2024 2、2025 3、2026 3）。剔除已有 4、非研究 1；含 J. Craninckx 变体 1 篇。
- Andrea Mazzanti：候选 41，入选 38（venue JSSC 8、ESSCIRC 6、RFIC 4、TMTT 4、SSCL 4、TCAS-II 4、ISSCC 3、TCAS-I 2、MWTL 2、VLSI 1；年份 2021 6、2022 10、2023 5、2024 7、2025 3、2026 7）。剔除已有 2、非研究 1。
- Jason T. Stauth：候选 15，入选 14（venue ISSCC 5、JSSC 4、TPEL 3、CICC 2；年份 2021 4、2022 2、2023 4、2024 1、2026 3）。剔除非研究 1。CSV 作者名用 Jason T. Stauth（图内 canonical Jason Thaine Stauth）。
- Samuel Palermo：候选 42，入选 41（venue JSSC 6、SSCL 5、RFIC 5、ISCAS 5、ESSCIRC 4、CICC 3、TMTT 3、VLSI 3、IMS 2、TCAS-II 2、A-SSCC 1、ISSCC 1、TCAS-I 1；年份 2021 3、2022 6、2023 13、2024 9、2025 6、2026 4）。剔除已有 1；定向差 OJ-SSCS 1 组未查。另有 Sam Palermo OJ-SSCS editorial 1 篇非研究、未入候选。
- Borivoje Nikolic：候选 0，入选 0（venue —；年份 —）。**未查询**（429 硬停在主查询发出前），入选 0 为未采集、非无论文。
- Tsu-Jae King Liu：候选 0，入选 0（venue —；年份 —）。**未查询**（429 硬停在主查询发出前），入选 0 为未采集、非无论文。
- Zhiliang Hong：候选 4，入选 4（venue VLSI 2、SSCL 1、TBioCAS 1；年份 2024 2、2025 2）。**主查询未发出**；4 篇为其他学者查询顺带召回、Fudan 署名逐篇确证，覆盖不完整。
- venue 分布：JSSC 35、ESSCIRC 20、ISSCC 18、TCAS-I 16、TCAS-II 13、VLSI 13、SSCL 12、CICC 11、RFIC 11、ISCAS 11、TMTT 8、TPEL 3、IMS 2、A-SSCC 2、ASP-DAC 2、DAC 2、MWTL 2、OJ-SSCS 1、TBioCAS 1、IEEE Sensors Journal 1。
- 年份分布：2021 39、2022 40、2023 37、2024 27、2025 20、2026 21。
- topic 分布：transceiver/RF 48、ADC/DAC 47、analog/mixed-signal 23、wireline/optical 22、VCO/oscillator 14、power 13、PLL 6、sensor/reference 6、digital/EDA 4、device 1。

剔除清单：
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2024 ISSCC Tutorial: Fundamentals of Continuous-Time ADCs（10.1109/isscc49657.2024.11007234，Shanthi Pavan）
- 剔除[已有（DOI/归一标题查重命中）] 2022 CICC A 0.37mm<sup>2</sup> 250kHz-BW 95dB-SNDR CTDSM with Low-Cost 2<sup>nd</sup>-order Vector-Quantizer DEM（10.1109/cicc53496.2022.9772865，Shanthi Pavan）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2025 OJ-SSCS IEEE Open Journal of the Solid-State Circuits Society Special Section on Data Converters（10.1109/ojsscs.2025.3561812，Mike Shuo-Wei Chen）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2021 ISSCC Session 11 Overview: Advanced Wireline Links and Techniques（10.1109/isscc42613.2021.9365823，Mike Shuo-Wei Chen）
- 剔除[已有（DOI/归一标题查重命中）] 2022 JSSC A Fractional-<i>N</i> Digital MDLL With Background Two-Point DTC Calibration（10.1109/jssc.2021.3098009，Mike Shuo-Wei Chen）
- 剔除[已有（DOI/归一标题查重命中）] 2024 JSSC Fractional-N Digital MDLL With Injection-Error Scrambling and Calibration（10.1109/jssc.2023.3320886，Mike Shuo-Wei Chen）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2024 JSSC Guest Editorial Introduction to the Special Section on the 2023 IEEE International Solid-State Circuits Conference (ISSCC)（10.1109/jssc.2023.3328667，Mike Shuo-Wei Chen）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2025 TCAS-I Guest Editorial TCAS-I Special Issue on the ESSERC 2024 Conference（10.1109/tcsi.2025.3589034，Jan Craninckx）
- 剔除[已有（DOI/归一标题查重命中）] 2024 JSSC A 16-GHz Background-Calibrated Duty-Cycled FMCW Charge-Pump PLL（10.1109/jssc.2023.3331519，Jan Craninckx）
- 剔除[已有（DOI/归一标题查重命中）] 2023 ISSCC 4.1 A 16GHz, $41\text{kHz}_{\text{rms}}$ Frequency Error, Background-Calibrated, Duty-Cycled FMCW Charge-Pump PLL（10.1109/isscc42615.2023.10067404，Jan Craninckx）
- 剔除[已有（DOI/归一标题查重命中）] 2022 TCAS-II A Compact, Low-Power Analog Front-End With Event-Driven Input Biasing for High-Density Neural Recording in 22-nm FDSOI（10.1109/tcsii.2021.3111257，Jan Craninckx）
- 剔除[已有（DOI/归一标题查重命中）] 2022 VLSI Scalable 1.4 μW cryo-CMOS SP4T multiplexer operating at 10 mK for high-fidelity superconducting qubit measurements（10.1109/vlsitechnologyandcir46769.2022.9830396，Jan Craninckx）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2021 TCAS-II Doubly-Tuned Transformer Networks: A Tutorial（10.1109/tcsii.2020.3046021，Andrea Mazzanti）
- 剔除[已有（DOI/归一标题查重命中）] 2026 JSSC A Wideband Digitally Assisted Frequency Tripler With Adaptively Optimized Output Power in 55-nm SiGe BiCMOS（10.1109/jssc.2026.3666591，Andrea Mazzanti）
- 剔除[已有（DOI/归一标题查重命中）] 2026 RFIC A 25.4 fs Jitter Fractional-N Digital PLL with an LC-Based Power-Gated Oscillator and Series-Resonance DCO（10.1109/rfic70222.2026.11602305，Andrea Mazzanti）
- 剔除[非研究条目（editorial/tutorial/session overview 等）] 2021 JSSC Guest Editorial Introduction to the Special Issue on the 2021 IEEE International Solid-State Circuits Conference (ISSCC)（10.1109/jssc.2021.3121154，Jason T. Stauth）
- 剔除[已有（DOI/归一标题查重命中）] 2024 JSSC A Radiation-Hardened 15–22-GHz Frequency Synthesizer in 22-nm FinFET（10.1109/jssc.2024.3380589，Samuel Palermo）

## 补跑清单（429 冷却后）

- Palermo 定向 1 组：OJ-SSCS。
- Nikolic 主查询 rows=1000 + 定向 8 组：DAC/ICCAD/DATE/TCAD/TVLSI/VLSI/IEDM/TED。
- King Liu 主查询 rows=1000 + 定向 6 组：IEDM/TED/EDL/VLSI/Nature Electronics/JEDS。
- Hong 主查询 rows=1000 + 定向 7 组：IMS/RFIC/MWTL/SSCL/TCAS-II/ESSCIRC/A-SSCC（须 Fudan 署名/合著圈消歧，同名多）。
- Chen/Mazzanti/Palermo 机构限定复查（主查询精确匹配末位靠后）。
- 本批 184 篇逐 DOI 复核。

## 入选清单（evidence_url = DOI 公开页；复核列：✓ = 逐 DOI 复核通过，待 = 待复核）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | CICC | Samuel Palermo | A 0.0012mm <sup>2</sup> 2.4mW 7-bit 3.5GS/s Single-Channel Time-Domain ADC with Folder, Time Amplifier, and Identical Coarse/Fine TDCs in 16nm FinFET | [10.1109/cicc65509.2026.11509616](https://doi.org/10.1109/cicc65509.2026.11509616) | 待 |
| 2026 | ESSCIRC | Jan Craninckx | A 5nm 8-phase clock generator based on a feed-forward delay line for 175GSps wireline ADCs | [10.1109/esserc71398.2026.11782102](https://doi.org/10.1109/esserc71398.2026.11782102) | 待 |
| 2026 | ESSCIRC | Andrea Mazzanti | A 75 - 170 GHz Active Mixer based on Time-Varying Transconductance Modulated by a Passive Current-Domain LO Feed in 22 nm FDSOI | [10.1109/esserc71398.2026.11781980](https://doi.org/10.1109/esserc71398.2026.11781980) | 待 |
| 2026 | ESSCIRC | Mike Shuo-Wei Chen | A Reconfigurable 16/20 GS/s 7/6 ENOB Voltage/Time Hybrid ADC With Embedded Time Amplifier and VTC Time Borrowing Achieving 150.6/148.1 dB Schreier FoM | [10.1109/esserc71398.2026.11782060](https://doi.org/10.1109/esserc71398.2026.11782060) | 待 |
| 2026 | ISSCC | Jan Craninckx | 11.5 A Compact 7b 175GS/s Linearized Time-Interleaved Slope ADC with Switched Input Buffers | [10.1109/isscc49663.2026.11409101](https://doi.org/10.1109/isscc49663.2026.11409101) | 待 |
| 2026 | ISSCC | Andrea Mazzanti | A 48-to-82.5GHz CMOS Split-Tail Gilbert-Cell Frequency Doubler Achieving 11% PAE at 8.5dBm Output Power | [10.1109/isscc49663.2026.11409289](https://doi.org/10.1109/isscc49663.2026.11409289) | 待 |
| 2026 | ISSCC | Jason T. Stauth | A Fully Integrated Bidirectional 5-Level Isolated DC-DC Converter with 42.5% Efficiency and 170mW/mm <sup>2</sup> Transformer Power Density | [10.1109/isscc49663.2026.11409225](https://doi.org/10.1109/isscc49663.2026.11409225) | 待 |
| 2026 | JSSC | Samuel Palermo | A 20-Gb/s, 2.93-pJ/bit Jitter-Filtering Retimer With 173-MHz, 1-UI <sub>pp</sub> Jitter Tolerance in 28-nm CMOS | [10.1109/jssc.2026.3742839](https://doi.org/10.1109/jssc.2026.3742839) | 待 |
| 2026 | JSSC | Jan Craninckx | A 7-bit 150-GSa/s DAC in 5-nm FinFET CMOS | [10.1109/jssc.2026.3654029](https://doi.org/10.1109/jssc.2026.3654029) | 待 |
| 2026 | JSSC | Jason T. Stauth | A Fully Integrated, Bidirectional, Isolated DC--DC Converter With Distributed 5-Level Driver and Multi-Winding Transformer | [10.1109/jssc.2026.3731154](https://doi.org/10.1109/jssc.2026.3731154) | 待 |
| 2026 | JSSC | Andrea Mazzanti | Design Insights Into Sixth-Order Matching Networks for a 105–175-GHz Ultra-Wideband SiGe BiCMOS LNA | [10.1109/jssc.2025.3595668](https://doi.org/10.1109/jssc.2025.3595668) | 待 |
| 2026 | JSSC | Andrea Mazzanti | High-Efficiency E-Band Frequency Octupler Using Split-Tail CMOS Gilbert-Cell Doublers | [10.1109/jssc.2026.3749197](https://doi.org/10.1109/jssc.2026.3749197) | 待 |
| 2026 | JSSC | Samuel Palermo | Modern Wireline Transceivers | [10.1109/jssc.2025.3642231](https://doi.org/10.1109/jssc.2025.3642231) | 待 |
| 2026 | RFIC | Andrea Mazzanti | A Single-Stage Feedback-Feedforward D-Band LNA in SiGe BiCMOS | [10.1109/rfic70222.2026.11602208](https://doi.org/10.1109/rfic70222.2026.11602208) | 待 |
| 2026 | RFIC | Andrea Mazzanti | Cross-Coupled Cmos Series-Resonance VCO with 3Rd-Harmonic Output and −142 dBc/Hz Phase Noise at 10 MHz Offset from 29.7 GHz | [10.1109/rfic70222.2026.11602291](https://doi.org/10.1109/rfic70222.2026.11602291) | 待 |
| 2026 | TCAS-I | Shanthi Pavan | Continuous-Time Pipelined Analog-to-Digital Conversion With Background Reconstruction-Filter Tracking | [10.1109/tcsi.2026.3701062](https://doi.org/10.1109/tcsi.2026.3701062) | 待 |
| 2026 | TCAS-I | Shanthi Pavan | Noise-Power-Linearity Trade-Offs in Bandpass Active Filters and Bandpass Continuous-Time Pipelined Analog-to-Digital Converters | [10.1109/tcsi.2026.3697138](https://doi.org/10.1109/tcsi.2026.3697138) | 待 |
| 2026 | TCAS-I | Andrea Mazzanti | On the Upconversion of the Cross-Coupled Pair 1/ <i>f</i> Noise Into Phase Noise in Current-Biased Class-B CMOS Oscillators | [10.1109/tcsi.2025.3602924](https://doi.org/10.1109/tcsi.2025.3602924) | 待 |
| 2026 | TCAS-II | Shanthi Pavan | Jitter Analysis and Suppression in CT Bandpass Delta–Sigma Modulators With FIR Feedback | [10.1109/tcsii.2026.3723714](https://doi.org/10.1109/tcsii.2026.3723714) | 待 |
| 2026 | TMTT | Samuel Palermo | A 15–25-GHz Dual-Differential Photonic Front-End With Silicon Traveling-Wave Mach–Zehnder Modulator and 22-nm CMOS Driver | [10.1109/tmtt.2025.3645603](https://doi.org/10.1109/tmtt.2025.3645603) | 待 |
| 2026 | TPEL | Jason T. Stauth | A Multilevel Pseudo-Resonant Switched-Capacitor Gate-Drive IC With Sub-Nanosecond Step Tuning | [10.1109/tpel.2025.3622909](https://doi.org/10.1109/tpel.2025.3622909) | 待 |
| 2025 | ESSCIRC | Samuel Palermo | A 100Gb/s 1.32pJ/b PAM4 Optical Receiver with Digital CDR in 28nm CMOS | [10.1109/esserc66193.2025.11214097](https://doi.org/10.1109/esserc66193.2025.11214097) | 待 |
| 2025 | ESSCIRC | Samuel Palermo | A 12-to-20Gb/s, 2.93-pJ/Bit Jitter-Filtering Retimer with High Input Jitter Tolerance in 28nm CMOS | [10.1109/esserc66193.2025.11214117](https://doi.org/10.1109/esserc66193.2025.11214117) | 待 |
| 2025 | ESSCIRC | Shanthi Pavan | A 68.5 Db SNDR, 50 MHz Bandwidth, $800 \text{MS}/\mathrm{s}$ Bandpass CT-Pipeline ADC in 65 Nm CMOS | [10.1109/esserc66193.2025.11213990](https://doi.org/10.1109/esserc66193.2025.11213990) | 待 |
| 2025 | IMS | Samuel Palermo | A 22nm CMOS 15-25GHz Dual-Differential Driver for RF Silicon Photonic Front-End | [10.1109/ims40360.2025.11103878](https://doi.org/10.1109/ims40360.2025.11103878) | 待 |
| 2025 | ISCAS | Shanthi Pavan | A “Nyquist-Like” Noise Theorem for Linear Periodically-Switched RLC Networks | [10.1109/iscas56072.2025.11044013](https://doi.org/10.1109/iscas56072.2025.11044013) | 待 |
| 2025 | ISSCC | Mike Shuo-Wei Chen | 11.2 A Blocker-Tolerant Receiver with VCO-Based Non-Uniform Multi-Level Time-Approximation Filter with −36dB EVM in 28nm CMOS | [10.1109/isscc49661.2025.10904562](https://doi.org/10.1109/isscc49661.2025.10904562) | 待 |
| 2025 | ISSCC | Mike Shuo-Wei Chen | 26.1: A 24GHz Direct Digital Transmitter Using Multiphase Subharmonic Switching PA Achieving 3.2Gb/s Data Rate and −30.8dB EVM in 65nm CMOS | [10.1109/isscc49661.2025.10904580](https://doi.org/10.1109/isscc49661.2025.10904580) | 待 |
| 2025 | ISSCC | Andrea Mazzanti | 33.3 A 125-to-170GHz Power-Efficient Phase Shifter in SiGe BiCMOS with Outphasing Gain and Phase Corrections | [10.1109/isscc49661.2025.10904520](https://doi.org/10.1109/isscc49661.2025.10904520) | 待 |
| 2025 | JSSC | Andrea Mazzanti | AM–AM and AM–PM Distortion in <i>D</i> -Band BiCMOS Vector-Interpolation Phase Shifters | [10.1109/jssc.2024.3464863](https://doi.org/10.1109/jssc.2024.3464863) | 待 |
| 2025 | OJ-SSCS | Jan Craninckx | A 70-MHz Bandwidth Time-Interleaved Noise-Shaping SAR-Assisted Delta-Sigma ADC With Digital Cross-Coupling in 28-nm CMOS | [10.1109/ojsscs.2024.3520525](https://doi.org/10.1109/ojsscs.2024.3520525) | 待 |
| 2025 | SSCL | Samuel Palermo | A 19.5-GHz Radiation-Hardened Sub-Sampled PLL With Quad-Core VCO in 16-nm FinFET Achieving Sub-50 fs Jitter | [10.1109/lssc.2025.3610901](https://doi.org/10.1109/lssc.2025.3610901) | 待 |
| 2025 | SSCL | Samuel Palermo | A 56-Gb/s DAC/ADC-Based Multicarrier Transceiver With TX Polar DSP and RX MIMO-DSP for >40-dB Loss Channel | [10.1109/lssc.2025.3562615](https://doi.org/10.1109/lssc.2025.3562615) | 待 |
| 2025 | SSCL | Zhiliang Hong | A 560 μ W, 6 fA/√Hz, 146 dB-DR Ultrasensitive Current Readout Circuit for PWM-Dimming-Tolerant Under-Display Ambient Light Sensors | [10.1109/lssc.2025.3626378](https://doi.org/10.1109/lssc.2025.3626378) | 待 |
| 2025 | SSCL | Jan Craninckx | A Scalable mK DC Demultiplexer With Extremely Low OFF-Leakage CMOS Switches for Biasing of Spin Qubits | [10.1109/lssc.2025.3591584](https://doi.org/10.1109/lssc.2025.3591584) | 待 |
| 2025 | TBioCAS | Zhiliang Hong | A 153.4 dB-DR PPG Recording IC With Extended Counting and Hardware Reuse | [10.1109/tbcas.2024.3517834](https://doi.org/10.1109/tbcas.2024.3517834) | 待 |
| 2025 | TCAS-I | Shanthi Pavan | Weak Nonlinearities in Active Filters and Continuous-Time Pipeline ADCs | [10.1109/tcsi.2025.3571932](https://doi.org/10.1109/tcsi.2025.3571932) | 待 |
| 2025 | TCAS-II | Shanthi Pavan | Noise in Periodically-Switched RLC Networks | [10.1109/tcsii.2025.3590451](https://doi.org/10.1109/tcsii.2025.3590451) | 待 |
| 2025 | TMTT | Andrea Mazzanti | Analysis and Design of a Dual-Core <i>D</i>-Band Colpitts Oscillator With 150-GHz Third-Harmonic Extraction in 22-nm CMOS FD-SOI | [10.1109/tmtt.2024.3422094](https://doi.org/10.1109/tmtt.2024.3422094) | 待 |
| 2025 | VLSI | Samuel Palermo | A 46GS/s 7-Bit Time-Interleaved Time-Domain ADC with Synthesizable Unit ADCs in 16nm FinFET | [10.23919/vlsitechnologyandcir65189.2025.11075030](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075030) | 待 |
| 2025 | VLSI | Jan Craninckx | A 7-Bit 150-GSa/s DAC in 5nm FinFET CMOS | [10.23919/vlsitechnologyandcir65189.2025.11075168](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075168) | 待 |
| 2024 | A-SSCC | Samuel Palermo | A 56Gbps ADC/DAC-Based Jitter-Robust Multicarrier Transceiver with RX MIMO-DSP for > 40dB Loss Channel | [10.1109/a-sscc60305.2024.10848606](https://doi.org/10.1109/a-sscc60305.2024.10848606) | 待 |
| 2024 | CICC | Jason T. Stauth | A Pseudo-Adiabatic Switched-Capacitor Gate Driver for Si and GaN FETs Achieving >5x Power Reduction | [10.1109/cicc60959.2024.10528993](https://doi.org/10.1109/cicc60959.2024.10528993) | 待 |
| 2024 | ESSCIRC | Samuel Palermo | A 25.6-60.0 GHz LNA with Inter-Stage Magnetic Coupling for Dual-Resonance Bandwidth Extension in 16nm-FinFET | [10.1109/esserc62670.2024.10719582](https://doi.org/10.1109/esserc62670.2024.10719582) | 待 |
| 2024 | ESSCIRC | Samuel Palermo | A 80 Gb/s PAM4 CMOS Transmitter Integrated with Two-Segment Silicon Microring Modulator | [10.1109/esserc62670.2024.10719553](https://doi.org/10.1109/esserc62670.2024.10719553) | 待 |
| 2024 | ESSCIRC | Andrea Mazzanti | A D-Band LNA Exploiting Ultra-Wideband Sixth-Order Matching Networks in SiGe BiCMOS | [10.1109/esserc62670.2024.10719560](https://doi.org/10.1109/esserc62670.2024.10719560) | 待 |
| 2024 | ESSCIRC | Andrea Mazzanti | D-band Stacked Common-Base Power Amplifier with 19.2dBm oP<sub>1dB</sub> in 55 nm SiGe BiCMOS | [10.1109/esserc62670.2024.10719544](https://doi.org/10.1109/esserc62670.2024.10719544) | 待 |
| 2024 | ISCAS | Shanthi Pavan | Systematic Development of CMOS PTAT Circuits | [10.1109/iscas58744.2024.10557945](https://doi.org/10.1109/iscas58744.2024.10557945) | 待 |
| 2024 | ISSCC | Jan Craninckx | 22.5 A 42GS/s 7b 16nm Massively Time-Interleaved Slope-ADC | [10.1109/isscc49657.2024.10454361](https://doi.org/10.1109/isscc49657.2024.10454361) | 待 |
| 2024 | ISSCC | Mike Shuo-Wei Chen | 5.3 A 0.072mm<sup>2</sup> 18-to-21GHz Non-Uniform Sub-Sampling Receiver with a Non-Uniform Discrete-Time FIR Filter Achieving 42dB Blocker Rejection in 28nm CMOS | [10.1109/isscc49657.2024.10454550](https://doi.org/10.1109/isscc49657.2024.10454550) | 待 |
| 2024 | JSSC | Andrea Mazzanti | A 14–32 GHz SiGe-BiCMOS Gilbert-Cell Frequency Doubler With Self-Adjusted Reduced Duty-Cycle Performance Enhancement | [10.1109/jssc.2023.3313501](https://doi.org/10.1109/jssc.2023.3313501) | 待 |
| 2024 | JSSC | Samuel Palermo | A 50-Gb/s Multicarrier Transmitter Using DAC-Based Polar Drivers in 22-nm FinFET | [10.1109/jssc.2024.3376079](https://doi.org/10.1109/jssc.2024.3376079) | 待 |
| 2024 | JSSC | Shanthi Pavan | Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining | [10.1109/jssc.2023.3276633](https://doi.org/10.1109/jssc.2023.3276633) | 待 |
| 2024 | RFIC | Andrea Mazzanti | 110 - 170 GHz 25% Duty-cycle Gilbert-cell Frequency Doubler with 6.5 dBm Peak Output Power in BiCMOS 55 nm Technology | [10.1109/rfic61187.2024.10600002](https://doi.org/10.1109/rfic61187.2024.10600002) | 待 |
| 2024 | RFIC | Samuel Palermo | A Study of Total Dose Radiation Effects in Ka-Band Fractional-N PLLs in 45nm SiGe BiCMOS | [10.1109/rfic61187.2024.10600040](https://doi.org/10.1109/rfic61187.2024.10600040) | 待 |
| 2024 | SSCL | Samuel Palermo | A 1–3 GHz Fast-Locking Frequency Synthesizer Based on a Combination of PLL and MDLL With Auto-Zero Phase-Error Compensation | [10.1109/lssc.2024.3478799](https://doi.org/10.1109/lssc.2024.3478799) | 待 |
| 2024 | SSCL | Samuel Palermo | A 25-Gb/s 3-D Direct Bond Silicon Photonic Receiver in 12-nm FinFET | [10.1109/lssc.2023.3345252](https://doi.org/10.1109/lssc.2023.3345252) | 待 |
| 2024 | SSCL | Andrea Mazzanti | SiGe BiCMOS D-Band Heterodyne Power Mixer With Back-Off Efficiency Enhanced by Current Clamping | [10.1109/lssc.2023.3332766](https://doi.org/10.1109/lssc.2023.3332766) | 待 |
| 2024 | TCAS-I | Shanthi Pavan | On the Use of FIR Feedback in Bandpass Delta-Sigma Modulators | [10.1109/tcsi.2023.3336719](https://doi.org/10.1109/tcsi.2023.3336719) | 待 |
| 2024 | TCAS-II | Andrea Mazzanti | Analysis of CMRR in Doubly-Tuned Transformer Baluns | [10.1109/tcsii.2024.3433477](https://doi.org/10.1109/tcsii.2024.3433477) | 待 |
| 2024 | TCAS-II | Samuel Palermo | Optical Interconnects Using Hybrid Integration of CMOS and Silicon-Photonic ICs | [10.1109/tcsii.2023.3333864](https://doi.org/10.1109/tcsii.2023.3333864) | 待 |
| 2024 | TMTT | Samuel Palermo | An mm-Wave CMOS/Si-Photonics Reconfigurable Hybrid-Integrated Heterodyning Software-Defined Radio Receiver | [10.1109/tmtt.2024.3371914](https://doi.org/10.1109/tmtt.2024.3371914) | 待 |
| 2024 | TMTT | Andrea Mazzanti | D-Band RX Front-End With a 0°–360° Phase Shifter Based on Programmable Passive Networks in SiGe-BiCMOS | [10.1109/tmtt.2024.3395899](https://doi.org/10.1109/tmtt.2024.3395899) | 待 |
| 2024 | VLSI | Jan Craninckx | A 10GS/s Hierarchical Time-Interleaved ADC for RF-Sampling Applications | [10.1109/vlsitechnologyandcir46783.2024.10631521](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631521) | 待 |
| 2024 | VLSI | Zhiliang Hong | A 71.5-dB SNDR 475-MS/s Ringamp-Based Pipelined SAR ADC with On-Chip Bit-Weight Calibration | [10.1109/vlsitechnologyandcir46783.2024.10631448](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631448) | 待 |
| 2024 | VLSI | Zhiliang Hong | A 97.3dB SNR Bioimpedance AFE with −84dB THD Segmented-${\Delta\Sigma \mathrm{M}}$ Sinusoidal Current Generator and Passing-Through Instrumentation Amplifier | [10.1109/vlsitechnologyandcir46783.2024.10631538](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631538) | 待 |
| 2024 | VLSI | Mike Shuo-Wei Chen | A Stochastic Analog SAT Solver in 65nm CMOS Achieving $\mathbf{6.6}\mathbf{\mu}\mathbf{s}$ Average Solution Time with 100% Solvability for Hard 3-SAT Problems | [10.1109/vlsitechnologyandcir46783.2024.10631503](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631503) | 待 |
| 2024 | VLSI | Mike Shuo-Wei Chen | Synthesizable 10-bit Stochastic TDC Using Common-Mode Time Dithering and Passive Approximate Adder with 0.012mm<sup>2</sup> Active Area in 12nm FinFET | [10.1109/vlsitechnologyandcir46783.2024.10631528](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631528) | 待 |
| 2023 | CICC | Mike Shuo-Wei Chen | A 2GS/s 8.5-Bit Time-Based ADC using a Segmented Stochastic Flash TDC | [10.1109/cicc57935.2023.10121292](https://doi.org/10.1109/cicc57935.2023.10121292) | 待 |
| 2023 | CICC | Jason T. Stauth | A Fully-Integrated Direct-Conversion Resonant Switched Capacitor Converter with Modular Multi-Winding Current Ballasting | [10.1109/cicc57935.2023.10121241](https://doi.org/10.1109/cicc57935.2023.10121241) | 待 |
| 2023 | CICC | Mike Shuo-Wei Chen | A Memristor-Based Analog Accelerator for Solving Quadratic Programming Problems | [10.1109/cicc57935.2023.10121307](https://doi.org/10.1109/cicc57935.2023.10121307) | 待 |
| 2023 | CICC | Jan Craninckx | Calibration Techniques for Optimizing Performance of High-Speed ADCs | [10.1109/cicc57935.2023.10121250](https://doi.org/10.1109/cicc57935.2023.10121250) | 待 |
| 2023 | ESSCIRC | Jan Craninckx | A 13-16 GHz Low-Noise Oscillator with Enhanced Tank Energy in 22-nm FDSOI | [10.1109/esscirc59616.2023.10268728](https://doi.org/10.1109/esscirc59616.2023.10268728) | 待 |
| 2023 | ESSCIRC | Andrea Mazzanti | A 20mW 130-175GHz Phase Shifter with Meandered λ/2 TLINEs in BiCMOS 55nm | [10.1109/esscirc59616.2023.10268727](https://doi.org/10.1109/esscirc59616.2023.10268727) | 待 |
| 2023 | ESSCIRC | Jan Craninckx | A 70MHz Bandwidth Time-Interleaved Noise-Shaping SAR Assisted Delta Sigma ADC with Digital Cross-Coupling in 28nm CMOS | [10.1109/esscirc59616.2023.10268759](https://doi.org/10.1109/esscirc59616.2023.10268759) | 待 |
| 2023 | ESSCIRC | Mike Shuo-Wei Chen | Analog Kalman Filter with Integration and Digitization via a Shared Thyristor-Based VCO for Sensor Fusion in 65 nm CMOS | [10.1109/esscirc59616.2023.10268702](https://doi.org/10.1109/esscirc59616.2023.10268702) | 待 |
| 2023 | IMS | Samuel Palermo | A Comparison of 25GHz-LC-VCO Circuit Topologies for SEU Mitigation in 22nm FinFET | [10.1109/ims37964.2023.10188216](https://doi.org/10.1109/ims37964.2023.10188216) | 待 |
| 2023 | ISCAS | Shanthi Pavan | Bandpass $\Delta \Sigma$ Modulators with FIR Feedback | [10.1109/iscas46773.2023.10181916](https://doi.org/10.1109/iscas46773.2023.10181916) | 待 |
| 2023 | ISCAS | Samuel Palermo | Gaussian Process for Nonlinear Regression via Memristive Crossbars | [10.1109/iscas46773.2023.10181785](https://doi.org/10.1109/iscas46773.2023.10181785) | 待 |
| 2023 | ISCAS | Samuel Palermo | Memristor-based Offset Cancellation Technique in Analog Crossbars | [10.1109/iscas46773.2023.10182120](https://doi.org/10.1109/iscas46773.2023.10182120) | 待 |
| 2023 | ISSCC | Mike Shuo-Wei Chen | 14.1 A Fractional-N Digital MDLL with Injection-Error Scrambling and Background Third-Order DTC Delay Equalizer Achieving −67dBc Fractional Spur | [10.1109/isscc42615.2023.10067342](https://doi.org/10.1109/isscc42615.2023.10067342) | 待 |
| 2023 | ISSCC | Jason T. Stauth | A 3. 7V-to-1kV Chip-Cascaded Switched-Capacitor Converter with Auxiliary Boost Achieving > 96{\%}$ Reactive Power Efficiency for Electrostatic Drive Applications | [10.1109/isscc42615.2023.10067796](https://doi.org/10.1109/isscc42615.2023.10067796) | 待 |
| 2023 | JSSC | Samuel Palermo | A 1.41-pJ/b 224-Gb/s PAM4 6-bit ADC-Based SerDes Receiver With Hybrid AFE Capable of Supporting Long Reach Channels | [10.1109/jssc.2022.3211475](https://doi.org/10.1109/jssc.2022.3211475) | 待 |
| 2023 | JSSC | Samuel Palermo | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed- Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | [10.1109/jssc.2023.3268238](https://doi.org/10.1109/jssc.2023.3268238) | 待 |
| 2023 | JSSC | Samuel Palermo | A Jitter-Robust 40 Gb/s ADC-Based Multicarrier Receiver Front-End With 4-GS/s Baseband Pipeline-SAR ADCs in 22-nm FinFET | [10.1109/jssc.2022.3226489](https://doi.org/10.1109/jssc.2022.3226489) | 待 |
| 2023 | JSSC | Jason T. Stauth | A Modular Switched-Capacitor Chip-Stacking Drive Platform for kV-Level Electrostatic Actuators | [10.1109/jssc.2023.3304285](https://doi.org/10.1109/jssc.2023.3304285) | 待 |
| 2023 | JSSC | Jan Craninckx | Design and Analysis of a 4.2 mW 4 K 6–8 GHz CMOS LNA for Superconducting Qubit Readout | [10.1109/jssc.2022.3219060](https://doi.org/10.1109/jssc.2022.3219060) | 待 |
| 2023 | JSSC | Mike Shuo-Wei Chen | Millimeter-Wave Receiver With Non-Uniform Time-Approximation Filter | [10.1109/jssc.2023.3243044](https://doi.org/10.1109/jssc.2023.3243044) | 待 |
| 2023 | RFIC | Samuel Palermo | A 42.7Gb/s Optical Receiver with Digital CDR in 28nm CMOS | [10.1109/rfic54547.2023.10186136](https://doi.org/10.1109/rfic54547.2023.10186136) | 待 |
| 2023 | RFIC | Samuel Palermo | A mm-wave CMOS/Si-Photonics Hybrid-Integrated Software-Defined Radio Receiver Achieving> 80-dB Blocker Rejection of < −10 dBm In-Band Blockers | [10.1109/rfic54547.2023.10186186](https://doi.org/10.1109/rfic54547.2023.10186186) | 待 |
| 2023 | RFIC | Samuel Palermo | A Radiation-Hardened by Design 15-22GHz LC-VCO Charge-Pump PLL Achieving -240dB FoM in 22nm FinFET | [10.1109/rfic54547.2023.10186191](https://doi.org/10.1109/rfic54547.2023.10186191) | 待 |
| 2023 | RFIC | Andrea Mazzanti | A SiGe BiCMOS D-Band LNA with Gain Boosted by Local Feedback in Common-Emitter Transistors | [10.1109/rfic54547.2023.10186168](https://doi.org/10.1109/rfic54547.2023.10186168) | 待 |
| 2023 | SSCL | Samuel Palermo | A 17.5-to-21-GHz Current-Folding Frequency Tripler With >36-dBc Harmonic Rejection in 90-nm CMOS | [10.1109/lssc.2023.3260140](https://doi.org/10.1109/lssc.2023.3260140) | 待 |
| 2023 | TCAS-I | Jan Craninckx | A 12-bit 1GS/s ADC With Background Distortion and Split-ADC-Like Gain Calibration | [10.1109/tcsi.2023.3303217](https://doi.org/10.1109/tcsi.2023.3303217) | 待 |
| 2023 | TCAS-I | Andrea Mazzanti | A Compensation and Calibration Technique for Lumped Hybrid Couplers in Integrated Image-Reject Architectures | [10.1109/tcsi.2022.3221161](https://doi.org/10.1109/tcsi.2022.3221161) | 待 |
| 2023 | TCAS-I | Shanthi Pavan | Digital Reconstruction in Continuous-Time Pipelined Analog-to-Digital Converters | [10.1109/tcsi.2023.3318694](https://doi.org/10.1109/tcsi.2023.3318694) | 待 |
| 2023 | TCAS-I | Shanthi Pavan | Power-Noise Trade-Offs in Continuous-Time Pipelined ADCs and Active Filters | [10.1109/tcsi.2023.3302832](https://doi.org/10.1109/tcsi.2023.3302832) | 待 |
| 2023 | TCAS-I | Shanthi Pavan | Reciprocity and Inter-Reciprocity: A Tutorial— Part I: Linear Time-Invariant Networks | [10.1109/tcsi.2023.3276700](https://doi.org/10.1109/tcsi.2023.3276700) | 待 |
| 2023 | TCAS-I | Shanthi Pavan | Reciprocity and Inter-Reciprocity: A Tutorial—Part II: Linear Periodically Time-Varying Networks | [10.1109/tcsi.2023.3294298](https://doi.org/10.1109/tcsi.2023.3294298) | 待 |
| 2023 | TCAS-II | Andrea Mazzanti | A Bipolar 3-Level High-Voltage Pulser for Highly Integrated Ultrasound Imaging Systems | [10.1109/tcsii.2023.3255307](https://doi.org/10.1109/tcsii.2023.3255307) | 待 |
| 2023 | TMTT | Andrea Mazzanti | A <i>D</i> -Band 16-Element Phased-Array Transceiver in 55-nm BiCMOS | [10.1109/tmtt.2022.3203709](https://doi.org/10.1109/tmtt.2022.3203709) | 待 |
| 2023 | TMTT | Samuel Palermo | A Power-Efficient 20–35-GHz MZM Driver With Programmable Linearizer for Analog Photonic Links in 28-nm CMOS | [10.1109/tmtt.2022.3218051](https://doi.org/10.1109/tmtt.2022.3218051) | 待 |
| 2023 | TPEL | Jason T. Stauth | State-Space Modeling and Control of Flying-Capacitor Multilevel DC–DC Converters | [10.1109/tpel.2023.3294061](https://doi.org/10.1109/tpel.2023.3294061) | 待 |
| 2023 | VLSI | Samuel Palermo | A 50Gb/s DAC-Based Multicarrier Polar Transmitter in 22nm FinFET | [10.23919/vlsitechnologyandcir57934.2023.10185267](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185267) | 待 |
| 2023 | VLSI | Samuel Palermo | A Sub-500fJ/bit 3D Direct Bond Silicon Photonic Transceiver in 12nm FinFET | [10.23919/vlsitechnologyandcir57934.2023.10185246](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185246) | 待 |
| 2022 | ASP-DAC | Mike Shuo-Wei Chen | Analog/Mixed-Signal Circuit Synthesis Enabled by the Advancements of Circuit Architectures and Machine Learning Algorithms | [10.1109/asp-dac52403.2022.9712577](https://doi.org/10.1109/asp-dac52403.2022.9712577) | 待 |
| 2022 | ASP-DAC | Mike Shuo-Wei Chen | TAFA: Design Automation of Analog Mixed-Signal FIR Filters Using Time Approximation Architecture | [10.1109/asp-dac52403.2022.9712575](https://doi.org/10.1109/asp-dac52403.2022.9712575) | 待 |
| 2022 | CICC | Samuel Palermo | A 38GS/s 7b Time-Interleaved Pipelined-SAR ADC with Speed-Enhanced Bootstrapped Switch in 22nm FinFET | [10.1109/cicc53496.2022.9772785](https://doi.org/10.1109/cicc53496.2022.9772785) | 待 |
| 2022 | CICC | Samuel Palermo | A Jitter-Robust 40Gb/s ADC-Based Multicarrier Receiver Front End in 22nm FinFET | [10.1109/cicc53496.2022.9772868](https://doi.org/10.1109/cicc53496.2022.9772868) | 待 |
| 2022 | CICC | Mike Shuo-Wei Chen | High-Speed Digital-to-Analog Converter Design Towards High Dynamic Range | [10.1109/cicc53496.2022.9772809](https://doi.org/10.1109/cicc53496.2022.9772809) | 待 |
| 2022 | DAC | Mike Shuo-Wei Chen | A cost-efficient fully synthesizable stochastic time-to-digital converter design based on integral nonlinearity scrambling | [10.1145/3489517.3530502](https://doi.org/10.1145/3489517.3530502) | 待 |
| 2022 | ESSCIRC | Jan Craninckx | A 28nm 6.5-8.1GHz 1.16mW/qubit Cryo-CMOS System-an-Chip for Superconducting Qubit Readout | [10.1109/esscirc55480.2022.9911493](https://doi.org/10.1109/esscirc55480.2022.9911493) | 待 |
| 2022 | ESSCIRC | Andrea Mazzanti | A K-band Gilbert-Cell Frequency Doubler with Self-Adjusted 25% LO Duty-Cycle in SiGe BiCMOS Technology | [10.1109/esscirc55480.2022.9911526](https://doi.org/10.1109/esscirc55480.2022.9911526) | 待 |
| 2022 | ESSCIRC | Andrea Mazzanti | A PMUT Transceiver Front-End with 100-V TX Driver and Low-Noise Voltage Amplifier in BCD-SOI Technology | [10.1109/esscirc55480.2022.9911390](https://doi.org/10.1109/esscirc55480.2022.9911390) | 待 |
| 2022 | ISCAS | Samuel Palermo | Analog Acceleration of the Power Method using Memristor Crossbars | [10.1109/iscas48785.2022.9937543](https://doi.org/10.1109/iscas48785.2022.9937543) | 待 |
| 2022 | ISCAS | Shanthi Pavan | Analysis of Flash ADC Loading on the Performance of a Continuous-Time Pipelined ADC | [10.1109/iscas48785.2022.9937563](https://doi.org/10.1109/iscas48785.2022.9937563) | 待 |
| 2022 | ISCAS | Samuel Palermo | SEE Sensitivity of a 16GHz LC-Tank VCO in a 22nm FinFET Technology | [10.1109/iscas48785.2022.9937540](https://doi.org/10.1109/iscas48785.2022.9937540) | 待 |
| 2022 | ISSCC | Samuel Palermo | A 1.41pJ/b 224Gb/s PAM-4 SerDes Receiver with 31dB Loss Compensation | [10.1109/isscc42614.2022.9731794](https://doi.org/10.1109/isscc42614.2022.9731794) | 待 |
| 2022 | ISSCC | Mike Shuo-Wei Chen | A 10GS/s 8b 25fJ/c-s 2850um<sup>2</sup> Two-Step Time-Domain ADC Using Delay-Tracking Pipelined-SAR TDC with 500fs Time Step in 14nm CMOS Technology | [10.1109/isscc42614.2022.9731625](https://doi.org/10.1109/isscc42614.2022.9731625) | 待 |
| 2022 | ISSCC | Jason T. Stauth | A Monolithic 3:1 Resonant Dickson Converter with Variable Regulation and Magnetic-Based Zero-Current Detection and Autotuning | [10.1109/isscc42614.2022.9731601](https://doi.org/10.1109/isscc42614.2022.9731601) | 待 |
| 2022 | ISSCC | Andrea Mazzanti | Series-Resonance BiCMOS VCO with Phase Noise of -138dBc/Hz at 1MHz Offset from 10GHz and -190dBc/Hz FoM | [10.1109/isscc42614.2022.9731738](https://doi.org/10.1109/isscc42614.2022.9731738) | 待 |
| 2022 | JSSC | Andrea Mazzanti | <i>E</i>-Band Frequency Sextupler With >35 dB Harmonics Rejection Over 20 GHz Bandwidth in 55 nm BiCMOS | [10.1109/jssc.2022.3146730](https://doi.org/10.1109/jssc.2022.3146730) | 待 |
| 2022 | JSSC | Mike Shuo-Wei Chen | A 10-GS/s 8-bit 2850-μm <sup>2</sup> Two-Step Time-Domain ADC With Speed and Efficiency Enhanced by the Delay-Tracking Pipelined-SAR TDC | [10.1109/jssc.2022.3196924](https://doi.org/10.1109/jssc.2022.3196924) | 待 |
| 2022 | JSSC | Jan Craninckx | A 10.1-ENOB, 6.2-fJ/conv.-step, 500-MS/s, Ringamp-Based Pipelined-SAR ADC With Background Calibration and Dynamic Reference Regulation in 16-nm CMOS | [10.1109/jssc.2021.3133829](https://doi.org/10.1109/jssc.2021.3133829) | 待 |
| 2022 | JSSC | Jan Craninckx | A 3.3-GS/s 6-b Fully Dynamic Pipelined ADC With Linearized Dynamic Amplifier | [10.1109/jssc.2021.3096938](https://doi.org/10.1109/jssc.2021.3096938) | 待 |
| 2022 | JSSC | Jan Craninckx | A 67-mW <i>D</i> -Band FMCW I/Q Radar Receiver With an <i>N</i> -Path Spillover Notch Filter in 28-nm CMOS | [10.1109/jssc.2022.3165429](https://doi.org/10.1109/jssc.2022.3165429) | 待 |
| 2022 | JSSC | Jan Craninckx | A 950 MHz Clock 47.5 MHz BW 4.7 mW 67 dB SNDR Discrete Time Delta Sigma ADC Leveraging Ring Amplification and Split-Source Comparator Based Quantizer in 28 nm CMOS | [10.1109/jssc.2022.3163819](https://doi.org/10.1109/jssc.2022.3163819) | 待 |
| 2022 | JSSC | Jan Craninckx | A <i>D</i>-Band Low-Power and High-Efficiency Frequency Multiply-by-9 FMCW Radar Transmitter in 28-nm CMOS | [10.1109/jssc.2022.3157643](https://doi.org/10.1109/jssc.2022.3157643) | 待 |
| 2022 | JSSC | Andrea Mazzanti | A Broadband 22–31-GHz Bidirectional Image-Reject Up/Down Converter Module in 28-nm CMOS for 5G Communications | [10.1109/jssc.2022.3161846](https://doi.org/10.1109/jssc.2022.3161846) | 待 |
| 2022 | JSSC | Jason T. Stauth | A Cascaded Hybrid Switched-Capacitor DC–DC Converter Capable of Fast Self Startup for USB Power Delivery | [10.1109/jssc.2022.3162166](https://doi.org/10.1109/jssc.2022.3162166) | 待 |
| 2022 | JSSC | Andrea Mazzanti | Analog Front End of 50-Gb/s SiGe BiCMOS Opto-Electrical Receiver in 3-D-Integrated Silicon Photonics Technology | [10.1109/jssc.2021.3094995](https://doi.org/10.1109/jssc.2021.3094995) | 待 |
| 2022 | JSSC | Jan Craninckx | Design and Analysis of 55–63-GHz Fundamental Quad-Core VCO With NMOS-Only Stacked Oscillator in 28-nm CMOS | [10.1109/jssc.2022.3165654](https://doi.org/10.1109/jssc.2022.3165654) | 待 |
| 2022 | JSSC | Shanthi Pavan | Design of High-Resolution Continuous-Time Delta–Sigma Data Converters With Dual Return-to-Open DACs | [10.1109/jssc.2022.3176876](https://doi.org/10.1109/jssc.2022.3176876) | 待 |
| 2022 | JSSC | Mike Shuo-Wei Chen | SAW-Less Direct RF Transmitter With Multimode Noise Shaping and Tri-Level Time-Approximation Filter | [10.1109/jssc.2021.3116933](https://doi.org/10.1109/jssc.2021.3116933) | 待 |
| 2022 | JSSC | Andrea Mazzanti | Ultra-Low Phase Noise X-Band BiCMOS VCOs Leveraging the Series Resonance | [10.1109/jssc.2022.3202405](https://doi.org/10.1109/jssc.2022.3202405) | 待 |
| 2022 | RFIC | Mike Shuo-Wei Chen | A Millimeter-Wave Mixer-First Receiver with Non-Uniform Time-Approximation Filter Achieving $> 45\text{-dB}$ Blocker Rejection | [10.1109/rfic54546.2022.9863107](https://doi.org/10.1109/rfic54546.2022.9863107) | 待 |
| 2022 | SSCL | Andrea Mazzanti | 16-Core BiCMOS VCOs With Phase Noise Down to –130 dBc/Hz at 1-MHz Offset From 20 GHz | [10.1109/lssc.2022.3193236](https://doi.org/10.1109/lssc.2022.3193236) | 待 |
| 2022 | TCAS-I | Shanthi Pavan | Analysis of RC Time-Constant Variations in Continuous-Time Pipelined ADCs | [10.1109/tcsi.2021.3121418](https://doi.org/10.1109/tcsi.2021.3121418) | 待 |
| 2022 | TCAS-I | Shanthi Pavan | Improved Multistage Continuous-Time Pipelined Analog-to-Digital Converters and the Implicit Decimation Property | [10.1109/tcsi.2022.3173563](https://doi.org/10.1109/tcsi.2022.3173563) | 待 |
| 2022 | TCAS-II | Andrea Mazzanti | 1/f² Phase Noise Analysis in Active-Coupling LC-Tank Oscillators With Frequency Mismatch | [10.1109/tcsii.2021.3094937](https://doi.org/10.1109/tcsii.2021.3094937) | 待 |
| 2022 | TCAS-II | Shanthi Pavan | Alias Rejection in CT Delta-Sigma ADCs Using Virtual-Ground-Switched Resistor Feedback | [10.1109/tcsii.2021.3089914](https://doi.org/10.1109/tcsii.2021.3089914) | 待 |
| 2022 | TCAS-II | Samuel Palermo | Recurrent Neural Network Equalization for Wireline Communication Systems | [10.1109/tcsii.2022.3152051](https://doi.org/10.1109/tcsii.2022.3152051) | 待 |
| 2022 | TCAS-II | Shanthi Pavan | Simplified Simulation and Measurement of the Signal Transfer Function of a Continuous-Time Pipelined Analog-to-Digital Converter | [10.1109/tcsii.2022.3179772](https://doi.org/10.1109/tcsii.2022.3179772) | 待 |
| 2022 | TCAS-II | Shanthi Pavan | Systematic Development of CMOS Fixed-Transconductance Bias Circuits | [10.1109/tcsii.2022.3158358](https://doi.org/10.1109/tcsii.2022.3158358) | 待 |
| 2022 | VLSI | Andrea Mazzanti | A Magnetically Coupled Dual-Core 154-GHz Class-F Oscillator with -177.1 FoM and -87 dBc/Hz PN at 1-MHz Offset in a 22-nm FDSOI with Third-Harmonic Extraction | [10.1109/vlsitechnologyandcir46769.2022.9830187](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830187) | 待 |
| 2021 | A-SSCC | Jan Craninckx | A 4.2mW 4K 6-8GHz CMOS LNA for Superconducting Qubit Readout | [10.1109/a-sscc53895.2021.9634832](https://doi.org/10.1109/a-sscc53895.2021.9634832) | 待 |
| 2021 | CICC | Mike Shuo-Wei Chen | A 128x128 SRAM Macro with Embedded Matrix-Vector Multiplication Exploiting Passive Gain via MOS Capacitor for Machine Learning Application | [10.1109/cicc51472.2021.9431485](https://doi.org/10.1109/cicc51472.2021.9431485) | 待 |
| 2021 | CICC | Mike Shuo-Wei Chen | A 24-28 GHz Concurrent Harmonic and Subharmonic Tuning Class E/F<sub>2,2/3</sub> Subharmonic Switching Power Amplifier Achieving Peak/PBO Efficiency Enhancement | [10.1109/cicc51472.2021.9431547](https://doi.org/10.1109/cicc51472.2021.9431547) | 待 |
| 2021 | DAC | Mike Shuo-Wei Chen | Circuit Connectivity Inspired Neural Network for Analog Mixed-Signal Functional Modeling | [10.1109/dac18074.2021.9586236](https://doi.org/10.1109/dac18074.2021.9586236) | 待 |
| 2021 | ESSCIRC | Jan Craninckx | A 47.5MHz BW 4.7mW 67dB SNDR Ringamp Based Discrete-Time Delta Sigma ADC | [10.1109/esscirc53450.2021.9567814](https://doi.org/10.1109/esscirc53450.2021.9567814) | 待 |
| 2021 | ESSCIRC | Jan Craninckx | A 55–63 GHz fundamental Quad-Core VCO with NMOS-only stacked oscillator in 28 nm CMOS | [10.1109/esscirc53450.2021.9567803](https://doi.org/10.1109/esscirc53450.2021.9567803) | 待 |
| 2021 | ESSCIRC | Jan Craninckx | A 67mW D-band FMCW I/Q Radar Receiver with an N-path Spillover Notch Filter in 28nm CMOS | [10.1109/esscirc53450.2021.9567860](https://doi.org/10.1109/esscirc53450.2021.9567860) | 待 |
| 2021 | IEEE Sensors Journal | Jan Craninckx | A 12 Bit 4.7-MS/s 260.5- <i>μ</i> W Digital Feed-Forward Incremental-ΣΔ-SAR ADC in 0.13- <i>μ</i> m CMOS for Image Sensors | [10.1109/jsen.2021.3102082](https://doi.org/10.1109/jsen.2021.3102082) | 待 |
| 2021 | ISCAS | Shanthi Pavan | A 28.5µW All-Analog Voice-Activity Detector | [10.1109/iscas51556.2021.9401504](https://doi.org/10.1109/iscas51556.2021.9401504) | 待 |
| 2021 | ISCAS | Samuel Palermo | Design of Tunable Analog Filters Using Memristive Crossbars | [10.1109/iscas51556.2021.9401275](https://doi.org/10.1109/iscas51556.2021.9401275) | 待 |
| 2021 | ISCAS | Jan Craninckx | Fractional-N Sub-Sampling PLL Using a Calibrated Delay Line for Phase Noise Cancellation | [10.1109/iscas51556.2021.9401690](https://doi.org/10.1109/iscas51556.2021.9401690) | 待 |
| 2021 | ISSCC | Jason T. Stauth | 17.1 A Two-Stage Cascaded Hybrid Switched-Capacitor DC-DC Converter with 96.9% Peak Efficiency Tolerating 0.6V/μs Input Slew Rate During Startup | [10.1109/isscc42613.2021.9365763](https://doi.org/10.1109/isscc42613.2021.9365763) | 待 |
| 2021 | ISSCC | Mike Shuo-Wei Chen | 26.6 A 5-to-6GHz Current-Mode Subharmonic Switching Digital Power Amplifier for Enhancing Power Back-Off Efficiency | [10.1109/isscc42613.2021.9365998](https://doi.org/10.1109/isscc42613.2021.9365998) | 待 |
| 2021 | ISSCC | Mike Shuo-Wei Chen | 29.4 A Fractional-N Digital MDLL with Background Two-Point DTC Calibration Achieving -60dBc Fractional Spur | [10.1109/isscc42613.2021.9365819](https://doi.org/10.1109/isscc42613.2021.9365819) | 待 |
| 2021 | ISSCC | Jason T. Stauth | 33.8 A Decentralized Daisy-Chain-Controlled Switched-Capacitor Driver for Microrobotic Actuators with 10× Power-Reduction Factor and Over 300V Drive Voltage | [10.1109/isscc42613.2021.9365981](https://doi.org/10.1109/isscc42613.2021.9365981) | 待 |
| 2021 | JSSC | Jan Craninckx | A 1-MS/s to 1-GS/s Ringamp-Based Pipelined ADC With Fully Dynamic Reference Regulation and Stochastic Scope-on-Chip Background Monitoring in 16 nm | [10.1109/jssc.2020.3044831](https://doi.org/10.1109/jssc.2020.3044831) | 待 |
| 2021 | JSSC | Jan Craninckx | A 4-GS/s 10-ENOB 75-mW Ringamp ADC in 16-nm CMOS With Background Monitoring of Distortion | [10.1109/jssc.2021.3053893](https://doi.org/10.1109/jssc.2021.3053893) | 待 |
| 2021 | JSSC | Mike Shuo-Wei Chen | A Time-Approximation Filter for Direct RF Transmitter | [10.1109/jssc.2020.3036342](https://doi.org/10.1109/jssc.2020.3036342) | 待 |
| 2021 | JSSC | Jason T. Stauth | An Optically Powered, High-Voltage, Switched- Capacitor Drive Circuit for Microrobotics | [10.1109/jssc.2020.3032076](https://doi.org/10.1109/jssc.2020.3032076) | 待 |
| 2021 | JSSC | Shanthi Pavan | Analysis and Design of a 20-MHz Bandwidth Continuous-Time Delta-Sigma Modulator With Time-Interleaved Virtual-Ground-Switched FIR Feedback | [10.1109/jssc.2020.3025573](https://doi.org/10.1109/jssc.2020.3025573) | 待 |
| 2021 | MWTL | Andrea Mazzanti | A 20-GHz Class-C VCO With 80-GHz Fourth-Harmonic Output in 28-nm CMOS | [10.1109/lmwc.2021.3104143](https://doi.org/10.1109/lmwc.2021.3104143) | 待 |
| 2021 | MWTL | Andrea Mazzanti | D-Band SiGe BiCMOS Power Amplifier With 16.8dBm P₁dB and 17.1% PAE Enhanced by Current-Clamping in Multiple Common-Base Stages | [10.1109/lmwc.2021.3049458](https://doi.org/10.1109/lmwc.2021.3049458) | 待 |
| 2021 | RFIC | Jan Craninckx | A 135-155 GHz 9.7%/16.6% DC-RF/DC-EIRP Efficiency Frequency Multiply-by-9 FMCW Transmitter in 28 nm CMOS | [10.1109/rfic51843.2021.9490510](https://doi.org/10.1109/rfic51843.2021.9490510) | 待 |
| 2021 | RFIC | Samuel Palermo | A 22.2-43 GHz Gate-Drain Mutually Induced Feedback Low Noise Amplifier in 28-nm CMOS | [10.1109/rfic51843.2021.9490469](https://doi.org/10.1109/rfic51843.2021.9490469) | 待 |
| 2021 | SSCL | Shanthi Pavan | A 65-nm CMOS Continuous-Time Pipeline ADC Achieving 70-dB SNDR in 100-MHz Bandwidth | [10.1109/lssc.2021.3071965](https://doi.org/10.1109/lssc.2021.3071965) | 待 |
| 2021 | SSCL | Andrea Mazzanti | A Multichannel D-Band Radar Receiver With Optimized LO Distribution | [10.1109/lssc.2021.3099069](https://doi.org/10.1109/lssc.2021.3099069) | 待 |
| 2021 | SSCL | Andrea Mazzanti | High Gain 130-GHz Frequency Doubler With Colpitts Output Buffer Delivering<i>P</i><sub>out</sub>up to 8 dBm with 6% PAE in 55-nm SiGe BiCMOS | [10.1109/lssc.2021.3053314](https://doi.org/10.1109/lssc.2021.3053314) | 待 |
| 2021 | TCAS-I | Samuel Palermo | Analog Solutions of Discrete Markov Chains via Memristor Crossbars | [10.1109/tcsi.2021.3126477](https://doi.org/10.1109/tcsi.2021.3126477) | 待 |
| 2021 | TCAS-I | Jan Craninckx | Asynchronous Event-Driven Clocking and Control in Pipelined ADCs | [10.1109/tcsi.2021.3077881](https://doi.org/10.1109/tcsi.2021.3077881) | 待 |
| 2021 | TCAS-I | Shanthi Pavan | Continuous-Time Incremental Delta-Sigma Modulators With FIR Feedback | [10.1109/tcsi.2021.3080379](https://doi.org/10.1109/tcsi.2021.3080379) | 待 |
| 2021 | TCAS-II | Andrea Mazzanti | A 112 Gb/s PAM-4 RX Front-End With Unclocked Decision Feedback Equalizer | [10.1109/tcsii.2020.3011972](https://doi.org/10.1109/tcsii.2020.3011972) | 待 |
| 2021 | TCAS-II | Jan Craninckx | A Redundancy-Based Background Calibration for Comparator Offset/Threshold and DAC Gain in a Ping-Pong SAR ADC | [10.1109/tcsii.2020.3046091](https://doi.org/10.1109/tcsii.2020.3046091) | 待 |
| 2021 | TCAS-II | Shanthi Pavan | Continuous-Time Pipelined Analog-to-Digital Converters: A Mini-Tutorial | [10.1109/tcsii.2020.3048850](https://doi.org/10.1109/tcsii.2020.3048850) | 待 |
| 2021 | TMTT | Jan Craninckx | A Wideband 62-mW 60-GHz FMCW Radar in 28-nm CMOS | [10.1109/tmtt.2021.3075437](https://doi.org/10.1109/tmtt.2021.3075437) | 待 |
| 2021 | TMTT | Andrea Mazzanti | Analysis and Design of D-Band Cascode SiGe BiCMOS Amplifiers With Gain-Bandwidth Product Enhanced by Load Reflection | [10.1109/tmtt.2021.3094468](https://doi.org/10.1109/tmtt.2021.3094468) | 待 |
| 2021 | TPEL | Jason T. Stauth | Analysis and Comparison of Hybrid-Resonant Switched-Capacitor DC–DC Converters With Passive Component Size Constraints | [10.1109/tpel.2020.3017123](https://doi.org/10.1109/tpel.2020.3017123) | 待 |
| 2021 | VLSI | Jan Craninckx | A 10.0 ENOB, 6.2 fJ/conv.-step, 500 MS/s Ringamp-Based Pipelined-SAR ADC with Background Calibration and Dynamic Reference Regulation in 16nm CMOS | [10.23919/vlsicircuits52068.2021.9492354](https://doi.org/10.23919/vlsicircuits52068.2021.9492354) | 待 |
| 2021 | VLSI | Jan Craninckx | A Compact 8-bit, 8 GS/s 8×TI SAR ADC in 16nm with 45dB SNDR and 5 GHz ERBW | [10.23919/vlsicircuits52068.2021.9492512](https://doi.org/10.23919/vlsicircuits52068.2021.9492512) | 待 |
| 2021 | VLSI | Jan Craninckx | An Auxiliary-Channel-Sharing Background Distortion and Gain Calibration Achieving >8dB SFDR Improvement over 4 <sup>th</sup> Nyquist Zone in 1GS/s ADC | [10.23919/vlsicircuits52068.2021.9492336](https://doi.org/10.23919/vlsicircuits52068.2021.9492336) | 待 |
