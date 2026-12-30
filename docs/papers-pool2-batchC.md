# 芯谱扩论文覆盖批次 pool2-C（Rebeiz / Hajimiri / Reynaert / Hao Min / Kinget）

日期：2026-12-30。基线 commit f994438。本批只写 `data/papers_extra_pool2C.csv` 与本文件，未改主表/graph/site，未 commit/push。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥2 秒（补充查询 2.2 秒），429 硬停后冷却降速续跑，未批量抓 Google Scholar。每位学者 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，`rows=1000`，`select=DOI,title,container-title,author,published,issued,type,URL,volume,page`。
- 召回补充：Hao Min 主查询精确匹配散布至第 668 位、顶会顶刊仅 4 篇（同名稀释明显漏召），另加 `query.affiliation=Fudan University`（rows=1000，精确命中止于第 82 位、顶会顶刊 16 篇）、`query.container-title` 定向 10 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/TCAS/TMTT 容器词，rows=300）与主查询 offset=1000 第二页；并集顶会顶刊 18 篇（机构查新增 12、container 查再新增 2、第二页新增 0）。Ali Hajimiri 顶会顶刊仅 18 篇且 2024 年为 0，加 container 定向 8 组复核，新增 0，召回闭合。其余 3 位精确匹配最晚出现在第 30–205 位、其后为零，未做补充。
- 过滤：container-title 归一为顶会顶刊规范名（ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI）；A-SSCC 优先于 ISSCC 通用模式、TVLSI 先于 VLSI、VLSI 认 "Symposium on VLSI Technology and Circuits / VLSI Circuits"，VLSI-DAT/VLSI-SoC 不计（沿批次 C 口径）。目标作者须 given 首词 + family 精确匹配（允许中间名缩写/省略，如 Gabriel M. Rebeiz）；排除 editorial/short-course/session overview/comments/综述邀请等非研究论文。
- 消歧：Gabriel Rebeiz 候选 61 篇中 UCSD 署名确证 44 篇、其余为已知 UCSD 合著圈；Ali Hajimiri Caltech 署名 13/18、其余为已知 Caltech 合著圈；Patrick Reynaert KU Leuven/MICAS 署名 24/34、其余为已知 KU Leuven 合著圈；Peter R. Kinget Columbia 署名 10/15、其余为已知 Columbia 合著圈；四位姓名区分度高，无同名存疑篇。Hao Min（闵昊）高同名风险，逐篇确证：入选 17 篇中 15 篇作者署名含 Fudan University（微电子学院/集成芯片与系统全国重点实验室/AUTO-ID Lab），另 2 篇（ISCAS 2021）无署名信息但与 Na Yan 合著（图内已知复旦合著圈）；姓名顺序变体 Min Hao 在全部已抓取结果中顶会顶刊命中 0 篇，未收。
- 查重对照集：`data/graph.json` papers 1,903 篇 + `data/papers_extra.csv` 629 篇 + `data/cache/metadata.jsonl` 2,003 行 seed_title/work.title/work.doi，归一化后既有 DOI 1,790 个、标题 2,174 条（标题归一含去 ISSCC session 编号前缀）。模糊查重 token 预筛 + difflib，阈值 0.90。
- topic 按标题关键词规则分类（ADC/DAC → PLL → power → sensor/reference → VCO/oscillator → wireline/optical → analog/mixed-signal → transceiver/RF 兜底，另 5 篇人工覆写：J-band TX-RX、光同步相控阵 ×2、Programmable Active Mirror、模拟匹配滤波雷达均归 transceiver/RF）。CSV 按年份降序、venue、标题排序。

## 限流与复核

- 逐 DOI 端点复核 `api.crossref.org/works/{doi}` 多次遇 429 硬停（首请求即 429；冷却 90 秒续跑得 16 篇再 429；冷却 240 秒、间隔 3.05 秒续跑至约 80 篇时运行环境重启，checkpoint 丢失）。重启后改用 Crossref DOI filter 分批复核（每批 25 个 DOI、批间隔 2.2 秒、共 6 批），逐篇核对标题/container 归一 venue/年份/作者顺序（作者按本批归一表对齐后比较）：**138/138 返回且全部一致，不一致 0、缺失 0**。检索查询阶段（主查询 5 + 补充 20）无 429。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**146 篇**。按学者（无跨学者合著重复）：Gabriel Rebeiz 61、Ali Hajimiri 18、Patrick Reynaert 34、Hao Min（闵昊） 18、Peter R. Kinget 15。
- 图内已有剔除：DOI 命中 1 篇（Hao Min JSSC 2023 双模 VCO PLL，见暂缓记录）；标题命中 0 篇。
- 非研究论文剔除：7 篇（editorial 2 + short course 1 + session overview 1 + comments 1 + 综述/邀请 2，明细见暂缓记录）。
- 模糊查重剔除（≥0.90 疑同题异版）：0 篇（≥0.85 亦为 0）。批次内近似题名 1 对（Reynaert ESSCIRC 2022 135GHz 发射/接收，相似度 0.901，为不同电路，均保留）。
- **入选 CSV：138 篇**，逐 DOI 复核 138/138 一致。批次内 DOI 无重复，与对照集 DOI/归一标题均无重叠。

## 分布

- venue：TMTT 37、JSSC 31、RFIC 27、ISCAS 13、TCAS-I 9、ISSCC 7、ESSCIRC 4、VLSI 3、TCAS-II 3、A-SSCC 2、TVLSI 1、CICC 1。
- 年份：2021 年 35、2022 年 19、2023 年 17、2024 年 24、2025 年 17、2026 年 26。
- topic：transceiver/RF 93、wireline/optical 12、VCO/oscillator 10、PLL 8、power 6、analog/mixed-signal 4、ADC/DAC 3、sensor/reference 2。
- Gabriel Rebeiz：59 篇（venue TMTT 31、RFIC 17、JSSC 11）。
- Ali Hajimiri：15 篇（venue JSSC 6、TMTT 3、VLSI 2、RFIC 2、TCAS-I 1、ISSCC 1）。
- Patrick Reynaert：33 篇（venue JSSC 9、RFIC 7、TCAS-I 4、ISSCC 4、ESSCIRC 4、TMTT 3、ISCAS 1、TCAS-II 1）。
- Hao Min（闵昊）：17 篇（venue ISCAS 11、TCAS-I 2、A-SSCC 2、TVLSI 1、TCAS-II 1）。
- Peter R. Kinget：14 篇（venue JSSC 5、ISSCC 2、TCAS-I 2、RFIC 1、CICC 1、ISCAS 1、VLSI 1、TCAS-II 1）。

