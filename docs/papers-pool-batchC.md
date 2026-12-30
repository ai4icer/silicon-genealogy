# 芯谱补论文缺失池批次 C（Staszewski / Hanumolu / Choi / Levantino / Okada / Rhee）

日期：2026-12-30。口径：`docs/scholar-batchB.md` 缺失池（12 学者 Crossref 候选 540 篇、批次 B 已入 63、余 477）；本批负责其中 6 位学者。本批只写 `data/papers_extra_poolC.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **复核状态警告（合并前必读）**：逐 DOI 复核被 Crossref 429 限流阻断（见下「限流与复核」）。CSV 共 196 篇，其中 54 篇有本轮逐 DOI 复核记录且与候选一致；其余 142 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，清单见文末「暂缓：待逐 DOI 复核」。合并入主表前应先补完这 142 篇的逐 DOI 复核，不一致者剔除。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔约 2 秒，未批量抓 Google Scholar。每位学者 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，`rows=1000`，`select=DOI,title,container-title,author,published,issued,type,URL`。
- 召回补充：Hanumolu、Okada 两位在主查询前 1000 条内精确匹配仍散布至第 707/658 位（相关性排序被同名稀释，Okada 主查询仅得顶会顶刊 27 篇、ISSCC 仅 1 篇，明显漏召），故对这两位另加 `query.author` + `query.container-title` 定向查询 9 组（ISSCC/JSSC/VLSI/CICC/TCAS/RFIC/ISCAS/DAC/TMTT-TED 容器词，rows=300）。补充召回新增顶会顶刊候选 73 篇（Okada 65、Hanumolu 8）。其余 4 位精确匹配最晚出现在第 46–296 位、其后为零，未做补充。
- 过滤：container-title 归一为顶会顶刊规范名（ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI）；目标作者须 given 首词 + family 精确匹配（允许中间名缩写/省略变体，如 Robert B. Staszewski、Pavan K. Hanumolu，均有同组合著证据）；排除 editorial/tutorial/short-course/session overview/correction 等非研究论文；同名存疑不收（本批 6 位姓名区分度高、合著者均为已知组内成员，未发现同名存疑篇）。
- venue 归一与 `scripts/build_graph.py:norm_venue` 的两处差异（按其别名表意图修正）：A-SSCC 优先于 ISSCC 通用模式（否则 "Asian Solid-State Circuits Conference" 会被 ISSCC 模式先命中）；VLSI 认 "Symposium on VLSI Technology and Circuits / VLSI Circuits"（原模式 `vlsi circuits` 匹配不到 "VLSI Technology and Circuits"）。VLSI-DAT、VLSI-SoC 不计 VLSI。
- 查重对照集：`data/graph.json` papers 1,338 篇 + `data/papers_extra.csv` 63 篇 + `data/cache/metadata.jsonl` seed_title/work.title/work.doi，归一化后既有 DOI 1,224 个、标题 1,609 条（标题归一含去 ISSCC session 编号前缀，如 `19.4 `、`22.2: `）。模糊查重：token 预筛 + difflib，阈值 0.90。
- topic 按标题关键词规则分类，优先级：frequency-reference 例外 → LO-generator/三倍频例外 → PLL → ADC/DAC → sensor/reference → VCO/oscillator → wireline/optical → transceiver/RF → power → digital/EDA → device → analog/mixed-signal（兜底）。

## 限流与复核

- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核对标题/container/年份/作者顺序。第一轮（VM 重启前）复核 121/196 全部 200 且与候选一致，随后遇 429 硬停；该轮 checkpoint 随 VM 重启丢失。重启后重跑抓取与查重（候选集一致），逐 DOI 复核在 43 篇后遇 429，冷却 10 分钟降速续跑再得 11 篇（累计 54），再冷却 30 分钟后首请求仍 429，判定为持续限流，未再重试轰炸。
- 因此 CSV 中 54 篇为本轮有逐 DOI 复核记录者（与候选标题/container/年份/作者顺序全部一致，0 不一致）；另有约 67 篇在第一轮曾复核通过但记录已丢失；142 篇无现存复核记录，列入文末暂缓清单待补复核。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**336 篇**（主查询 263 + 补充召回新增 73）。按学者（合著重复计）：Staszewski 81、Hanumolu 35、Choi 40、Levantino 50、Okada 92、Rhee 38。
- 图内已有剔除：DOI 命中 119 篇 + 标题命中（DOI 不同、疑会议版）1 篇 = 120 篇。
- 非研究论文剔除：16 篇（editorial/tutorial/short-course/special-section 等 11 + Session Overview 2 + ISSCC SE 特别场次 1 + 综述/邀请报告 2，明细见暂缓记录）。
- 模糊查重剔除（≥0.90 疑同题异版）：4 篇，明细见暂缓记录。
- **入选 CSV：196 篇**（其中逐 DOI 复核现存记录 54 篇、待补复核 142 篇）。批次内 DOI 无重复，与对照集 DOI/归一标题均无重叠。

## 分布

- venue：JSSC 51、VLSI 26、TCAS-I 21、ISSCC 20、TCAS-II 14、CICC 12、ISCAS 12、RFIC 12、ESSCIRC 11、ASP-DAC 7、A-SSCC 5、TMTT 4、TED 1。
- 年份：2021 年 28、2022 年 35、2023 年 30、2024 年 23、2025 年 33、2026 年 47。
- topic：transceiver/RF 88、PLL 35、VCO/oscillator 24、ADC/DAC 15、wireline/optical 10、analog/mixed-signal 7、sensor/reference 6、power 5、digital/EDA 5、device 1。
- Robert Bogdan Staszewski：51 篇（venue JSSC 14、TCAS-I 9、TCAS-II 8、ISCAS 5、RFIC 5、VLSI 5、ESSCIRC 2、CICC 1、ISSCC 1、A-SSCC 1）。
- Pavan Kumar Hanumolu：19 篇（venue JSSC 9、CICC 6、TCAS-I 1、VLSI 1、ESSCIRC 1、ISSCC 1）。
- Jaehyouk Choi：14 篇（venue ISSCC 5、JSSC 3、VLSI 3、RFIC 2、CICC 1）。
- Salvatore Levantino：18 篇（venue TCAS-I 5、ISSCC 4、JSSC 2、TCAS-II 2、RFIC 1、VLSI 1、ISCAS 1、CICC 1、ESSCIRC 1）。
- Kenichi Okada：71 篇（venue JSSC 20、VLSI 16、ISSCC 8、ASP-DAC 7、ESSCIRC 6、TMTT 4、RFIC 3、A-SSCC 3、ISCAS 2、TED 1、TCAS-I 1）。
- Woogeun Rhee：23 篇（venue TCAS-I 5、ISCAS 4、TCAS-II 4、JSSC 3、CICC 3、A-SSCC 1、RFIC 1、ESSCIRC 1、ISSCC 1）。

## 作者名归一

共 66 处作者名与图内节点写法对齐（均有同组合著证据，未猜测展开无证据缩写）：
- Andrea L. Lacaita → Andrea Leonardo Lacaita（9 处）
- Mostafa G. Ahmed → Mostafa Gamal Ahmed（8 处）
- Ahmed E. Abdelrahman → Ahmed E. AbdelRahman（7 处）
- Simone M. Dartizio → Simone Mattia Dartizio（5 处）
- Ahmed Abdelrahman → Ahmed E. AbdelRahman（4 处）
- Andrea Bonfanti → Andrea Giovanni Bonfanti（4 处）
- Ashibir Aviat Fadila → Ashbir Aviat Fadila（3 处）
- Pavan K. Hanumolu → Pavan Kumar Hanumolu（3 处）
- Gabriele Be → Gabriele Bè（2 处）
- Carrel Da Gomez → Carrel da Gomez（2 处）
- Filipe D. Baumgratz → Filipe Baumgratz（1 处）
- Robert B. Staszewski → Robert Bogdan Staszewski（1 处）
- Kadaba R. Lakshmikumar → Kadaba Lakshmikumar（1 处）
- Anup P. Jose → Anup Jose（1 处）
- Mahmoud Khalil → Mahmoud A. Khalil（1 处）
- Andrea Lacaita → Andrea Leonardo Lacaita（1 处）
- Giovanni R. Trotta → Giovanni Rocco Trotta（1 处）
- Korkut K. Tokgoz → Korkut Kaan Tokgoz（1 处）
- Kang Yoon Lee → Kang-Yoon Lee（1 处）
- Carrel de Gomez → Carrel da Gomez（1 处）
- Hóngyè Huáng → Hongye Huang（1 处）
- Dongfan XU → Dongfan Xu（1 处）
- Ashbir Fadila → Ashbir Aviat Fadila（1 处）
- Mohamed Younis → Mohamed Badr Younis（1 处）
- Mohamed Selim → Mohamed Osama Selim（1 处）
- Mohamed Aly → Mohamed Saad Aly（1 处）
- Mohamed O. Selim → Mohamed Osama Selim（1 处）
- Mohamed B. Younis → Mohamed Badr Younis（1 处）
- Mohamed S. Aly → Mohamed Saad Aly（1 处）
- 未归一示例：Xi Fu（Okada 组，20 处）与图内 Ximing Fu 为不同人（合著圈不同），保持原样；Dirk Leipold 保持全名（图内仅 D. Leipold）。

## 入选清单（evidence_url = DOI 公开页；✓ = 本轮逐 DOI 复核通过）

| 年 | venue | 标题 | DOI | 复核 |
|---|---|---|---|---|
| 2026 | CICC | A 14GHz 16-Phase Calibration-Free Fractional-N Ring-PLL with 118fs Jitter Using Phase- and Voltage-domain Quantization Error Cancellation | [10.1109/cicc65509.2026.11509515](https://doi.org/10.1109/cicc65509.2026.11509515) | 待补 |
| 2026 | CICC | A 4x4 MIMO Equalizer for Polarization Crosstalk Cancellation in 160 Gb/s DP-QPSK/16QAM Coherent Optical Receivers | [10.1109/cicc65509.2026.11509620](https://doi.org/10.1109/cicc65509.2026.11509620) | 待补 |
| 2026 | CICC | A 56 Gb/s/wire, 0.75 pJ/b Transceiver for Die-to-Die Interface Using Simultaneous Bi-Directional Signaling | [10.1109/cicc65509.2026.11509475](https://doi.org/10.1109/cicc65509.2026.11509475) | 待补 |
| 2026 | CICC | A 64-Gb/s QPSK Carrier-Phase-Recovery Loop with Wide IF Range Using Dual-Oscillator Frequency Translation | [10.1109/cicc65509.2026.11509599](https://doi.org/10.1109/cicc65509.2026.11509599) | 待补 |
| 2026 | CICC | A Class-F 23 Magnetic-Coupled 8-Phase Oscillator Employing Rotational Quadrifilar Winding | [10.1109/cicc65509.2026.11509558](https://doi.org/10.1109/cicc65509.2026.11509558) | ✓ |
| 2026 | CICC | A Comprehensive Power-Supply-Induced Jitter Mitigation Scheme for HBM Interfaces Using a Strobe-Triggered Digital LDO and Local Replica Regulators Achieving 10.7mV Voltage Droop and 1.4ns Settling Time | [10.1109/cicc65509.2026.11509607](https://doi.org/10.1109/cicc65509.2026.11509607) | 待补 |
| 2026 | CICC | Fractional-N PLL–Based Micro-Oven Control for Ultra-Stable MEMS Frequency References | [10.1109/cicc65509.2026.11509576](https://doi.org/10.1109/cicc65509.2026.11509576) | 待补 |
| 2026 | ISCAS | Design of Switch-Free Bias-Current-Free ∆Σ Fractional-N PLLs with Calibration-Free Quantization Noise Reduction | [10.1109/iscas66217.2026.11562289](https://doi.org/10.1109/iscas66217.2026.11562289) | 待补 |
| 2026 | ISCAS | Toward Backpropagation-Free On-Chip Training: Circuit-Algorithm Co-Design of a Goodness-Based Learning Tile | [10.1109/iscas66217.2026.11562773](https://doi.org/10.1109/iscas66217.2026.11562773) | ✓ |
| 2026 | ISSCC | 27.6 A 9.7GHz Self-Linearized-VCO-Based FMCW Chirp Generator Achieving 1.56GHz/μs Slope and 0.57μS Duration with 0.094% RMS Frequency Error | [10.1109/isscc49663.2026.11409004](https://doi.org/10.1109/isscc49663.2026.11409004) | 待补 |
| 2026 | ISSCC | 27.9 A Dual-Mode DCO-PA with a Twisted 8-Shape Inductor for BLE Achieving 42% TX Efficiency at 1.6dBm and 0.29mW RX Clock | [10.1109/isscc49663.2026.11409064](https://doi.org/10.1109/isscc49663.2026.11409064) | ✓ |
| 2026 | JSSC | A 0.5--2.5-GS/s Resettable Ring-VCO-Based ADC Eliminating Quantization-Noise Shaping | [10.1109/jssc.2026.3668599](https://doi.org/10.1109/jssc.2026.3668599) | ✓ |
| 2026 | JSSC | A 142–164-GHz Phased-Array AiP Module With High-Power-Density and High-Efficiency Transceiver in 65-nm CMOS for 6G UE | [10.1109/jssc.2026.3665184](https://doi.org/10.1109/jssc.2026.3665184) | 待补 |
| 2026 | JSSC | A 16-Phase DTC-Free Fractional-N Ring-PLL Achieving 118-fs Jitter at 14 GHz Using Phase- and Voltage-Domain Quantization Error Cancellation | [10.1109/jssc.2026.3765868](https://doi.org/10.1109/jssc.2026.3765868) | 待补 |
| 2026 | JSSC | A 300-GHz-Band 16.2-dBm EIRP Four-Element Amplifier-Last Phased-Array Transmitter With On-Chip Vivaldi Antenna in 65-nm CMOS | [10.1109/jssc.2026.3653449](https://doi.org/10.1109/jssc.2026.3653449) | 待补 |
| 2026 | JSSC | A 52 Gb/s 8.9-dBm EIRP 300-GHz-Band Amplifier-Last Outphasing Transmitter With Path Mismatch Calibration in 65-nm CMOS | [10.1109/jssc.2026.3657367](https://doi.org/10.1109/jssc.2026.3657367) | 待补 |
| 2026 | JSSC | A Carrier Phase Recovery Loop for a 3.2-pJ/b, 24-Gb/s QPSK Coherent Optical Receiver | [10.1109/jssc.2025.3607917](https://doi.org/10.1109/jssc.2025.3607917) | 待补 |
| 2026 | JSSC | A Ka-Band Eight-Stream Phased-Array MIMO Receiver With Time-Hopping Blocker Rejection for 6G | [10.1109/jssc.2026.3695546](https://doi.org/10.1109/jssc.2026.3695546) | 待补 |
| 2026 | JSSC | A Ka-Band Time-Modulated Phase-Invariant Variable-Gain Amplifier With 30-dB Gain Tuning Based on Duty-Cycle Control | [10.1109/jssc.2026.3695362](https://doi.org/10.1109/jssc.2026.3695362) | 待补 |
| 2026 | JSSC | A Low Jitter Fractional- N Digital PLL Using a Supply-Insensitive Variable-Slope DTC | [10.1109/jssc.2026.3721929](https://doi.org/10.1109/jssc.2026.3721929) | 待补 |
| 2026 | JSSC | A Low-Jitter Fractional- N Sampling PLL With Voltage-Domain Quantization-Error Cancellation Using a Nonlinearity-Replication Technique | [10.1109/jssc.2026.3681940](https://doi.org/10.1109/jssc.2026.3681940) | 待补 |
| 2026 | JSSC | A Power-Efficient K-Band Circular Polarized 256-Element CMOS Phased-Array Transmitter With Coupler-End Structure for LEO Satellite Terminal | [10.1109/jssc.2026.3677432](https://doi.org/10.1109/jssc.2026.3677432) | 待补 |
| 2026 | JSSC | A Reconfigurable 24–28-GHz Time-Division Full-Duplex Transceiver With 42–59-dB Self-Interference Rejection Over 400 MHz | [10.1109/jssc.2026.3763543](https://doi.org/10.1109/jssc.2026.3763543) | 待补 |
| 2026 | JSSC | A Time-Division MIMO Phased-Array Receiver Utilizing Nyquist-Rate Fast Beam Switching With Minimized Hardware for 5G and Beyond | [10.1109/jssc.2025.3641547](https://doi.org/10.1109/jssc.2025.3641547) | 待补 |
| 2026 | JSSC | An 80-Gb/s Wide-IF-Range QPSK Carrier Phase Recovery Loop Using Dual-VCO Frequency Translation | [10.1109/jssc.2026.3759135](https://doi.org/10.1109/jssc.2026.3759135) | 待补 |
| 2026 | RFIC | A 25.4 fs Jitter Fractional-N Digital PLL with an LC-Based Power-Gated Oscillator and Series-Resonance DCO | [10.1109/rfic70222.2026.11602305](https://doi.org/10.1109/rfic70222.2026.11602305) | 待补 |
| 2026 | RFIC | A 28-GHz Bi-Directional Reflection-Amplifier-Based Phase Shifter for Active Reconfigurable Intelligent Surface (RIS) | [10.1109/rfic70222.2026.11602268](https://doi.org/10.1109/rfic70222.2026.11602268) | ✓ |
| 2026 | RFIC | A 5.56-9.09 GHz Octa-Core Dual-Mode DCO Based on Multi-Tap Three-Turn Inductor Achieving 195.7 dBc/Hz FoM and Wideband Flicker PN Suppression | [10.1109/rfic70222.2026.11602364](https://doi.org/10.1109/rfic70222.2026.11602364) | ✓ |
| 2026 | RFIC | A 77.3-GHz 3.36-dB Nf Lna with Cross-Coupled Noise Cancellation and Low-Loss Input Matching Transformer in 22-nm Cmos | [10.1109/rfic70222.2026.11602368](https://doi.org/10.1109/rfic70222.2026.11602368) | ✓ |
| 2026 | RFIC | A D-Band Bidirectional Amplifier Utilizing Lossy U-Boosting Network | [10.1109/rfic70222.2026.11602204](https://doi.org/10.1109/rfic70222.2026.11602204) | 待补 |
| 2026 | RFIC | A W-Band RTWO-Based Digital Transmitter for PMCW Radar Achieving 14.9% Efficiency | [10.1109/rfic70222.2026.11602242](https://doi.org/10.1109/rfic70222.2026.11602242) | ✓ |
| 2026 | RFIC | An 85.5-to-94.5-GHz W-Band Fully-Symmetric Quadrature Lo Generator with a Fast Quadrature Calibration Technique, Achieving Closely Matched 61-Fs RMS Jitter and 41-dB IRR | [10.1109/rfic70222.2026.11602346](https://doi.org/10.1109/rfic70222.2026.11602346) | 待补 |
| 2026 | TCAS-I | A 1.8-Gb/s PSK-UWB CMOS Transceiver With Extended PPM/PWM Modulation and Costas-Loop Carrier Synchronization | [10.1109/tcsi.2026.3704009](https://doi.org/10.1109/tcsi.2026.3704009) | 待补 |
| 2026 | TCAS-I | A 20-MHz BW 12.3-ENOB Third-Order Noise-Shaping SAR ADC With Multi-Input Architecture and PVT-Robust Ratio-Based FIA | [10.1109/tcsi.2026.3657294](https://doi.org/10.1109/tcsi.2026.3657294) | 待补 |
| 2026 | TCAS-I | A Passive Switched-Capacitor IIR Filter With an Embedded Nyquist Zero | [10.1109/tcsi.2026.3745714](https://doi.org/10.1109/tcsi.2026.3745714) | ✓ |
| 2026 | TCAS-I | An 8-ppm/°C 100-MHz RC Oscillator With Implicit Temperature Compensation and Resistor Aging Characterization | [10.1109/tcsi.2026.3652827](https://doi.org/10.1109/tcsi.2026.3652827) | 待补 |
| 2026 | TCAS-II | Frequency Synchronization Techniques for DC–DC Converters With Time-Based Control | [10.1109/tcsii.2025.3632634](https://doi.org/10.1109/tcsii.2025.3632634) | 待补 |
| 2026 | TMTT | Co-Design of Thermal and RF Performance in a Stacked Sub-THz Antenna-in-Package With Embedded Endfire Arrays | [10.1109/tmtt.2025.3619939](https://doi.org/10.1109/tmtt.2025.3619939) | 待补 |
| 2026 | TMTT | Heterogenous TRXs Exploiting Simultaneous Transmit and Receive in SATCOM Phased Arrays | [10.1109/tmtt.2025.3625564](https://doi.org/10.1109/tmtt.2025.3625564) | 待补 |
| 2026 | TMTT | Low-Earth-Orbit Demonstration of a Ka-Band Active Phased-Array Transmitter on a Deployable Membrane | [10.1109/tmtt.2026.3748505](https://doi.org/10.1109/tmtt.2026.3748505) | 待补 |
| 2026 | VLSI | A 144Gbps D-Band Dual-Polarized MIMO High-Density Phased-Array Transceiver in 65nm CMOS for 6G UE | [10.1109/vlsitechnologyandcir65830.2026.11577332](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577332) | 待补 |
| 2026 | VLSI | A 16.8-33.6 Gb/s, 0.93pJ/b Direct-Frequency-Tracking Digital CDR with an SSC Profile Replicator for Per-Lane Data-Rate Variation and High Jitter Tolerance Under Deep SSC | [10.1109/vlsitechnologyandcir65830.2026.11577364](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577364) | 待补 |
| 2026 | VLSI | A 240–270 GHz $4 \times 4$ Bi-Directional Phased-Array Transceiver with On-Chip Half-Wavelength-Spaced Array and Ultra-Low Power Consumption in 65-nm CMOS | [10.1109/vlsitechnologyandcir65830.2026.11577644](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577644) | 待补 |
| 2026 | VLSI | A 57-71-GHz CMOS Phased-Array Transceiver with Aperture-Tuning Antenna Achieving 47.9-62.2% EIRP Efficiency Improvement | [10.1109/vlsitechnologyandcir65830.2026.11577481](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577481) | 待补 |
| 2026 | VLSI | A Ka-Band Time-Division Multi-Stream Phased-Array Transmitter with Built-in Spatial Notch Generation for 6G MIMO | [10.1109/vlsitechnologyandcir65830.2026.11577235](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577235) | 待补 |
| 2026 | VLSI | A Reconfigurable 24−28GHz Time-Division Full-Duplex Transceiver with 59dB Self-Interference Rejection Over 400MHz | [10.1109/vlsitechnologyandcir65830.2026.11577400](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577400) | 待补 |
| 2026 | VLSI | A Versatile On-Chip Jitter Measurement Circuit with Dynamic Quantizer-Resolution Adaptation for Arbitrary Clocks Across 1–8GHz and 20–130ps pp Jitter | [10.1109/vlsitechnologyandcir65830.2026.11577405](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577405) | 待补 |
| 2025 | A-SSCC | A Ka-Band Time-Modulated Variable Gain Amplifier with 30-dB Gain Tuning and <0.1-Degree Phase Variation via Duty Cycle Control | [10.1109/a-sscc67472.2025.11349426](https://doi.org/10.1109/a-sscc67472.2025.11349426) | 待补 |
| 2025 | ASP-DAC | A 4-Stream 8-Element Time-Division MIMO Phased-Array Receiver for 5G NR and Beyond Achieving 9.6Gbps Data Rate | [10.1145/3658617.3698483](https://doi.org/10.1145/3658617.3698483) | 待补 |
| 2025 | ASP-DAC | A D-Band CMOS Transceiver Chipset Supporting 640Gb/s Date Rate with 4?4 Line-of-Sight MIMO | [10.1145/3658617.3698488](https://doi.org/10.1145/3658617.3698488) | 待补 |
| 2025 | ASP-DAC | A Tri-Mode Harmonic-Selection Mixer with Multiphase LO Supporting 24.25-71GHz for Multi-Band 5G NR | [10.1145/3658617.3698487](https://doi.org/10.1145/3658617.3698487) | 待补 |
| 2025 | ISCAS | A 0.012mm2 Inverter-Based Ring-Oscillator with Power-Supply Voltage Noise Isolator for Quantum Applications in 22-nm FD-SOI CMOS | [10.1109/iscas56072.2025.11043412](https://doi.org/10.1109/iscas56072.2025.11043412) | ✓ |
| 2025 | ISCAS | An Asynchronous RISC-V Processor Utilizing a Chisel-Based Desynchronization Flow | [10.1109/iscas56072.2025.11043907](https://doi.org/10.1109/iscas56072.2025.11043907) | 待补 |
| 2025 | ISCAS | Analysis and Design of Bias-Current-Free Hybrid Phase-Locked Loops with Multi-Phase Time-Interleaved Phase Detector | [10.1109/iscas56072.2025.11043220](https://doi.org/10.1109/iscas56072.2025.11043220) | 待补 |
| 2025 | ISCAS | Function-Reused Oscillator-PA for IoT Applications | [10.1109/iscas56072.2025.11044139](https://doi.org/10.1109/iscas56072.2025.11044139) | ✓ |
| 2025 | ISCAS | Performance of Ring Oscillators for Cryogenic Electronics Integration from 4 to 200 K | [10.1109/iscas56072.2025.11044310](https://doi.org/10.1109/iscas56072.2025.11044310) | ✓ |
| 2025 | ISSCC | 11.1 A 256-Element Ka-Band CMOS Phased-Array Receiver Using Switch-Type Quadrature-Hybrid-First Architecture for Small Satellite Constellations | [10.1109/isscc49661.2025.10904607](https://doi.org/10.1109/isscc49661.2025.10904607) | 待补 |
| 2025 | ISSCC | 34.1 A 65fsrms-Jitter and -272dB-FoMjitter,N 10.1GHz Fractional-N Digital PLL with a Quantization-Error-Compensating BBPD and an Orthogonal-Polynomial LMS Calibration | [10.1109/isscc49661.2025.10904741](https://doi.org/10.1109/isscc49661.2025.10904741) | 待补 |
| 2025 | ISSCC | 34.3 A 4.75GHz Digital PLL with 45.8fs Integrated-Jitter and 257dB FoM Based on a Voltage-Biased Harmonic-Shaping DCO with Adaptive Common-Mode Resonance Tuning | [10.1109/isscc49661.2025.10904710](https://doi.org/10.1109/isscc49661.2025.10904710) | 待补 |
| 2025 | ISSCC | 5.6 A Power-Efficient CORDIC-Less Digital Polar Transmitter Using 1b DSM-Based PA Supporting 256-QAM | [10.1109/isscc49661.2025.10904639](https://doi.org/10.1109/isscc49661.2025.10904639) | 待补 |
| 2025 | JSSC | A 0.6-V High-Efficiency BLE Transmitter Using a Hybrid PLL With RDAC-Based Common-Mode Ripple Cancellation in 65-nm CMOS | [10.1109/jssc.2025.3569172](https://doi.org/10.1109/jssc.2025.3569172) | 待补 |
| 2025 | JSSC | A 640-Gb/s 4 × 4-MIMO D-Band CMOS Transceiver Chipset | [10.1109/jssc.2024.3515640](https://doi.org/10.1109/jssc.2024.3515640) | 待补 |
| 2025 | JSSC | A Compact D-Band Phase Shifter With 0.1-Degree Phase Resolution and Ultra-Low Phase Error in 65-nm CMOS | [10.1109/jssc.2025.3577051](https://doi.org/10.1109/jssc.2025.3577051) | 待补 |
| 2025 | JSSC | A Digital-PLL-Based Quadrature Clock Generator for a Low-Power and Jitter-Filtering-Capable Clock Distribution Scheme in High-Speed DRAM Interfaces | [10.1109/jssc.2024.3433026](https://doi.org/10.1109/jssc.2024.3433026) | 待补 |
| 2025 | JSSC | A Low-Jitter and Wide-Frequency-Range D-Band Frequency Synthesizer With a Subsampling PLL and a Harmonic-Boosting Frequency Multiplier | [10.1109/jssc.2024.3523474](https://doi.org/10.1109/jssc.2024.3523474) | 待补 |
| 2025 | JSSC | A Low-Noise Digital-to-Time Converter Exploiting Waveform of Integrated Crystal Oscillator | [10.1109/jssc.2024.3499855](https://doi.org/10.1109/jssc.2024.3499855) | ✓ |
| 2025 | JSSC | Compute SNDR-Boosted 22-nm MRAM-Based In-Memory Computing Macro Using Statistical Error Compensation | [10.1109/jssc.2024.3442013](https://doi.org/10.1109/jssc.2024.3442013) | 待补 |
| 2025 | JSSC | CORDIC-Less Digital Polar Transmitter Architecture Based on Delta-Sigma Modulator | [10.1109/jssc.2025.3611233](https://doi.org/10.1109/jssc.2025.3611233) | 待补 |
| 2025 | RFIC | A 19GHz Circular Polarized 256-element CMOS Phased-Array Transmitter with 11W Average Power Consumption for LEO Satellite Terminal | [10.1109/rfic61188.2025.11082890](https://doi.org/10.1109/rfic61188.2025.11082890) | 待补 |
| 2025 | RFIC | A 580-μW 13.8–16.2-GHz Series-Tank-Assisted Transformer-Based Oscillator Achieving -188 dBc/Hz FoM and 50 MHz/V Supply Pushing | [10.1109/rfic61188.2025.11082839](https://doi.org/10.1109/rfic61188.2025.11082839) | ✓ |
| 2025 | TCAS-II | A 7-Bit 1.41-GS/s 2-Bit/Cycle Precharge-Advancing SAR ADC With Fast Discharge Comparator | [10.1109/tcsii.2025.3582752](https://doi.org/10.1109/tcsii.2025.3582752) | ✓ |
| 2025 | TCAS-II | A 7.5-GHz Frequency-Hopping CDMA UWB Transceiver for Secure Multi-Sensor Connectivity | [10.1109/tcsii.2024.3503771](https://doi.org/10.1109/tcsii.2024.3503771) | 待补 |
| 2025 | TCAS-II | Analysis of Fractional Spurs in a DTC-Assisted ADPLL Exploiting Crystal-Oscillator Waveform With Harmonic-Based Digital Predistortion | [10.1109/tcsii.2025.3584351](https://doi.org/10.1109/tcsii.2025.3584351) | ✓ |
| 2025 | TCAS-II | Asymmetry Effects on Thermal and Flicker Phase Noise of Rotary Traveling-Wave Oscillators | [10.1109/tcsii.2025.3625410](https://doi.org/10.1109/tcsii.2025.3625410) | ✓ |
| 2025 | TMTT | A Low-Jitter and Spur Dual-Edge Sub-Sampling Phase-Locked Loop With Double-Balanced Sampling Mixer-Adopted Phase Detector | [10.1109/tmtt.2025.3592277](https://doi.org/10.1109/tmtt.2025.3592277) | 待补 |
| 2025 | VLSI | A 1 ppb MEMS Oscillator Achieving -90 dBc/Hz at 10 Hz Offset Enabled by 5 M $\Omega$ TIA and 360° Phase Shifter | [10.23919/vlsitechnologyandcir65189.2025.11075175](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075175) | 待补 |
| 2025 | VLSI | A 150 GHz High-Power-Density Phased-Array Transceiver in 65nm CMOS for 6G UE Module | [10.23919/vlsitechnologyandcir65189.2025.11074823](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074823) | 待补 |
| 2025 | VLSI | A 24.5-to-45.2-GHz Dual-Injection Clock Multiplier with Folded-Inductor-Based Magnetic-Flux Cancellation Achieving 32.83-fsrms Jitter and 0.037-mm2 Core Area | [10.23919/vlsitechnologyandcir65189.2025.11075069](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075069) | ✓ |
| 2025 | VLSI | A 52Gb/S 8.9Dbm EIRP 300Ghz-Band Amplifier-Last Outphasing Transmitter with Path Mismatch Calibration in 65nm CMOS | [10.23919/vlsitechnologyandcir65189.2025.11074869](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074869) | 待补 |
| 2025 | VLSI | A Ka-Band 8-Stream Phased-Array Receiver with Time-Hopping Blocker Rejection for 6G Applications | [10.23919/vlsitechnologyandcir65189.2025.11074812](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074812) | 待补 |
| 2024 | A-SSCC | A 0.6V Fully-Integrated BLE Transmitter in 65nm CMOS Using a Common-Mode-Ripple-Cancelled Hybrid PLL and a Duty-Cycle-Controlled Class-E/F2 PA Achieving 25% System Efficiency at 0dBm | [10.1109/a-sscc60305.2024.10848567](https://doi.org/10.1109/a-sscc60305.2024.10848567) | 待补 |
| 2024 | A-SSCC | A Compact D-Band Phase Shifter with 0.1-degree Phase Resolution and 0.8-degree RMS Phase Error in 65 nm CMOS | [10.1109/a-sscc60305.2024.10848583](https://doi.org/10.1109/a-sscc60305.2024.10848583) | 待补 |
| 2024 | A-SSCC | A Tiny 3.15–43.4-GHz 3.6-mW Divide-by-8 Ring-Based Injection-Locked Frequency Divider Using Multiphase Waveform Gating Technique | [10.1109/a-sscc60305.2024.10849187](https://doi.org/10.1109/a-sscc60305.2024.10849187) | ✓ |
| 2024 | ISCAS | A 24–71-GHz Tri-Mode Mixer Using Harmonic Selection for Multi-Band 5G NR | [10.1109/iscas58744.2024.10558040](https://doi.org/10.1109/iscas58744.2024.10558040) | 待补 |
| 2024 | ISCAS | A Peak-detector-based Ultra Low Power ECG ASIC for Early Detection of Cardio-Vascular Diseases | [10.1109/iscas58744.2024.10558031](https://doi.org/10.1109/iscas58744.2024.10558031) | 待补 |
| 2024 | ISSCC | 10.6 A 10GHz FMCW Modulator Achieving 680MHz/μs Chirp Slope and 150kHz rms Frequency Error Based on a Digital-PLL with a Non-Uniform Piecewise-Parabolic Digital Predistortion | [10.1109/isscc49657.2024.10454289](https://doi.org/10.1109/isscc49657.2024.10454289) | 待补 |
| 2024 | ISSCC | 24.3 A 236-to-266GHz 4-Element Amplifier-Last Phased-Array Transmitter in 65nm CMOS | [10.1109/isscc49657.2024.10454273](https://doi.org/10.1109/isscc49657.2024.10454273) | 待补 |
| 2024 | JSSC | A 65-nm Sub-10-mW Communication/Ranging Quadrature Uncertain-IF IR-UWB Transceiver With Twin-OOK Modulation | [10.1109/jssc.2023.3322134](https://doi.org/10.1109/jssc.2023.3322134) | 待补 |
| 2024 | JSSC | A Fully Integrated QPSK/16-QAM D-Band CMOS Transceiver With Mixed-Signal Baseband Circuitry Realizing Digital Interfaces | [10.1109/jssc.2024.3432759](https://doi.org/10.1109/jssc.2024.3432759) | ✓ |
| 2024 | JSSC | A Low-Power Radiation-Hardened Ka-Band CMOS Phased-Array Receiver for Small Satellite Constellation | [10.1109/jssc.2023.3308562](https://doi.org/10.1109/jssc.2023.3308562) | 待补 |
| 2024 | JSSC | A Sub-THz Full-Duplex Phased-Array Transceiver With Self-Interference Cancellation and LO Feedthrough Suppression | [10.1109/jssc.2024.3353067](https://doi.org/10.1109/jssc.2024.3353067) | 待补 |
| 2024 | JSSC | A Time-Mode-Modulation Digital Quadrature Power Amplifier Based on 1-bit Delta–Sigma Modulator and Hybrid FIR Filter | [10.1109/jssc.2023.3349002](https://doi.org/10.1109/jssc.2023.3349002) | 待补 |
| 2024 | JSSC | An IEEE 802.15.4/4z Coherent Quadrature Hybrid Correlation UWB Receiver in 65-nm CMOS | [10.1109/jssc.2024.3368281](https://doi.org/10.1109/jssc.2024.3368281) | 待补 |
| 2024 | RFIC | A 2.3nJ/b 32-APSK Polar Phase-Tracking Receiver with Two-Point Injection Technique | [10.1109/rfic61187.2024.10599980](https://doi.org/10.1109/rfic61187.2024.10599980) | 待补 |
| 2024 | RFIC | A 45-fsrms-Jitter, 144-to-162-GHz D-Band Frequency Synthesizer Using a Subsampling PLL and a Harmonic-Boosting Frequency Multiplier | [10.1109/rfic61187.2024.10600001](https://doi.org/10.1109/rfic61187.2024.10600001) | 待补 |
| 2024 | TCAS-I | A 0.14-nJ/b 200-Mb/s 2.7–3.5-GHz Quasi-Balanced FSK Transceiver With PLL-Based Modulation and Sideband Energy Detection | [10.1109/tcsi.2024.3365862](https://doi.org/10.1109/tcsi.2024.3365862) | 待补 |
| 2024 | TCAS-I | A Wide Tracking Range Heterodyne Phase-Tracking Receiver With 1-bit Phase-Domain Demodulation | [10.1109/tcsi.2024.3424880](https://doi.org/10.1109/tcsi.2024.3424880) | 待补 |
| 2024 | TCAS-I | A Wide-Input-Range Time-Based Buck Converter With Adaptive Gain and Continuous Phase Preset for Seamless PFM/PWM Transitions | [10.1109/tcsi.2024.3371969](https://doi.org/10.1109/tcsi.2024.3371969) | 待补 |
| 2024 | TED | Dual-Layer Proton Irradiation for Passive Component Enhancement and Noise Coupling Suppression on CMOS Process | [10.1109/ted.2024.3412866](https://doi.org/10.1109/ted.2024.3412866) | 待补 |
| 2024 | VLSI | A 25.4-27.5 GHz Ping-Pong Charge-Sharing Locking PLL Achieving 42 fs Jitter with Implicit Reference Frequency Doubling | [10.1109/vlsitechnologyandcir46783.2024.10631558](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631558) | ✓ |
| 2024 | VLSI | A 28GHz 4-Stream Time-Division MIMO Phased-Array Receiver Utilizing Nyquist-Rate Fast Beam Switching for 5G and Beyond | [10.1109/vlsitechnologyandcir46783.2024.10631537](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631537) | 待补 |
| 2024 | VLSI | A 28GHz 5G NR Wirelessly Powered Relay Transceiver Using Rectifier-Type 4th-Order Sub-Harmonic Mixer | [10.1109/vlsitechnologyandcir46783.2024.10631501](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631501) | 待补 |
| 2024 | VLSI | A 640-Gb/s $4\times 4$-MIMO D-Band CMOS Transceiver Chipset | [10.1109/vlsitechnologyandcir46783.2024.10631487](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631487) | 待补 |
| 2023 | CICC | A 2.6GHz ΔΣ Fractional-N Bang-Bang PLL with FIR-Embedded Injection-Locking Phase-Domain Low-Pass Filter | [10.1109/cicc57935.2023.10121264](https://doi.org/10.1109/cicc57935.2023.10121264) | 待补 |
| 2023 | ESSCIRC | A 17.3mW IEEE 802.15.4/4z Coherent Quadrature Hybrid Correlation UWB Receiver in 65nm CMOS | [10.1109/esscirc59616.2023.10268811](https://doi.org/10.1109/esscirc59616.2023.10268811) | 待补 |
| 2023 | ESSCIRC | A 24-49-GHz CMOS Area-Efficient Phase-Invariant Mixed-Type Attenuator With Capacitive Compensation for 5G New Radio | [10.1109/esscirc59616.2023.10268767](https://doi.org/10.1109/esscirc59616.2023.10268767) | 待补 |
| 2023 | ESSCIRC | A Dual-Mode Bi-Directional CMOS Mixer Using Push-Push Doubler for 300GHz-Band Transceivers | [10.1109/esscirc59616.2023.10268721](https://doi.org/10.1109/esscirc59616.2023.10268721) | 待补 |
| 2023 | ESSCIRC | Compute SNR-boosted 22 nm MRAM-based In-memory Computing Macro using Statistical Error Compensation | [10.1109/esscirc59616.2023.10268688](https://doi.org/10.1109/esscirc59616.2023.10268688) | 待补 |
| 2023 | ISCAS | Tunable $LC$ resonator for multiplexed multi-qubit readout | [10.1109/iscas46773.2023.10182075](https://doi.org/10.1109/iscas46773.2023.10182075) | ✓ |
| 2023 | ISSCC | 12.3 A Carrier-Phase-Recovery Loop for a 3.2pJ/b 24Gb/s QPSK Coherent Optical Receiver | [10.1109/isscc42615.2023.10067602](https://doi.org/10.1109/isscc42615.2023.10067602) | 待补 |
| 2023 | ISSCC | 19.4 A Small-Satellite-Mounted 256-Element Ka-Band CMOS Phased-Array Transmitter Achieving 63.8dBm EIRP Under 26.6W Power Consumption Using Single/Dual Circular Polarization Active Coupler | [10.1109/isscc42615.2023.10067451](https://doi.org/10.1109/isscc42615.2023.10067451) | 待补 |
| 2023 | ISSCC | 24.2 A 264-to-287GHz, −2.5dBm Output Power, and −92dBc/Hz 1MHz-Phase-Noise CMOS Signal Source Adopting a 75fsrms Jitter D-Band Cascaded Sub-Sampling PLL | [10.1109/isscc42615.2023.10067713](https://doi.org/10.1109/isscc42615.2023.10067713) | 待补 |
| 2023 | ISSCC | 28.5 A 900µW, 1-4GHz Input-Jitter-Filtering Digital-PLL-Based 25%-Duty-Cycle Quadrature-Clock Generator for Ultra-Low-Power Clock Distribution in High-Speed DRAM Interfaces | [10.1109/isscc42615.2023.10067283](https://doi.org/10.1109/isscc42615.2023.10067283) | 待补 |
| 2023 | ISSCC | 4.3 A 76.7fs-lntegrated-Jitter and −71.9dBc In-Band Fractional-Spur Bang-Bang Digital PLL Based on an Inverse-Constant-Slope DTC and FCW Subtractive Dithering | [10.1109/isscc42615.2023.10067719](https://doi.org/10.1109/isscc42615.2023.10067719) | 待补 |
| 2023 | ISSCC | 4.5 A 9.25GHz Digital PLL with Fractional-Spur Cancellation Based on a Multi-DTC Topology | [10.1109/isscc42615.2023.10067351](https://doi.org/10.1109/isscc42615.2023.10067351) | 待补 |
| 2023 | ISSCC | A 2.95mW/element Ka-band CMOS Phased-Array Receiver Utilizing On-Chip Distributed Radiation Sensors in Low-Earth-Orbit Small Satellite Constellation | [10.1109/isscc42615.2023.10067629](https://doi.org/10.1109/isscc42615.2023.10067629) | 待补 |
| 2023 | ISSCC | A Quadrature Uncertain-IF IR-UWB Transceiver with Twin-OOK Modulation | [10.1109/isscc42615.2023.10067737](https://doi.org/10.1109/isscc42615.2023.10067737) | 待补 |
| 2023 | JSSC | A 20-μs Turn-On Time, 24-kHz Resolution, 1.5–100-MHz Digitally Programmable Temperature-Compensated Clock Generator | [10.1109/jssc.2022.3227139](https://doi.org/10.1109/jssc.2022.3227139) | 待补 |
| 2023 | JSSC | A 30-GHz Class-F Quadrature DCO Using Phase Shifts Between Drain–Gate–Source for Low Flicker Phase Noise and I/Q Exactness | [10.1109/jssc.2023.3237788](https://doi.org/10.1109/jssc.2023.3237788) | ✓ |
| 2023 | JSSC | A 37–43.5-GHz Phase and Amplitude Detection Circuit With 0.049° and 0.036-dB Accuracy for 5G Phased-Array Calibration Using Transformer-Based Injection-Enhanced ILFD | [10.1109/jssc.2023.3272829](https://doi.org/10.1109/jssc.2023.3272829) | 待补 |
| 2023 | JSSC | A 39-GHz CMOS Bidirectional Doherty Phased- Array Beamformer Using Shared-LUT DPD With Inter-Element Mismatch Compensation Technique for 5G Base Station | [10.1109/jssc.2022.3232137](https://doi.org/10.1109/jssc.2022.3232137) | 待补 |
| 2023 | JSSC | A Digital PLL-Based Phase Modulator With Non-Uniform Clock Compensation and Non-linearity Predistortion | [10.1109/jssc.2023.3270265](https://doi.org/10.1109/jssc.2023.3270265) | ✓ |
| 2023 | JSSC | A Low-Power 256-Element Ka-Band CMOS Phased-Array Receiver With On-Chip Distributed Radiation Sensors for Small Satellite Constellations | [10.1109/jssc.2023.3312535](https://doi.org/10.1109/jssc.2023.3312535) | 待补 |
| 2023 | TCAS-I | Exploring Speed Maximization of Frequency-to-Digital Conversion for Ultra-Low-Voltage VCO-Based ADCs | [10.1109/tcsi.2022.3223468](https://doi.org/10.1109/tcsi.2022.3223468) | ✓ |
| 2023 | TCAS-I | Phase Noise Analysis of Periodically ON/OFF Switched Oscillators | [10.1109/tcsi.2022.3211177](https://doi.org/10.1109/tcsi.2022.3211177) | 待补 |
| 2023 | TCAS-II | A 0.061-pJ/b/dB 28-Gb/s Gradient-Based Maximum Eye Tracking CDR With 2-Tap DFE Adaptation in 28-nm CMOS | [10.1109/tcsii.2023.3277838](https://doi.org/10.1109/tcsii.2023.3277838) | 待补 |
| 2023 | TCAS-II | A Compact, Low-Power, Low-NF, Millimeter-Wave Cascode LNA With Magnetic Coupling Feedback in 22-nm FD-SOI CMOS for 5G Applications | [10.1109/tcsii.2022.3224412](https://doi.org/10.1109/tcsii.2022.3224412) | ✓ |
| 2023 | TCAS-II | An On-Chip Picoampere-Level Leakage Current Sensor for Quantum Processors in 22-nm FD-SOI CMOS | [10.1109/tcsii.2022.3231568](https://doi.org/10.1109/tcsii.2022.3231568) | ✓ |
| 2023 | VLSI | A 122fsrms-Jitter and −60dBc-Reference-Spur 12.24GHz MDLL with a 102 - Multiplication Factor Using a Power-Gating Technique | [10.23919/vlsitechnologyandcir57934.2023.10185338](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185338) | 待补 |
| 2023 | VLSI | A 2GS/s 11b 8x Interleaved ADC with 9.2 ENOB and 69.9dB SFDR in 28nm CMOS | [10.23919/vlsitechnologyandcir57934.2023.10185370](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185370) | 待补 |
| 2023 | VLSI | A 50μW Ring-Type Complementary Inverse-Class-D Oscillator with 191.4dBc/Hz FoM and 205.6dBc/Hz FoMA | [10.23919/vlsitechnologyandcir57934.2023.10185366](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185366) | ✓ |
| 2023 | VLSI | A Sub-THz Full-Duplex Phased-Array Transceiver with Self-Interference Cancellation and LO Feedthrough Suppression | [10.23919/vlsitechnologyandcir57934.2023.10185423](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185423) | 待补 |
| 2023 | VLSI | A Time-Mode-Modulation Digital Quadrature Power Amplifier Based on 1-bit Delta-Sigma Modulator and Transformer Combined FIR FIlter | [10.23919/vlsitechnologyandcir57934.2023.10185368](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185368) | 待补 |
| 2022 | A-SSCC | A 37-39GHz Phase and Amplitude Detection Circuit with 0.060 degree and 0.043dB RMS Errors for the Calibration of 5GNR Phased-Array Beamforming | [10.1109/a-sscc56115.2022.9980814](https://doi.org/10.1109/a-sscc56115.2022.9980814) | 待补 |
| 2022 | CICC | A 0.14nJ/b 200Mb/s Quasi-Balanced FSK Transceiver with Closed-Loop Modulation and Sideband Energy Detection | [10.1109/cicc53496.2022.9772812](https://doi.org/10.1109/cicc53496.2022.9772812) | 待补 |
| 2022 | CICC | A 20µs turn-on time, 24kHz resolution, 1.5-100MHz digitally programmable temperature-compensated clock generator with 7.5ppm/°C inaccuracy | [10.1109/cicc53496.2022.9772819](https://doi.org/10.1109/cicc53496.2022.9772819) | 待补 |
| 2022 | CICC | A 7.25-7.75GHz 5.9mW UWB Transceiver with -23.8dBm NBI Tolerance and 1.5cm Ranging Accuracy Using Uncertain IF and Pulse-Triggered Envelope/Energy Detection | [10.1109/cicc53496.2022.9772857](https://doi.org/10.1109/cicc53496.2022.9772857) | 待补 |
| 2022 | ESSCIRC | A 1.8-67GHz Divide-by-4 ILFD Using Area-Efficient Transformer-Based Injection-Enhancing Technique | [10.1109/esscirc55480.2022.9911503](https://doi.org/10.1109/esscirc55480.2022.9911503) | 待补 |
| 2022 | ESSCIRC | A 28GHz Area-Efficient CMOS Vector-Summing Phase Shifter Utilizing Phase-Inverting Type-I Poly-Phase Filter for 5G New Radio | [10.1109/esscirc55480.2022.9911339](https://doi.org/10.1109/esscirc55480.2022.9911339) | 待补 |
| 2022 | ESSCIRC | A CMOS Full-Wave Switching Rectifier with Frequency Up-Down Conversion for 5G NR Wirelessly-Powered Relay Transceivers | [10.1109/esscirc55480.2022.9911328](https://doi.org/10.1109/esscirc55480.2022.9911328) | 待补 |
| 2022 | ISCAS | An 8GHz Communication/Ranging IR-UWB Transmitter with Asymmetric Pulse Shaping and Frequency Hopping for Fine Ranging and Enhanced Link Margin | [10.1109/iscas48785.2022.9937854](https://doi.org/10.1109/iscas48785.2022.9937854) | 待补 |
| 2022 | ISCAS | Concurrent Effect of Redundancy and Switching Algorithms in SAR ADCs | [10.1109/iscas48785.2022.9937809](https://doi.org/10.1109/iscas48785.2022.9937809) | 待补 |
| 2022 | ISSCC | A 3.4mW/element Radiation-Hardened Ka-Band CMOS Phased-Array Receiver Utilizing Magnetic-Tuning Phase Shifter for Small Satellite Constellation | [10.1109/isscc42614.2022.9731557](https://doi.org/10.1109/isscc42614.2022.9731557) | 待补 |
| 2022 | ISSCC | A 97fsrms-Jitter and 68-Multiplication Factor, 8.16GHz Ring-Oscillator Injection-Locked Clock Multiplier with Power-Gating Injection-Locking and Background Multi-Functional Digital Calibrator | [10.1109/isscc42614.2022.9731713](https://doi.org/10.1109/isscc42614.2022.9731713) | 待补 |
| 2022 | JSSC | A 32-MHz, 34-μW Temperature-Compensated RC Oscillator Using Pulse Density Modulated Resistors | [10.1109/jssc.2021.3121014](https://doi.org/10.1109/jssc.2021.3121014) | ✓ |
| 2022 | JSSC | A 5.2 Gb/s Receiver for Next-Generation 8K Displays in 180 nm CMOS Process | [10.1109/jssc.2022.3155514](https://doi.org/10.1109/jssc.2022.3155514) | ✓ |
| 2022 | JSSC | A Bi-Directional 300-GHz-Band Phased-Array Transceiver in 65-nm CMOS With Outphasing Transmitting Mode and LO Emission Cancellation | [10.1109/jssc.2022.3179166](https://doi.org/10.1109/jssc.2022.3179166) | 待补 |
| 2022 | JSSC | A Charge-Sharing IIR Filter With Linear Interpolation and High Stopband Rejection | [10.1109/jssc.2022.3166960](https://doi.org/10.1109/jssc.2022.3166960) | ✓ |
| 2022 | JSSC | A Clock-Phase Reuse Technique for Discrete-Time Bandpass Filters | [10.1109/jssc.2021.3086621](https://doi.org/10.1109/jssc.2021.3086621) | ✓ |
| 2022 | JSSC | A Compact 0.2–0.3-V Inverse-Class-F23 Oscillator for Low 1/f 3 Noise Over Wide Tuning Range | [10.1109/jssc.2021.3098770](https://doi.org/10.1109/jssc.2021.3098770) | ✓ |
| 2022 | JSSC | A Deep-Subthreshold Variation-Aware 0.2-V Open-Loop VCO-Based ADC | [10.1109/jssc.2021.3114006](https://doi.org/10.1109/jssc.2021.3114006) | ✓ |
| 2022 | JSSC | A Ka-Band SATCOM Transceiver in 65-nm CMOS With High-Linearity TX and Dual-Channel Wide-Dynamic-Range RX for Terrestrial Terminal | [10.1109/jssc.2021.3096190](https://doi.org/10.1109/jssc.2021.3096190) | 待补 |
| 2022 | JSSC | A mm-Wave Switched-Capacitor RFDAC | [10.1109/jssc.2022.3142718](https://doi.org/10.1109/jssc.2022.3142718) | ✓ |
| 2022 | JSSC | Analysis and Design of 8-to-101.6-GHz Injection-Locked Frequency Divider by Five With Concurrent Dual-Path Multi-Injection Topology | [10.1109/jssc.2021.3134486](https://doi.org/10.1109/jssc.2021.3134486) | 待补 |
| 2022 | RFIC | A Ka- Band Dual Circularly Polarized CMOS Transmitter with Adaptive Scan Impedance Tuner and Active XPD Calibration Technique for Satellite Terminal | [10.1109/rfic54546.2022.9863148](https://doi.org/10.1109/rfic54546.2022.9863148) | 待补 |
| 2022 | TCAS-I | A 13-Bit 2-GS/s Time-Interleaved ADC With Improved Correlation-Based Timing Skew Calibration Strategy | [10.1109/tcsi.2021.3122984](https://doi.org/10.1109/tcsi.2021.3122984) | 待补 |
| 2022 | TCAS-I | A 20 MHz–2 GHz Inductorless Two-Fold Noise-Canceling Low-Noise Amplifier in 28-nm CMOS | [10.1109/tcsi.2021.3092960](https://doi.org/10.1109/tcsi.2021.3092960) | ✓ |
| 2022 | TCAS-I | A Broadband Fully Integrated Power Amplifier Using Waveform Shaping Multi-Resonance Harmonic Matching Network | [10.1109/tcsi.2021.3095708](https://doi.org/10.1109/tcsi.2021.3095708) | ✓ |
| 2022 | TCAS-I | A Gm -Boosting Technique for Millimeter-Wave Low-Noise Amplifiers in 28-nm Triple-Well Bulk CMOS Using Floating Resistor in Body Biasing | [10.1109/tcsi.2022.3200161](https://doi.org/10.1109/tcsi.2022.3200161) | ✓ |
| 2022 | TCAS-I | Flicker Phase-Noise Reduction Using Gate–Drain Phase Shift in Transformer-Based Oscillators | [10.1109/tcsi.2021.3131968](https://doi.org/10.1109/tcsi.2021.3131968) | ✓ |
| 2022 | TCAS-I | Mismatch Analysis of DTCs With an Improved BIST-TDC in 28-nm CMOS | [10.1109/tcsi.2021.3105451](https://doi.org/10.1109/tcsi.2021.3105451) | ✓ |
| 2022 | TCAS-I | Novel Feed-Forward Technique for Digital Bang-Bang PLL to Achieve Fast Lock and Low Phase Noise | [10.1109/tcsi.2022.3146788](https://doi.org/10.1109/tcsi.2022.3146788) | 待补 |
| 2022 | TCAS-II | A 900-MS/s SAR-Based Time-Interleaved ADC With a Fully Programmable Interleaving Factor and On-Chip Scalable Background Calibrations | [10.1109/tcsii.2022.3182217](https://doi.org/10.1109/tcsii.2022.3182217) | 待补 |
| 2022 | TCAS-II | A Quantization Noise Reduction Method for Delta-Sigma Fractional-N PLLs Using Cascaded Injection-Locked Oscillators | [10.1109/tcsii.2022.3161063](https://doi.org/10.1109/tcsii.2022.3161063) | 待补 |
| 2022 | TCAS-II | Design of High-IF Discrete-Time Receivers for IoT: Demystifying Aliasing Trade-Offs | [10.1109/tcsii.2022.3175431](https://doi.org/10.1109/tcsii.2022.3175431) | ✓ |
| 2022 | VLSI | A 28-GHz Fully-Passive Retro-Reflective Phased-Array Backscattering Transceiver for 5G Network with 24-GHz Beam-Steered Wireless Power Transfer | [10.1109/vlsitechnologyandcir46769.2022.9830286](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830286) | 待补 |
| 2022 | VLSI | A 39-GHz CMOS Bi-Directional Doherty Phased-Array Beamformer Using Shared-LUT DPD with Inter-Element Mismatch Compensation Technique for 5G Base-Station | [10.1109/vlsitechnologyandcir46769.2022.9830274](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830274) | 待补 |
| 2022 | VLSI | A DPLL-Based Phase Modulator Achieving -46dB EVM with A Fast Two-Step DCO Nonlinearity Calibration and Non-Uniform Clock Compensation | [10.1109/vlsitechnologyandcir46769.2022.9830398](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830398) | ✓ |
| 2021 | ASP-DAC | 28GHz Phase Shifter with Temperature Compensation for 5G NR Phased-array Transceiver | [10.1145/3394885.3431650](https://doi.org/10.1145/3394885.3431650) | 待补 |
| 2021 | ASP-DAC | A 0.41W 34Gb/s 300GHz CMOS Wireless Transceiver | [10.1145/3394885.3431645](https://doi.org/10.1145/3394885.3431645) | 待补 |
| 2021 | ASP-DAC | A DSM-based Polar Transmitter with 23.8% System Efficiency | [10.1145/3394885.3431653](https://doi.org/10.1145/3394885.3431653) | 待补 |
| 2021 | ASP-DAC | A High Accuracy Phase and Amplitude Detection Circuit for Calibration of 28GHz Phased Array Beamformer System | [10.1145/3394885.3431648](https://doi.org/10.1145/3394885.3431648) | 待补 |
| 2021 | CICC | A 13.6-69.1GHz 5.6mW Ring-Type Injection-Locked Frequency Divider by Five with >20% Continuous Locking Range and Operation up to 101.6GHz in 28nm CMOS | [10.1109/cicc51472.2021.9431565](https://doi.org/10.1109/cicc51472.2021.9431565) | 待补 |
| 2021 | ESSCIRC | A 0.25 mm2 BLE Transmitter with Direct Antenna Interface and 19% System Efficiency Using Duty-Cycled Edge-Timing Calibration | [10.1109/esscirc53450.2021.9567781](https://doi.org/10.1109/esscirc53450.2021.9567781) | 待补 |
| 2021 | ESSCIRC | A 28-GHz Switched-Filter Phase Shifter with Fine Phase-Tuning Capability Using Back-Gate Biasing in 22-nm FD-SOI CMOS | [10.1109/esscirc53450.2021.9567845](https://doi.org/10.1109/esscirc53450.2021.9567845) | ✓ |
| 2021 | ESSCIRC | A Charge-Rotating IIR Filter with Linear Interpolation and High Stop-Band Rejection | [10.1109/esscirc53450.2021.9567811](https://doi.org/10.1109/esscirc53450.2021.9567811) | ✓ |
| 2021 | ESSCIRC | An 800-mA Time-Based Boost Converter in 0.18µm BCD with Right-Half-Plane Zero Elimination and 96% Power Efficiency | [10.1109/esscirc53450.2021.9567838](https://doi.org/10.1109/esscirc53450.2021.9567838) | 待补 |
| 2021 | ISSCC | 22.2 A 300GHz-Band Phased-Array Transceiver Using Bi-Directional Outphasing and Hartley Architecture in 65nm CMOS | [10.1109/isscc42613.2021.9365968](https://doi.org/10.1109/isscc42613.2021.9365968) | 待补 |
| 2021 | ISSCC | 23.4 An 82fsrms-Jitter and 22.5mW-Power, 102GHz W-Band PLL Using a Power-Gating Injection-Locked Frequency-Multiplier-Based Phase Detector in 65nm CMOS | [10.1109/isscc42613.2021.9365956](https://doi.org/10.1109/isscc42613.2021.9365956) | 待补 |
| 2021 | JSSC | A 0.02–4.5-GHz LN(T)A in 28-nm CMOS for 5G Exploiting Noise Reduction and Current Reuse | [10.1109/jssc.2020.3018680](https://doi.org/10.1109/jssc.2020.3018680) | ✓ |
| 2021 | JSSC | A 16-Gb/s -11.6-dBm OMA Sensitivity 0.7-pJ/bit Optical Receiver in 65-nm CMOS Enabled by Duobinary Sampling | [10.1109/jssc.2021.3064248](https://doi.org/10.1109/jssc.2021.3064248) | ✓ |
| 2021 | JSSC | A 91.15% Efficient 2.3–5-V Input 10–35-V Output Hybrid Boost Converter for LED-Driver Applications | [10.1109/jssc.2021.3098495](https://doi.org/10.1109/jssc.2021.3098495) | 待补 |
| 2021 | JSSC | A CMOS Dual-Polarized Phased-Array Beamformer Utilizing Cross-Polarization Leakage Cancellation for 5G MIMO Systems | [10.1109/jssc.2020.3045258](https://doi.org/10.1109/jssc.2020.3045258) | 待补 |
| 2021 | JSSC | A Distributed Stubs Technique to Mitigate Flicker Noise Upconversion in a mm-Wave Rotary Traveling-Wave Oscillator | [10.1109/jssc.2020.3044278](https://doi.org/10.1109/jssc.2020.3044278) | ✓ |
| 2021 | JSSC | A Type-II Phase-Tracking Receiver | [10.1109/jssc.2020.3005797](https://doi.org/10.1109/jssc.2020.3005797) | ✓ |
| 2021 | JSSC | Unbalanced Power Amplifier: An Architecture for Broadband Back-Off Efficiency Enhancement | [10.1109/jssc.2020.3014244](https://doi.org/10.1109/jssc.2020.3014244) | ✓ |
| 2021 | TCAS-I | A 0.7-V Sub-mW Type-II Phase-Tracking Bluetooth Low Energy Receiver in 28-nm CMOS | [10.1109/tcsi.2021.3070782](https://doi.org/10.1109/tcsi.2021.3070782) | ✓ |
| 2021 | TCAS-I | A 0.85mm2 BLE Transceiver Using an On-Chip Harmonic-Suppressed RFIO Circuitry With T/R Switch | [10.1109/tcsi.2020.3033540](https://doi.org/10.1109/tcsi.2020.3033540) | 待补 |
| 2021 | TCAS-I | A Bias-Current-Free Fractional-N Hybrid PLL for Low-Voltage Clock Generation | [10.1109/tcsi.2021.3090567](https://doi.org/10.1109/tcsi.2021.3090567) | 待补 |
| 2021 | TCAS-I | A Novel Topology of Coupled Phase-Locked Loops | [10.1109/tcsi.2020.3043466](https://doi.org/10.1109/tcsi.2020.3043466) | 待补 |
| 2021 | TCAS-I | An Active-Under-Coil RFDAC With Analog Linear Interpolation in 28-nm CMOS | [10.1109/tcsi.2021.3059368](https://doi.org/10.1109/tcsi.2021.3059368) | ✓ |
| 2021 | TCAS-II | A 2.4-GHz Crystal-Less GFSK Receiver Using an Auxiliary Multiphase BBPLL for Digital Output Demodulation With Enhanced Frequency Scaling | [10.1109/tcsii.2020.3032149](https://doi.org/10.1109/tcsii.2020.3032149) | 待补 |
| 2021 | TCAS-II | A 38.6-fJ/Conv.-Step Inverter-Based Continuous-Time Bandpass ΔΣ ADC in 28 nm Using Asynchronous SAR Quantizer | [10.1109/tcsii.2021.3089831](https://doi.org/10.1109/tcsii.2021.3089831) | ✓ |
| 2021 | TCAS-II | A Fully Integrated GaN Dual-Channel Power Amplifier With Crosstalk Suppression for 5G Massive MIMO Transmitters | [10.1109/tcsii.2020.3008365](https://doi.org/10.1109/tcsii.2020.3008365) | ✓ |
| 2021 | VLSI | A Fast-Beam-Switching 28-GHz Phased-Array Transceiver Supporting Cross-Polarization Leakage Self-Cancellation | [10.23919/vlsicircuits52068.2021.9492496](https://doi.org/10.23919/vlsicircuits52068.2021.9492496) | 待补 |
| 2021 | VLSI | A Feedforward and Feedback Constant-Slope Digital-to-Time Converter in 28nm CMOS Achieving ≤ 0.12% INL/Range over >100mV Supply Range | [10.23919/vlsicircuits52068.2021.9492452](https://doi.org/10.23919/vlsicircuits52068.2021.9492452) | ✓ |

## 暂缓记录

### 非研究论文剔除
- 2024 TCAS-II「RFIC Reuse Techniques to Enable Ultra-Low-Power IoT: A Tutorial」10.1109/tcsii.2023.3339373
- 2021 TCAS-II「Oscillator Flicker Phase Noise: A Tutorial」10.1109/tcsii.2020.3043165
- 2022 TCAS-II「Multirate Timestamp Modeling for Ultralow-Jitter Frequency Synthesis: A Tutorial」10.1109/tcsii.2022.3171498
- 2021 JSSC「New Associate Editor」10.1109/jssc.2021.3106716
- 2021 JSSC「New Associate Editors」10.1109/jssc.2021.3100694
- 2022 JSSC「Guest Editorial Message From the Outgoing Editor-in-Chief」10.1109/jssc.2022.3189616
- 2024 ISSCC「Tutorial: Calibration Techniques in PLLs」10.1109/isscc49657.2024.11007243
- 2022 JSSC「Special Section on the 47th IEEE European Solid-State Circuits Conference (ESSCIRC)」10.1109/jssc.2022.3174500
- 2024 JSSC「Guest Editorial Introduction to the Special Section on the 2023 RFIC Symposium」10.1109/jssc.2024.3379608
- 2021 ISSCC「Short Course: PLL Architectures, Tradeoffs, and Key Application Considerations」10.1109/isscc42613.2020.11005804
- 2022 JSSC「Guest Editorial Introduction to the Special Section on the 2021 Asian Solid-State Circuits Conference (A-SSCC)」10.1109/jssc.2022.3196310
- 2022 CICC「Recent Advances in High-Performance Frequency Synthesizer Design」10.1109/cicc53496.2022.9772842（Session Overview/SE 场次/综述邀请类）
- 2024 ISCAS「Sub-THz CMOS Phased-Array Transceiver Design for 6G」10.1109/iscas58744.2024.10558299（Session Overview/SE 场次/综述邀请类）
- 2021 ISSCC「Session 20 Overview: High-Performance VCOs」10.1109/isscc42613.2021.9365970（Session Overview/SE 场次/综述邀请类）
- 2021 ISSCC「SE3: Favorite Circuit Design and Testing Mistakes of Starting Engineers」10.1109/isscc42613.2021.9365991（Session Overview/SE 场次/综述邀请类）
- 2021 ISSCC「Session 32 Overview: Frequency Synthesizers」10.1109/isscc42613.2021.9366059（Session Overview/SE 场次/综述邀请类）

### 模糊查重剔除（疑图内同题异版，协调者合并时可再判定是否按 venue 分别计数）
- 相似度 0.980：2026 JSSC「A 1.54-pJ/b 64-Gb/s 16-QAM Intradyne Coherent Optical Receiver in 28-nm CMOS」10.1109/jssc.2025.3635729 vs 图内「36.7 A 1.54pJ/b 64Gb/s 16-QAM Intradyne Coherent Optical Receiver in 28nm CMOS」
- 相似度 0.987：2022 JSSC「A 12.5-GHz Fractional-N Type-I Sampling PLL Achieving 58-fs Integrated Jitter」10.1109/jssc.2021.3123827 vs 图内「17.5 A 12.5GHz Fractional-N Type-I Sampling PLL Achieving 58fs Integrated Jitter」
- 相似度 0.959：2021 JSSC「A 32-kHz-Reference 2.4-GHz Fractional- N Oversampling PLL With 200-kHz Loop Bandwidth」10.1109/jssc.2021.3106514 vs 图内「32.7 A 32kHz-Reference 2.4GHz Fractional-N Oversampling PLL with 200kHz Loop Bandwidth」
- 相似度 0.959：2023 CICC「A 6.5-to-8GHz Cascaded Dual-Fractional-N Digital PLL Achieving -63.7dBc Fractional Spurs with 50MHz Reference」10.1109/cicc57935.2023.10121180 vs 图内「A 6.5-to-8-GHz Cascaded Dual-Fractional- N Digital PLL Achieving - 52.79-dBc Fractional Spur With 50-MHz Reference」

### 标题命中剔除（DOI 不在图内、标题与图内期刊版相同）
- 2021 VLSI「A 28-GHz Phased-Array Relay Transceiver for 5G Network Using Vector-Summing Backscatter with 24-GHz Wireless Power and LO Transfer」10.23919/vlsicircuits52068.2021.9492431

### 待逐 DOI 复核（142 篇，Crossref 429 阻断；复核通过前勿合并入主表）
- 2026 CICC 10.1109/cicc65509.2026.11509515（Pavan Kumar Hanumolu）
- 2026 CICC 10.1109/cicc65509.2026.11509620（Pavan Kumar Hanumolu）
- 2026 CICC 10.1109/cicc65509.2026.11509475（Pavan Kumar Hanumolu）
- 2026 CICC 10.1109/cicc65509.2026.11509599（Pavan Kumar Hanumolu）
- 2026 CICC 10.1109/cicc65509.2026.11509607（Jaehyouk Choi）
- 2026 CICC 10.1109/cicc65509.2026.11509576（Pavan Kumar Hanumolu）
- 2026 ISCAS 10.1109/iscas66217.2026.11562289（Woogeun Rhee）
- 2026 ISSCC 10.1109/isscc49663.2026.11409004（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3665184（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3765868（Pavan Kumar Hanumolu）
- 2026 JSSC 10.1109/jssc.2026.3653449（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3657367（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2025.3607917（Pavan Kumar Hanumolu）
- 2026 JSSC 10.1109/jssc.2026.3695546（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3695362（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3721929（Salvatore Levantino）
- 2026 JSSC 10.1109/jssc.2026.3681940（Jaehyouk Choi）
- 2026 JSSC 10.1109/jssc.2026.3677432（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3763543（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2025.3641547（Kenichi Okada）
- 2026 JSSC 10.1109/jssc.2026.3759135（Pavan Kumar Hanumolu）
- 2026 RFIC 10.1109/rfic70222.2026.11602305（Salvatore Levantino）
- 2026 RFIC 10.1109/rfic70222.2026.11602204（Kenichi Okada）
- 2026 RFIC 10.1109/rfic70222.2026.11602346（Jaehyouk Choi）
- 2026 TCAS-I 10.1109/tcsi.2026.3704009（Woogeun Rhee）
- 2026 TCAS-I 10.1109/tcsi.2026.3657294（Salvatore Levantino）
- 2026 TCAS-I 10.1109/tcsi.2026.3652827（Pavan Kumar Hanumolu）
- 2026 TCAS-II 10.1109/tcsii.2025.3632634（Salvatore Levantino）
- 2026 TMTT 10.1109/tmtt.2025.3619939（Kenichi Okada）
- 2026 TMTT 10.1109/tmtt.2025.3625564（Kenichi Okada）
- 2026 TMTT 10.1109/tmtt.2026.3748505（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577332（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577364（Jaehyouk Choi）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577644（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577481（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577235（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577400（Kenichi Okada）
- 2026 VLSI 10.1109/vlsitechnologyandcir65830.2026.11577405（Jaehyouk Choi）
- 2025 A-SSCC 10.1109/a-sscc67472.2025.11349426（Kenichi Okada）
- 2025 ASP-DAC 10.1145/3658617.3698483（Kenichi Okada）
- 2025 ASP-DAC 10.1145/3658617.3698488（Kenichi Okada）
- 2025 ASP-DAC 10.1145/3658617.3698487（Kenichi Okada）
- 2025 ISCAS 10.1109/iscas56072.2025.11043907（Woogeun Rhee）
- 2025 ISCAS 10.1109/iscas56072.2025.11043220（Woogeun Rhee）
- 2025 ISSCC 10.1109/isscc49661.2025.10904607（Kenichi Okada）
- 2025 ISSCC 10.1109/isscc49661.2025.10904741（Jaehyouk Choi）
- 2025 ISSCC 10.1109/isscc49661.2025.10904710（Salvatore Levantino）
- 2025 ISSCC 10.1109/isscc49661.2025.10904639（Kenichi Okada）
- 2025 JSSC 10.1109/jssc.2025.3569172（Woogeun Rhee）
- 2025 JSSC 10.1109/jssc.2024.3515640（Kenichi Okada）
- 2025 JSSC 10.1109/jssc.2025.3577051（Kenichi Okada）
- 2025 JSSC 10.1109/jssc.2024.3433026（Jaehyouk Choi）
- 2025 JSSC 10.1109/jssc.2024.3523474（Jaehyouk Choi）
- 2025 JSSC 10.1109/jssc.2024.3442013（Pavan Kumar Hanumolu）
- 2025 JSSC 10.1109/jssc.2025.3611233（Kenichi Okada）
- 2025 RFIC 10.1109/rfic61188.2025.11082890（Kenichi Okada）
- 2025 TCAS-II 10.1109/tcsii.2024.3503771（Woogeun Rhee）
- 2025 TMTT 10.1109/tmtt.2025.3592277（Kenichi Okada）
- 2025 VLSI 10.23919/vlsitechnologyandcir65189.2025.11075175（Pavan Kumar Hanumolu）
- 2025 VLSI 10.23919/vlsitechnologyandcir65189.2025.11074823（Kenichi Okada）
- 2025 VLSI 10.23919/vlsitechnologyandcir65189.2025.11074869（Kenichi Okada）
- 2025 VLSI 10.23919/vlsitechnologyandcir65189.2025.11074812（Kenichi Okada）
- 2024 A-SSCC 10.1109/a-sscc60305.2024.10848567（Woogeun Rhee）
- 2024 A-SSCC 10.1109/a-sscc60305.2024.10848583（Kenichi Okada）
- 2024 ISCAS 10.1109/iscas58744.2024.10558040（Kenichi Okada）
- 2024 ISCAS 10.1109/iscas58744.2024.10558031（Kenichi Okada）
- 2024 ISSCC 10.1109/isscc49657.2024.10454289（Salvatore Levantino）
- 2024 ISSCC 10.1109/isscc49657.2024.10454273（Kenichi Okada）
- 2024 JSSC 10.1109/jssc.2023.3322134（Woogeun Rhee）
- 2024 JSSC 10.1109/jssc.2023.3308562（Kenichi Okada）
- 2024 JSSC 10.1109/jssc.2024.3353067（Kenichi Okada）
- 2024 JSSC 10.1109/jssc.2023.3349002（Kenichi Okada）
- 2024 JSSC 10.1109/jssc.2024.3368281（Woogeun Rhee）
- 2024 RFIC 10.1109/rfic61187.2024.10599980（Woogeun Rhee）
- 2024 RFIC 10.1109/rfic61187.2024.10600001（Jaehyouk Choi）
- 2024 TCAS-I 10.1109/tcsi.2024.3365862（Woogeun Rhee）
- 2024 TCAS-I 10.1109/tcsi.2024.3424880（Woogeun Rhee）
- 2024 TCAS-I 10.1109/tcsi.2024.3371969（Salvatore Levantino）
- 2024 TED 10.1109/ted.2024.3412866（Kenichi Okada）
- 2024 VLSI 10.1109/vlsitechnologyandcir46783.2024.10631537（Kenichi Okada）
- 2024 VLSI 10.1109/vlsitechnologyandcir46783.2024.10631501（Kenichi Okada）
- 2024 VLSI 10.1109/vlsitechnologyandcir46783.2024.10631487（Kenichi Okada）
- 2023 CICC 10.1109/cicc57935.2023.10121264（Woogeun Rhee）
- 2023 ESSCIRC 10.1109/esscirc59616.2023.10268811（Woogeun Rhee）
- 2023 ESSCIRC 10.1109/esscirc59616.2023.10268767（Kenichi Okada）
- 2023 ESSCIRC 10.1109/esscirc59616.2023.10268721（Kenichi Okada）
- 2023 ESSCIRC 10.1109/esscirc59616.2023.10268688（Pavan Kumar Hanumolu）
- 2023 ISSCC 10.1109/isscc42615.2023.10067602（Pavan Kumar Hanumolu）
- 2023 ISSCC 10.1109/isscc42615.2023.10067451（Kenichi Okada）
- 2023 ISSCC 10.1109/isscc42615.2023.10067713（Jaehyouk Choi）
- 2023 ISSCC 10.1109/isscc42615.2023.10067283（Jaehyouk Choi）
- 2023 ISSCC 10.1109/isscc42615.2023.10067719（Salvatore Levantino）
- 2023 ISSCC 10.1109/isscc42615.2023.10067351（Salvatore Levantino）
- 2023 ISSCC 10.1109/isscc42615.2023.10067629（Kenichi Okada）
- 2023 ISSCC 10.1109/isscc42615.2023.10067737（Woogeun Rhee）
- 2023 JSSC 10.1109/jssc.2022.3227139（Pavan Kumar Hanumolu）
- 2023 JSSC 10.1109/jssc.2023.3272829（Kenichi Okada）
- 2023 JSSC 10.1109/jssc.2022.3232137（Kenichi Okada）
- 2023 JSSC 10.1109/jssc.2023.3312535（Kenichi Okada）
- 2023 TCAS-I 10.1109/tcsi.2022.3211177（Salvatore Levantino）
- 2023 TCAS-II 10.1109/tcsii.2023.3277838（Woogeun Rhee）
- 2023 VLSI 10.23919/vlsitechnologyandcir57934.2023.10185338（Jaehyouk Choi）
- 2023 VLSI 10.23919/vlsitechnologyandcir57934.2023.10185370（Salvatore Levantino）
- 2023 VLSI 10.23919/vlsitechnologyandcir57934.2023.10185423（Kenichi Okada）
- 2023 VLSI 10.23919/vlsitechnologyandcir57934.2023.10185368（Kenichi Okada）
- 2022 A-SSCC 10.1109/a-sscc56115.2022.9980814（Kenichi Okada）
- 2022 CICC 10.1109/cicc53496.2022.9772812（Woogeun Rhee）
- 2022 CICC 10.1109/cicc53496.2022.9772819（Pavan Kumar Hanumolu）
- 2022 CICC 10.1109/cicc53496.2022.9772857（Woogeun Rhee）
- 2022 ESSCIRC 10.1109/esscirc55480.2022.9911503（Kenichi Okada）
- 2022 ESSCIRC 10.1109/esscirc55480.2022.9911339（Kenichi Okada）
- 2022 ESSCIRC 10.1109/esscirc55480.2022.9911328（Kenichi Okada）
- 2022 ISCAS 10.1109/iscas48785.2022.9937854（Woogeun Rhee）
- 2022 ISCAS 10.1109/iscas48785.2022.9937809（Salvatore Levantino）
- 2022 ISSCC 10.1109/isscc42614.2022.9731557（Kenichi Okada）
- 2022 ISSCC 10.1109/isscc42614.2022.9731713（Jaehyouk Choi）
- 2022 JSSC 10.1109/jssc.2022.3179166（Kenichi Okada）
- 2022 JSSC 10.1109/jssc.2021.3096190（Kenichi Okada）
- 2022 JSSC 10.1109/jssc.2021.3134486（Salvatore Levantino）
- 2022 RFIC 10.1109/rfic54546.2022.9863148（Kenichi Okada）
- 2022 TCAS-I 10.1109/tcsi.2021.3122984（Woogeun Rhee）
- 2022 TCAS-I 10.1109/tcsi.2022.3146788（Salvatore Levantino）
- 2022 TCAS-II 10.1109/tcsii.2022.3182217（Salvatore Levantino）
- 2022 TCAS-II 10.1109/tcsii.2022.3161063（Woogeun Rhee）
- 2022 VLSI 10.1109/vlsitechnologyandcir46769.2022.9830286（Kenichi Okada）
- 2022 VLSI 10.1109/vlsitechnologyandcir46769.2022.9830274（Kenichi Okada）
- 2021 ASP-DAC 10.1145/3394885.3431650（Kenichi Okada）
- 2021 ASP-DAC 10.1145/3394885.3431645（Kenichi Okada）
- 2021 ASP-DAC 10.1145/3394885.3431653（Kenichi Okada）
- 2021 ASP-DAC 10.1145/3394885.3431648（Kenichi Okada）
- 2021 CICC 10.1109/cicc51472.2021.9431565（Salvatore Levantino）
- 2021 ESSCIRC 10.1109/esscirc53450.2021.9567781（Kenichi Okada）
- 2021 ESSCIRC 10.1109/esscirc53450.2021.9567838（Salvatore Levantino）
- 2021 ISSCC 10.1109/isscc42613.2021.9365968（Kenichi Okada）
- 2021 ISSCC 10.1109/isscc42613.2021.9365956（Jaehyouk Choi）
- 2021 JSSC 10.1109/jssc.2021.3098495（Pavan Kumar Hanumolu）
- 2021 JSSC 10.1109/jssc.2020.3045258（Kenichi Okada）
- 2021 TCAS-I 10.1109/tcsi.2020.3033540（Kenichi Okada）
- 2021 TCAS-I 10.1109/tcsi.2021.3090567（Woogeun Rhee）
- 2021 TCAS-I 10.1109/tcsi.2020.3043466（Salvatore Levantino）
- 2021 TCAS-II 10.1109/tcsii.2020.3032149（Woogeun Rhee）
- 2021 VLSI 10.23919/vlsicircuits52068.2021.9492496（Kenichi Okada）

### 其他
- 2026 年论文年份为 Crossref published 年份（含 JSSC early-access 后正式刊期、2026 年会议），与图内 recent 口径（2021–2026）一致。
- 会议版与期刊版同题但均不在图内者两篇都保留（与批次 B 先例一致，如 Okada 相控阵系列）；仅与图内已有篇目同题异版者按模糊查重剔除。