## 作者名归一

共 77 处作者名归一（均有同组/图内节点证据，未猜测展开无证据缩写）：
- Gabriel M. Rebeiz → Gabriel Rebeiz（57 处，按任务 canonical 名对齐图内 stub 节点；图内另有 Gabriel M. Rebeiz 节点，合并时统一）
- Abdulrahman Alhamed → Abdulrahman A. Alhamed（8 处，Rebeiz 组内写法统一为全称形）
- Gokhan Gultepe → Gökhan Gültepe（6 处，图内节点同名，博士论文题名页拼写有据）
- Parham P. Khial → Parham Porsandeh Khial（3 处，图内节点同名，Caltech 学位记录有据）
- Mir Mahmud → Mir H. Mahmud（1 处，组内写法统一）；Carl D’heer → Carl D'heer（1 处，撇号统一）；C.-J.Richard Shi → C.-J. Richard Shi（1 处，图内节点同名且合著 Liangjian Lyu 对应）
- 未归一示例：Yu Lu（Hao Min 组）与图内 Yu-Sian Lu / Yu-Cheng Lu 给名不同，保持原样；Byung-Wook Min、Jong-Seong Park、Tian Huang 与图内近名者为不同人，保持原样。Peter R. Kinget 入选篇 Crossref 均为 Peter R. 写法，无需归一。

## 暂缓 / 剔除记录

- 图内已有：2023 JSSC「Analysis and Design of a Dual-Mode VCO With Inherent Mode Compensation Enabling a 7.9–14.3-GHz 85-fs-rms Jitter PLL」10.1109/jssc.2023.3242617（Hao Min，DOI 命中 graph）。
- 非研究论文：2021 TMTT「IMS 2020 Guest Editorial」10.1109/tmtt.2020.3044126（Rebeiz）；2025 TMTT「Editorial」10.1109/tmtt.2025.3572195（Rebeiz）；2026 ISSCC「Short Course: Emerging Optical Applications and Circuit Approaches」10.1109/isscc49663.2026.11626336（Hajimiri）；2021 ISSCC「Session 23 Overview: THz Circuits and Front-Ends」10.1109/isscc42613.2021.9365836（Reynaert）；2021 TCAS-I「Comments on "Architectural Evolution of Integrated M-Phase High-Q Bandpass Filters"」10.1109/tcsi.2020.3029795（Kinget）。
- 综述/邀请（暂缓，协调者口径若计入可恢复）：2023 CICC「Wireless Power Transfer at Distance」10.1109/cicc57935.2023.10121222（Hajimiri 单作者邀请报告）；2022 IEDM「Coherent Silicon Photonics for Imaging and Ranging」10.1109/iedm45625.2022.10019541（Hajimiri，IEDM 邀请综述）。
- 召回边界：Crossref `query.author` 为相关性检索而非作者全集；Hao Min 已用机构查 + container 定向 + 第二页三路补召回并闭合（第二页新增 0），Hajimiri container 定向新增 0；其余 3 位精确匹配在主查询前 205 位内闭合。个别无机构署名、合著亦不在已知集内的真论文仍可能漏召回。
- 2026 年论文按 Crossref published 年份计（含 JSSC early-access 后正式刊期与 2026 年 ISSCC/CICC/VLSI/RFIC/ISCAS 会议），与图内 recent 口径（2021–2026）一致。

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 标题 | DOI | 复核 |
|---|---|---|---|---|
| 2026 | ISCAS | A Charge-Recovery Half-Bridge Gate Driver With Discrete Feedback Timing Control Achieving Over 70% Power Reduction | [10.1109/iscas66217.2026.11562736](https://doi.org/10.1109/iscas66217.2026.11562736) | ✓ |
| 2026 | ISCAS | A Low-IF GFSK Demodulator Achieving 0.1% BER under ±450 kHz Frequency Offset via Dynamic Fractional Delay Calibration | [10.1109/iscas66217.2026.11562359](https://doi.org/10.1109/iscas66217.2026.11562359) | ✓ |
| 2026 | ISCAS | An Injection-Locked Eight Phase Clock Generator with Edge Replacement and Injection Error Calibration Achieving -253.7dB FOM Jitter-N | [10.1109/iscas66217.2026.11562642](https://doi.org/10.1109/iscas66217.2026.11562642) | ✓ |
| 2026 | JSSC | A 124–161 GHz Active Vector Modulator for 6G Applications Utilizing a Dual Current Steering With Low RMS Phase and Gain Errors | [10.1109/jssc.2025.3624141](https://doi.org/10.1109/jssc.2025.3624141) | ✓ |
| 2026 | JSSC | A 2.5–25-GHz 10:1 Bandwidth Eight-Channel Rx Beamformer Chip Based on Quad-Pole I/Q Network for Ultra-Wideband Systems | [10.1109/jssc.2025.3601157](https://doi.org/10.1109/jssc.2025.3601157) | ✓ |
| 2026 | JSSC | A 240-/255-GHz High-Efficiency Fundamental Differential Oscillator Based on Ring Oscillator Theory in 22-nm FDSOI | [10.1109/jssc.2025.3603485](https://doi.org/10.1109/jssc.2025.3603485) | ✓ |
| 2026 | JSSC | A 34 Gb/s 5 m DSP-Free PMF Active Cable in 22 nm FDSOI CMOS | [10.1109/jssc.2026.3687479](https://doi.org/10.1109/jssc.2026.3687479) | ✓ |
| 2026 | JSSC | A 6.3--18.4 GHz I/Q Receiver With RF and LO Path Reconfigurability for 6G FR3 Applications in 22-nm FD-SOI | [10.1109/jssc.2026.3698025](https://doi.org/10.1109/jssc.2026.3698025) | ✓ |
| 2026 | JSSC | A 6.5-pJ/Step Reconfigurable Readout IC With Duty-Cycled Resistor and Switched Capacitor for High Linearity RC-to-Digital Converter | [10.1109/jssc.2026.3677360](https://doi.org/10.1109/jssc.2026.3677360) | ✓ |
| 2026 | JSSC | A K-Band Frequency Tripler With >40-dBc Fundamental Rejection and 32% Fractional Bandwidth Using Triple-Push Topology in 22-nm CMOS FDSOI | [10.1109/jssc.2026.3738035](https://doi.org/10.1109/jssc.2026.3738035) | ✓ |
| 2026 | JSSC | A Multi-Band 5.3–18 GHz LNA for FR3 Bands Using Hybrid Switching With Sub-2 dB NF in FDSOI | [10.1109/jssc.2025.3568823](https://doi.org/10.1109/jssc.2025.3568823) | ✓ |
| 2026 | JSSC | Design and Implementation of 280-GHz Non-Coherent ASK TX–RX Chipsets in 16-nm FinFET CMOS | [10.1109/jssc.2025.3603394](https://doi.org/10.1109/jssc.2025.3603394) | ✓ |
| 2026 | JSSC | Monolithic Optical Clock Distribution in Bulk CMOS | [10.1109/jssc.2026.3750853](https://doi.org/10.1109/jssc.2026.3750853) | ✓ |
| 2026 | RFIC | A 91-125 GHz 6-Bit RF Beamforming Receive Channel Using a Dual Current-Steering Phase Shifter with a Digitized Transistor Core and Tunable Gate Bias in 22-Nm FD-SOI | [10.1109/rfic70222.2026.11602244](https://doi.org/10.1109/rfic70222.2026.11602244) | ✓ |
| 2026 | RFIC | A Compact 125-150-GHz Power Amplifier in 90-nm SiGe 9HP+ BiCMOS with 34-dB Gain for Phased-Array Transmitters | [10.1109/rfic70222.2026.11602350](https://doi.org/10.1109/rfic70222.2026.11602350) | ✓ |
| 2026 | RFIC | D-Band Variable-Gain Balanced Power Amplifier with 36% FBW, 18.2 dBm PSAT and Reconfigurable Adaptive Bias in 22-nm FD-SOI | [10.1109/rfic70222.2026.11602263](https://doi.org/10.1109/rfic70222.2026.11602263) | ✓ |
| 2026 | RFIC | INFINITY: A 245-310 GHz InP-FinFET CMOS Co-packaged Sliding-IF Transmitter with On-Chip Resonant Cavity Antenna | [10.1109/rfic70222.2026.11602269](https://doi.org/10.1109/rfic70222.2026.11602269) | ✓ |
| 2026 | RFIC | Low Cost Wideband Continuous-Time Linear Equalizers (CTLE) based on SiGe BiCMOS Phase Change Material (PCM) Switches | [10.1109/rfic70222.2026.11602212](https://doi.org/10.1109/rfic70222.2026.11602212) | ✓ |
| 2026 | TMTT | 2-D Flexible Phased Array Shape Reconstruction | [10.1109/tmtt.2025.3649052](https://doi.org/10.1109/tmtt.2025.3649052) | ✓ |
| 2026 | TMTT | 6.5–20-GHz Reconfigurable Phased-Array Receive Beamformer Utilizing Switchable Networks for 6G Applications | [10.1109/tmtt.2026.3667850](https://doi.org/10.1109/tmtt.2026.3667850) | ✓ |
| 2026 | TMTT | A 120-Gbaud 4- V ppd Differential Linear Driver for MZM-Based Tb/s Optical Transmitters | [10.1109/tmtt.2026.3738614](https://doi.org/10.1109/tmtt.2026.3738614) | ✓ |
| 2026 | TMTT | An 8--25 GHz High-Linearity I/Q Harmonic-Rejection Mixer Utilizing a Six-Way Unequal-Split Wilkinson Divider in 16-nm FinFET | [10.1109/tmtt.2026.3718934](https://doi.org/10.1109/tmtt.2026.3718934) | ✓ |
| 2026 | TMTT | An 8-Channel 3–28 GHz High-Linearity Phased-Array Receive Beamformer With Gain Compensation for 6G FR3 Systems | [10.1109/tmtt.2025.3622668](https://doi.org/10.1109/tmtt.2025.3622668) | ✓ |
| 2026 | TMTT | Design and Implementation of a D-Band Guanella Transformer-Based Stacked Doherty Power Amplifier in 250-nm InP DHBT | [10.1109/tmtt.2026.3673014](https://doi.org/10.1109/tmtt.2026.3673014) | ✓ |
| 2026 | TVLSI | A Crosstalk Suppressed Reconfigurable Fully Passive Multichannel Noise-Shaping SAR ADC | [10.1109/tvlsi.2025.3627560](https://doi.org/10.1109/tvlsi.2025.3627560) | ✓ |
| 2026 | VLSI | A Monolithic Optical IQ Coherent Receiver in Unmodified Bulk CMOS | [10.1109/vlsitechnologyandcir65830.2026.11577598](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577598) | ✓ |
| 2025 | ISCAS | A 0.8V 8b-ENOB 80kS/s-20MS/s Passive Noise-Shaping SAR ADC For Ultra Low-Power Receivers | [10.1109/iscas56072.2025.11044068](https://doi.org/10.1109/iscas56072.2025.11044068) | ✓ |
| 2025 | ISCAS | An Ultra-Low Power 915 MHz LO with Adaptive Frequency Calibration for IoT Wake-Up Receivers | [10.1109/iscas56072.2025.11043340](https://doi.org/10.1109/iscas56072.2025.11043340) | ✓ |
| 2025 | ISCAS | Carrier-Auxiliary IF Feedback Crystal-Less LO Generator and Approximate Low-If Receiver Architecture for Energy-Efficient Radio | [10.1109/iscas56072.2025.11043534](https://doi.org/10.1109/iscas56072.2025.11043534) | ✓ |
| 2025 | ISCAS | Low-power StrongARM Comparator Exploration for Sub-3nm Technology Node | [10.1109/iscas56072.2025.11043211](https://doi.org/10.1109/iscas56072.2025.11043211) | ✓ |
| 2025 | JSSC | A 7–20 GHz Ultra-High-Linearity Passive Mixer in 45 nm CMOS SOI | [10.1109/jssc.2024.3513974](https://doi.org/10.1109/jssc.2024.3513974) | ✓ |
| 2025 | JSSC | Flip-Chip Aperture Coupled D-Band Active Radiator Tiles in 22-nm CMOS FDSOI | [10.1109/jssc.2024.3485062](https://doi.org/10.1109/jssc.2024.3485062) | ✓ |
| 2025 | RFIC | A Compact 25–32 GHz Frequency Doubler with up to 32% Efficiency and >39 dBc Harmonic Rejection in 22nm FDSOI | [10.1109/rfic61188.2025.11082798](https://doi.org/10.1109/rfic61188.2025.11082798) | ✓ |
| 2025 | RFIC | A Compact, 17.8TOPS/W, 2Gbps Programmable Analog Matched Filter and Coherent Accumulator for 79GHz PMCW Radar | [10.1109/rfic61188.2025.11082820](https://doi.org/10.1109/rfic61188.2025.11082820) | ✓ |
| 2025 | RFIC | A D-band Guanella Transformer Based Stacked Doherty Power Amplifier with Adaptive Bias Network in 250-nm InP DHBT | [10.1109/rfic61188.2025.11082824](https://doi.org/10.1109/rfic61188.2025.11082824) | ✓ |
| 2025 | TCAS-I | A -31 dBm Sensitivity High-Efficiency RF Energy Harvesting System With Burst Charging Mode for IoT Applications | [10.1109/tcsi.2025.3528374](https://doi.org/10.1109/tcsi.2025.3528374) | ✓ |
| 2025 | TCAS-I | Design and Analysis of a 28 GHz Bandwidth DC Coupled Active Balun With Phase-Amplitude Compensation in 40-nm CMOS | [10.1109/tcsi.2025.3552956](https://doi.org/10.1109/tcsi.2025.3552956) | ✓ |
| 2025 | TCAS-I | Phase Noise and Dynamic Range in Radar Arrays | [10.1109/tcsi.2025.3526365](https://doi.org/10.1109/tcsi.2025.3526365) | ✓ |
| 2025 | TMTT | A 15–50-GHz Adaptive Beamforming Phased-Array-Fed Lens | [10.1109/tmtt.2025.3584275](https://doi.org/10.1109/tmtt.2025.3584275) | ✓ |
| 2025 | TMTT | A Wideband 131–173-GHz Five Frequency-Channel 2 × 40-Gb/s Dual-Receiver for Point-to-Point Communication Systems in RFSOI | [10.1109/tmtt.2024.3514691](https://doi.org/10.1109/tmtt.2024.3514691) | ✓ |
| 2025 | TMTT | An Eight-Channel 15–55 GHz Dual-Beam Receive Phased-Array Beamformer IC With 2.9–4.2 dB NF for Multiband 5G Operation | [10.1109/tmtt.2024.3421642](https://doi.org/10.1109/tmtt.2024.3421642) | ✓ |
| 2025 | TMTT | Common-Mode Behavior Optimization for a D-Band Class-AB Power Amplifier Achieving 32 Gb/s in 22-nm CMOS FD-SOI | [10.1109/tmtt.2025.3533900](https://doi.org/10.1109/tmtt.2025.3533900) | ✓ |
| 2025 | VLSI | Monolithic Optical Clock Distribution in Bulk CMOS Using I-Beam Waveguides | [10.23919/vlsitechnologyandcir65189.2025.11074804](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074804) | ✓ |
| 2024 | A-SSCC | A 0.28V 80.9μW Transformer-Based DCO with 80kHz 1/f3 corner and 192.6dBc/Hz FoM | [10.1109/a-sscc60305.2024.10849209](https://doi.org/10.1109/a-sscc60305.2024.10849209) | ✓ |
| 2024 | CICC | A Beamforming Receiver Using a Time-Modulated LO-Path Vector Modulator Achieving Amplitude and Phase Control with 0.2 dB RMS Gain Error and 1.4 Degree RMS Phase Error | [10.1109/cicc60959.2024.10529025](https://doi.org/10.1109/cicc60959.2024.10529025) | ✓ |
| 2024 | ISCAS | A 91 dB SNDR Calibration-Free Fully-Passive Noise-Shaping SAR ADC with Mismatch Error Shaping | [10.1109/iscas58744.2024.10557948](https://doi.org/10.1109/iscas58744.2024.10557948) | ✓ |
| 2024 | ISCAS | A Digital Pre-Distortion Technique for High-Linearity, Low-Power, Compact, Phase Interpolators | [10.1109/iscas58744.2024.10557886](https://doi.org/10.1109/iscas58744.2024.10557886) | ✓ |
| 2024 | ISCAS | Backscatter Sensing with Single-tag Path Variation Cancelling | [10.1109/iscas58744.2024.10558528](https://doi.org/10.1109/iscas58744.2024.10558528) | ✓ |
| 2024 | ISCAS | Integrated Cold-Start of a Boost Converter at 54mV Using a Two-Stage Capacitive Voltage Multiplier | [10.1109/iscas58744.2024.10558696](https://doi.org/10.1109/iscas58744.2024.10558696) | ✓ |
| 2024 | JSSC | A Fully Integrated 135-GHz Direct-Digital 16-QAM Wireless and Dielectric Waveguide Link in 28-nm CMOS | [10.1109/jssc.2023.3311673](https://doi.org/10.1109/jssc.2023.3311673) | ✓ |
| 2024 | JSSC | Design of a Noncoherent 100-Gb/s 3-m Dual-Band PAM-4 Dielectric Waveguide Link in 28-nm CMOS | [10.1109/jssc.2024.3355210](https://doi.org/10.1109/jssc.2024.3355210) | ✓ |
| 2024 | RFIC | A 10:1 Bandwidth 2.5-25 GHz Multi-Standard High-Linearity 6-bit Phased-Array Receiver Front-End with Quad-Pole I/Q Network and 2.7° RMS Phase Error | [10.1109/rfic61187.2024.10600019](https://doi.org/10.1109/rfic61187.2024.10600019) | ✓ |
| 2024 | RFIC | A 26.5-35 GHz High Linearity VGA with an RMS Phase Error of 0.9°-2.8° Utilizing a Novel Hybrid Coupling Technique in 45RFSOI | [10.1109/rfic61187.2024.10600017](https://doi.org/10.1109/rfic61187.2024.10600017) | ✓ |
| 2024 | RFIC | A 2x40 Gb/s Ultra-Wideband 131-173 GHz Dual Receiver for Point-to-Point Communication Systems with NF of 5.7 dB in RFSOI | [10.1109/rfic61187.2024.10599976](https://doi.org/10.1109/rfic61187.2024.10599976) | ✓ |
| 2024 | RFIC | A Compact Ultra-High-Linearity 7-to-20 GHz Passive Mixer Achieving up to 37 dBm IIP3 and 25.1 dBm IP1dB in 45nm CMOS SOI | [10.1109/rfic61187.2024.10599963](https://doi.org/10.1109/rfic61187.2024.10599963) | ✓ |
| 2024 | RFIC | A D-Band Power Amplifier with Optimized Common-Mode Behaviour Achieving 32Gb/s in 22-nm FD-SOI | [10.1109/rfic61187.2024.10600038](https://doi.org/10.1109/rfic61187.2024.10600038) | ✓ |
| 2024 | RFIC | A D-Band Scalable 128-Channel Dual-Polarized Receive Phased-Array with On-Chip Down Converters for 2×2 MIMO Achieving 2×42 Gbps | [10.1109/rfic61187.2024.10599959](https://doi.org/10.1109/rfic61187.2024.10599959) | ✓ |
| 2024 | RFIC | Non-Coherent TX-RX Chipsets for J-band Communication in 16-nm FinFET CMOS | [10.1109/rfic61187.2024.10599983](https://doi.org/10.1109/rfic61187.2024.10599983) | ✓ |
| 2024 | RFIC | Transimpedance Amplifiers with 95 GHz Transimpedance Bandwidth and 1.5% THD for 800G Coherent Optical Communications | [10.1109/rfic61187.2024.10599966](https://doi.org/10.1109/rfic61187.2024.10599966) | ✓ |
| 2024 | TCAS-I | Analysis and Design of a Sub-Sampling PLL of Low Phase Noise and Low Reference Spur | [10.1109/tcsi.2024.3380600](https://doi.org/10.1109/tcsi.2024.3380600) | ✓ |
| 2024 | TCAS-II | Co-Design of an Auxiliary Self-Bias Module and a CMOS Rectifier for RF Energy Harvesting | [10.1109/tcsii.2023.3318410](https://doi.org/10.1109/tcsii.2023.3318410) | ✓ |
| 2024 | TMTT | 140-GHz 2-D Scalable On-Grid 8⨉ 8-Element Transmit–Receive Phased Arrays With Up/Down Converters Demonstrating a 5.2-m Link at 16 Gbps | [10.1109/tmtt.2023.3346407](https://doi.org/10.1109/tmtt.2023.3346407) | ✓ |
| 2024 | TMTT | A 16-Channel 3.1–25.5-GHz Phased-Array Receive Beamformer IC With Two Simultaneous Beams and 2.0–2.4-dB NF for C / X / Ku / Ka -Band SATCOM | [10.1109/tmtt.2024.3349518](https://doi.org/10.1109/tmtt.2024.3349518) | ✓ |
| 2024 | TMTT | A 23–46-GHz Fully Planar 8 × 8 Multistandard 5G Phased Array With OFDM 400-MHz 64-QAM Waveforms at 40–44-dBm EIRP | [10.1109/tmtt.2024.3397950](https://doi.org/10.1109/tmtt.2024.3397950) | ✓ |
| 2024 | TMTT | An 8–30 GHz High-Linearity Harmonic-Rejection Mixer in 45 nm CMOS SOI | [10.1109/tmtt.2023.3327884](https://doi.org/10.1109/tmtt.2023.3327884) | ✓ |
| 2024 | TMTT | Thinned Randomized 27–29 GHz TX and RX Arrays With Low Sidelobe Levels for Radars and 5G Communications | [10.1109/tmtt.2023.3311926](https://doi.org/10.1109/tmtt.2023.3311926) | ✓ |
| 2024 | TMTT | Thinned Spiral and Diffused-Configuration Ka-Band SATCOM Phased Arrays With ±60° Beam Scanning | [10.1109/tmtt.2023.3336242](https://doi.org/10.1109/tmtt.2023.3336242) | ✓ |
| 2023 | A-SSCC | MSN: Battery-Less Multiple Subcarrier Multiple Access Sensor Node with Full-Duplex Backscatter Concurrent Data Streaming | [10.1109/a-sscc58667.2023.10347996](https://doi.org/10.1109/a-sscc58667.2023.10347996) | ✓ |
| 2023 | ISSCC | 13.5 Subtractive Photonic Waveguide-Coupled Photodetectors in 180nm Bulk CMOS | [10.1109/isscc42615.2023.10067724](https://doi.org/10.1109/isscc42615.2023.10067724) | ✓ |
| 2023 | ISSCC | 18.4 A $4\times 4$ 607GHz Harmonic Injection-Locked Receiver Array Achieving $4.4\text{pW}/\surd\text{Hz}$ NEP in 28nm CMOS | [10.1109/isscc42615.2023.10067847](https://doi.org/10.1109/isscc42615.2023.10067847) | ✓ |
| 2023 | JSSC | A 28-GHz, Multi-Beam, Decentralized Relay Array | [10.1109/jssc.2023.3251898](https://doi.org/10.1109/jssc.2023.3251898) | ✓ |
| 2023 | JSSC | A Very High Linearity Twin Phase Interpolator With a Low-Noise and Wideband Delta Quadrature DLL for High-Speed Data Link Clocking | [10.1109/jssc.2022.3197061](https://doi.org/10.1109/jssc.2022.3197061) | ✓ |
| 2023 | JSSC | Subtractive Photonics in Bulk CMOS | [10.1109/jssc.2023.3308915](https://doi.org/10.1109/jssc.2023.3308915) | ✓ |
| 2023 | JSSC | Ultra-Low-Power and Compact-Area Analog Audio Feature Extraction Based on Time-Mode Analog Filterbank Interpolation and Time-Mode Analog Rectification | [10.1109/jssc.2022.3227246](https://doi.org/10.1109/jssc.2022.3227246) | ✓ |
| 2023 | RFIC | A 100-Gb/s 3-m Dual-Band PAM-4 Dielectric Waveguide Link with 1.9 pJ/bit/m Efficiency in 28-nm CMOS | [10.1109/rfic54547.2023.10186190](https://doi.org/10.1109/rfic54547.2023.10186190) | ✓ |
| 2023 | RFIC | A 140 GHz Scalable On-Grid 8×8-Element Transmit-Receive Phased-Array with Up/Down Converters and 64QAM/24 Gbps Data Rates | [10.1109/rfic54547.2023.10186155](https://doi.org/10.1109/rfic54547.2023.10186155) | ✓ |
| 2023 | RFIC | A D-band 20.4 dBm OP1dB Transformer-Based Power Amplifier With 23.6% PAE In A 250-nm InP HBT Technology | [10.1109/rfic54547.2023.10186140](https://doi.org/10.1109/rfic54547.2023.10186140) | ✓ |
| 2023 | RFIC | A Quad-Band RX Phased-Array Receive Beamformer with Two Simultaneous Beams, Polarization Diversity, and 2.1–2.3 dB NF for C/X/Ku/Ka-Band SATCOM | [10.1109/rfic54547.2023.10186157](https://doi.org/10.1109/rfic54547.2023.10186157) | ✓ |
| 2023 | TCAS-II | A 39-GHz High Image-Rejection Up-Conversion Mixer in 65-nm CMOS for 5G Communication | [10.1109/tcsii.2022.3177240](https://doi.org/10.1109/tcsii.2022.3177240) | ✓ |
| 2023 | TMTT | 64-Element 16–52-GHz Transmit and Receive Phased Arrays for Multiband 5G-NR FR2 Operation | [10.1109/tmtt.2022.3200415](https://doi.org/10.1109/tmtt.2022.3200415) | ✓ |
| 2023 | TMTT | A 28-GHz Low Phase Noise Class-C Transformer VCO With 187-dBc/Hz FoM in 90-nm SiGe BiCMOS | [10.1109/tmtt.2023.3259523](https://doi.org/10.1109/tmtt.2023.3259523) | ✓ |
| 2023 | TMTT | An 8-Channel 5–33-GHz Transmit Phased Array Beamforming IC With 10.8–14.7-dBm Psat for C -, X -, Ku -, and Ka -Band SATCOM | [10.1109/tmtt.2022.3226441](https://doi.org/10.1109/tmtt.2022.3226441) | ✓ |
| 2023 | TMTT | An 8-Element 5G Multistandard 28-/39-GHz Dual-Band, Dual-Polarized Phased Array for Compact Systems | [10.1109/tmtt.2023.3253553](https://doi.org/10.1109/tmtt.2023.3253553) | ✓ |
| 2023 | TMTT | Dual-Band 28- and 39-GHz Phased Arrays for Multistandard 5G Applications | [10.1109/tmtt.2022.3220272](https://doi.org/10.1109/tmtt.2022.3220272) | ✓ |
| 2022 | ESSCIRC | A 135 GHz 24 Gb/s Direct-Digital Demodulation 16-QAM Receiver in 28 nm CMOS | [10.1109/esscirc55480.2022.9911340](https://doi.org/10.1109/esscirc55480.2022.9911340) | ✓ |
| 2022 | ESSCIRC | A 135 GHz 32 Gb/s Direct-Digital Modulation 16-QAM Transmitter in 28 nm CMOS | [10.1109/esscirc55480.2022.9911352](https://doi.org/10.1109/esscirc55480.2022.9911352) | ✓ |
| 2022 | ESSCIRC | A D-Band mm-wave spectroscopy TX and RX in 28 nm CMOS with 15.6 dBm EIRP and 17.1 dB NF with integrated antennas | [10.1109/esscirc55480.2022.9911224](https://doi.org/10.1109/esscirc55480.2022.9911224) | ✓ |
| 2022 | ISSCC | A 65nm CMOS, 3.5-to-11GHz, Less-Than-1.45LSB-INLpp, 7b Twin Phase Interpolator with a Wideband, Low-Noise Delta Quadrature Delay-Locked Loop for High-Speed Data Links | [10.1109/isscc42614.2022.9731649](https://doi.org/10.1109/isscc42614.2022.9731649) | ✓ |
| 2022 | JSSC | A Multi-Band 16–52-GHz Transmit Phased Array Employing 4 × 1 Beamforming IC With 14–15.4-dBm P sat for 5G NR FR2 Operation | [10.1109/jssc.2021.3134325](https://doi.org/10.1109/jssc.2021.3134325) | ✓ |
| 2022 | JSSC | An Eight-Element 136–147 GHz Wafer-Scale Phased-Array Transmitter With 32 dBm Peak EIRP and >16 Gbps 16QAM and 64QAM Operation | [10.1109/jssc.2022.3148385](https://doi.org/10.1109/jssc.2022.3148385) | ✓ |
| 2022 | JSSC | An Eight-Element 140-GHz Wafer-Scale IF Beamforming Phased-Array Receiver With 64-QAM Operation in CMOS RFSOI | [10.1109/jssc.2021.3102876](https://doi.org/10.1109/jssc.2021.3102876) | ✓ |
| 2022 | JSSC | High Efficiency D -Band Multiway Power Combined Amplifiers With 17.5–19-dBm Psat and 14.2–12.1% Peak PAE in 45-nm CMOS RFSOI | [10.1109/jssc.2022.3145394](https://doi.org/10.1109/jssc.2022.3145394) | ✓ |
| 2022 | JSSC | Multi-Phase Clock Generation for Phase Interpolation With a Multi-Phase, Injection-Locked Ring Oscillator and a Quadrature DLL | [10.1109/jssc.2021.3124486](https://doi.org/10.1109/jssc.2021.3124486) | ✓ |
| 2022 | JSSC | Optically Synchronized Phased Arrays in CMOS | [10.1109/jssc.2021.3136787](https://doi.org/10.1109/jssc.2021.3136787) | ✓ |
| 2022 | RFIC | A 8–30 GHz Passive Harmonic Rejection Mixer with 8 GHz Instantaneous IF Bandwidth in 45RFSOI | [10.1109/rfic54546.2022.9863130](https://doi.org/10.1109/rfic54546.2022.9863130) | ✓ |
| 2022 | RFIC | Multi-beam, Scalable 28 GHz Relay Array with Frequency and Spatial Division Multiple Access Using Passive, High-Order N-Path Filters | [10.1109/rfic54546.2022.9863113](https://doi.org/10.1109/rfic54546.2022.9863113) | ✓ |
| 2022 | TCAS-I | Analysis and Design of Fourth Harmonic Boosting Technique for THz Signal Generation | [10.1109/tcsi.2022.3155477](https://doi.org/10.1109/tcsi.2022.3155477) | ✓ |
| 2022 | TCAS-I | Analysis and Implementation of Harmonic Injection Locking in Cross-Coupled Oscillators Exploiting Inter-Harmonic Translations | [10.1109/tcsi.2022.3174402](https://doi.org/10.1109/tcsi.2022.3174402) | ✓ |
| 2022 | TCAS-I | Analysis of Injection-Locked Ring Oscillators for Quadrature Clock Generation in Wireline or Optical Transceivers | [10.1109/tcsi.2022.3175111](https://doi.org/10.1109/tcsi.2022.3175111) | ✓ |
| 2022 | TMTT | A 17.7–20.2-GHz 1024-Element K-Band SATCOM Phased-Array Receiver With 8.1-dB/K G/T, ±70° Beam Scanning, and High Transmit Isolation | [10.1109/tmtt.2022.3142275](https://doi.org/10.1109/tmtt.2022.3142275) | ✓ |
| 2022 | TMTT | A 27–31-GHz 1024-Element Ka -Band SATCOM Phased-Array Transmitter With 49.5-dBW Peak EIRP, 1-dB AR, and ±70° Beam Scanning | [10.1109/tmtt.2021.3139911](https://doi.org/10.1109/tmtt.2021.3139911) | ✓ |
| 2022 | TMTT | A Multiband/Multistandard 15–57 GHz Receive Phased-Array Module Based on 4 × 1 Beamformer IC and Supporting 5G NR FR2 Operation | [10.1109/tmtt.2021.3136256](https://doi.org/10.1109/tmtt.2021.3136256) | ✓ |
| 2022 | VLSI | A 31-Feature, 80nW, 0.53mm2 Audio Analog Feature Extractor based on Time-Mode Analog Filterbank Interpolation and Time-Mode Analog Rectification | [10.1109/vlsitechnologyandcir46769.2022.9830455](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830455) | ✓ |
| 2021 | ESSCIRC | A PAM4 Dielectric Waveguide Link in 28 nm CMOS | [10.1109/esscirc53450.2021.9567741](https://doi.org/10.1109/esscirc53450.2021.9567741) | ✓ |
| 2021 | ISCAS | A Self-Bias Rectifier with 27.6% PCE at -30dBm for RF Energy Harvesting | [10.1109/iscas51556.2021.9401611](https://doi.org/10.1109/iscas51556.2021.9401611) | ✓ |
| 2021 | ISCAS | A Two-Way Power-Combining 60GHz CMOS Power Amplifier with 22.0% PAE and 19.4dBm Psat in 65nm Bulk CMOS | [10.1109/iscas51556.2021.9401191](https://doi.org/10.1109/iscas51556.2021.9401191) | ✓ |
| 2021 | ISSCC | 11.4 A High-Accuracy Multi-Phase Injection-Locked 8-Phase 7GHz Clock Generator in 65nm with 7b Phase Interpolators for High-Speed Data Links | [10.1109/isscc42613.2021.9365800](https://doi.org/10.1109/isscc42613.2021.9365800) | ✓ |
| 2021 | ISSCC | 22.3 A 0.42THz Coherent TX-RX System Achieving 10dBm EIRP and 27dB NF in 40nm CMOS for Phase-Contrast Imaging | [10.1109/isscc42613.2021.9365813](https://doi.org/10.1109/isscc42613.2021.9365813) | ✓ |
| 2021 | ISSCC | 23.3 A 605GHz 0.84mW Harmonic Injection-Locked Receiver Achieving 2.3pW/√Hz NEP in 28nm CMOS | [10.1109/isscc42613.2021.9366049](https://doi.org/10.1109/isscc42613.2021.9366049) | ✓ |
| 2021 | ISSCC | 26.2 A Doherty-Like Load-Modulated Balanced Power Amplifier Achieving 15.5dBm Average Pout and 20% Average PAE at a Data Rate of 18Gb/s in 28nm CMOS | [10.1109/isscc42613.2021.9365966](https://doi.org/10.1109/isscc42613.2021.9365966) | ✓ |
| 2021 | JSSC | A 420-GHz Sub-5-μm Range Resolution TX–RX Phase Imaging System in 40-nm CMOS Technology | [10.1109/jssc.2021.3111152](https://doi.org/10.1109/jssc.2021.3111152) | ✓ |
| 2021 | JSSC | A 670-GHz 4 × 2 Oscillator–Radiator Array Achieving 7.4-dBm EIRP in 40-nm CMOS | [10.1109/jssc.2021.3093365](https://doi.org/10.1109/jssc.2021.3093365) | ✓ |
| 2021 | JSSC | A Ka-Band Doherty-Like LMBA for High-Speed Wireless Communication in 28-nm CMOS | [10.1109/jssc.2021.3110168](https://doi.org/10.1109/jssc.2021.3110168) | ✓ |
| 2021 | JSSC | A Multi-Branch Receiver With Modulated Mixer Clocks for Concurrent Dual-Carrier Reception and Rapid Compressive-Sampling Spectrum Scanning | [10.1109/jssc.2020.3014063](https://doi.org/10.1109/jssc.2020.3014063) | ✓ |
| 2021 | JSSC | Dynamic Focusing of Large Arrays for Wireless Power Transfer and Beyond | [10.1109/jssc.2020.3036895](https://doi.org/10.1109/jssc.2020.3036895) | ✓ |
| 2021 | JSSC | Octave-Tuning Dual-Core Folded VCO Leveraging a Triple-Mode Switch-Less Tertiary Magnetic Loop | [10.1109/jssc.2021.3059442](https://doi.org/10.1109/jssc.2021.3059442) | ✓ |
| 2021 | JSSC | Robust, Efficient Distributed Power Amplifier Achieving 96 Gbit/s With 10 dBm Average Output Power and 3.7% PAE in 22-nm FD-SOI | [10.1109/jssc.2020.3020229](https://doi.org/10.1109/jssc.2020.3020229) | ✓ |
| 2021 | RFIC | A 10–110 GHz LNA with 19-25.5 dB Gain and 4.8-5.3 dB NF for Ultra-Wideband Applications in 90nm SiGe HBT Technology | [10.1109/rfic51843.2021.9490504](https://doi.org/10.1109/rfic51843.2021.9490504) | ✓ |
| 2021 | RFIC | A 130-151 GHz 8-Way Power Amplifier with 16.8-17.5 dBm Psat and 11.7-13.4% PAE Using CMOS 45nm RFSOI | [10.1109/rfic51843.2021.9490507](https://doi.org/10.1109/rfic51843.2021.9490507) | ✓ |
| 2021 | RFIC | A 2-Channel 136-156 GHz Dual Down-Conversion I/Q Receiver with 30 dB Gain and 9.5 dB NF Using CMOS 22nm FDSOI | [10.1109/rfic51843.2021.9490408](https://doi.org/10.1109/rfic51843.2021.9490408) | ✓ |
| 2021 | RFIC | A 28 GHz Optically Synchronized CMOS Phased Array with an Integrated Photodetector | [10.1109/rfic51843.2021.9490452](https://doi.org/10.1109/rfic51843.2021.9490452) | ✓ |
| 2021 | RFIC | A Global Multi-Standard/Multi-Band 17.1-52.4 GHz Tx Phased Array Beamformer with 14.8 dBm OP1dB Supporting 5G NR FR2 Bands with Multi-Gb/s 64-QAM for Massive MIMO Arrays | [10.1109/rfic51843.2021.9490458](https://doi.org/10.1109/rfic51843.2021.9490458) | ✓ |
| 2021 | TCAS-I | Analysis and Design of Lossy Capacitive Over-Neutralization Technique for Amplifiers Operating Near f MAX | [10.1109/tcsi.2021.3060662](https://doi.org/10.1109/tcsi.2021.3060662) | ✓ |
| 2021 | TCAS-I | Double-Conversion, Noise-Cancelling Receivers Using Modulated LNTAs and Double-Layer Passive Mixers for Concurrent Signal Reception With Tuned RF Interface | [10.1109/tcsi.2021.3086708](https://doi.org/10.1109/tcsi.2021.3086708) | ✓ |
| 2021 | TCAS-II | Auxiliary Feed-Forward Noise Cancellation Techniques for a Generic Type-II Ring Oscillator Phase Locked Loop | [10.1109/tcsii.2021.3066923](https://doi.org/10.1109/tcsii.2021.3066923) | ✓ |
| 2021 | TMTT | A 1024-Element Ku-Band SATCOM Dual-Polarized Receiver With >10-dB/K G/T and Embedded Transmit Rejection Filter | [10.1109/tmtt.2021.3073321](https://doi.org/10.1109/tmtt.2021.3073321) | ✓ |
| 2021 | TMTT | A 1024-Element Ku-Band SATCOM Phased-Array Transmitter With 45-dBW Single-Polarization EIRP | [10.1109/tmtt.2021.3075678](https://doi.org/10.1109/tmtt.2021.3075678) | ✓ |
| 2021 | TMTT | A 20–42-GHz IQ Receiver in 22-nm CMOS FD-SOI With 2.7–4.2-dB NF and −25-dBm IP1dB for Wideband 5G Systems | [10.1109/tmtt.2021.3095944](https://doi.org/10.1109/tmtt.2021.3095944) | ✓ |
| 2021 | TMTT | A 256-Element Dual-Beam Polarization-Agile SATCOM Ku -Band Phased-Array With 5-dB/K G/T | [10.1109/tmtt.2021.3097075](https://doi.org/10.1109/tmtt.2021.3097075) | ✓ |
| 2021 | TMTT | A 256-Element Ku-Band Polarization Agile SATCOM Receive Phased Array With Wide-Angle Scanning and High Polarization Purity | [10.1109/tmtt.2021.3056439](https://doi.org/10.1109/tmtt.2021.3056439) | ✓ |
| 2021 | TMTT | A 256-Element Ku-Band Polarization Agile SATCOM Transmit Phased Array With Wide-Scan Angles, Low Cross Polarization, Deep Nulls, and 36.5-dBW EIRP per Polarization | [10.1109/tmtt.2021.3053293](https://doi.org/10.1109/tmtt.2021.3053293) | ✓ |
| 2021 | TMTT | A 28-GHz Full-Duplex Phased Array Front-End Using Two Cross-Polarized Arrays and a Canceller | [10.1109/tmtt.2020.3039782](https://doi.org/10.1109/tmtt.2020.3039782) | ✓ |
| 2021 | TMTT | A 57.5–65.5 GHz Phased-Array Transmit Beamformer in 45 nm CMOS SOI With 5 dBm and 6.1% Linear PAE for 400 MBaud 64-QAM Waveforms | [10.1109/tmtt.2020.3039748](https://doi.org/10.1109/tmtt.2020.3039748) | ✓ |
| 2021 | TMTT | A Framework for Array Shape Reconstruction Through Mutual Coupling | [10.1109/tmtt.2021.3097729](https://doi.org/10.1109/tmtt.2021.3097729) | ✓ |
| 2021 | TMTT | An NP Matrix-Based E-Band Power Amplifier Achieving 24-Gbit/s Data Rate Using 256 QAM in 22-nm FD-SOI | [10.1109/tmtt.2021.3103957](https://doi.org/10.1109/tmtt.2021.3103957) | ✓ |
| 2021 | TMTT | Intersymbol Interference and Equalization for Large 5G Phased Arrays With Wide Scan Angles | [10.1109/tmtt.2020.3048005](https://doi.org/10.1109/tmtt.2020.3048005) | ✓ |
| 2021 | TMTT | Programmable Active Mirror: A Scalable Decentralized Router | [10.1109/tmtt.2020.3042516](https://doi.org/10.1109/tmtt.2020.3042516) | ✓ |
| 2021 | TMTT | Wideband 23.5–29.5-GHz Phased Arrays for Multistandard 5G Applications and Carrier Aggregation | [10.1109/tmtt.2020.3024217](https://doi.org/10.1109/tmtt.2020.3024217) | ✓ |
