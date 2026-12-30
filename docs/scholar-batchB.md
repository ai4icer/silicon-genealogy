# Scholar 批次 B：排名靠前及近五年活跃学者顶会顶刊补论文

日期：2026-12-30。口径：`docs/data-model.md` venue_tier（顶会 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC，顶刊 JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI），优先 2021–2026。本批次只写 `data/papers_extra_scholar_batchB.csv` 与本文件，未改主表/graph/site，未 commit/push。

## 方法与限流情况

- 本子任务无 live browser，未直接打开 Google Scholar 页面；用 Scholar 式定向检索式做普通网页搜索作线索共 10 次（≤15 上限），未遇验证码/429，未绕过、未批量抓取 Scholar。线索只作方向提示，入选论文全部另行核实。
- 核实：Crossref `api.crossref.org` 顺序查询（约 1 req/s）。先按作者 `query.author` + 2021–2026 日期过滤查 12 位学者（Staszewski/Hanumolu/Shen-Iuan Liu/王志华/邓伟/Choi/Levantino/Okada/Rhee/Samori/Mak/Dartizio），王志华/邓伟另加 `query.affiliation=Tsinghua University` 等 3 次补召回；再对入选 63 篇逐 DOI 查 `api.crossref.org/works/{doi}` 复核标题、container、年份与作者顺序，63/63 返回 200 且与候选一致（作者顺序以逐 DOI 结果为准）。Crossref 全程无 429/限流。
- 选批：图内为 PLL/VCO 种子库，缺失多为非 PLL 顶会顶刊（收发机/ADC/VCO/电源/光互连等）。候选按学者配额均衡选取（每人 3–7 篇、单 venue ≤2、2026 年 ≤2），避免单人（如 Pui-In Mak 候选池 179 篇）淹没批次；未入选候选不代表不存在，后续批次可续补。

## 定向检索式与命中（10 次）

| # | 检索式 | 命中/用途 |
|---|---|---|
| 1 | `Staszewski ISSCC JSSC 2021 2022 2023 2024 2025 site:ieeexplore.ieee.org` | 命中 JSSC 采样 PLL 等；图内多已收，非 PLL 方向靠 Crossref 补 |
| 2 | `Hanumolu ISSCC JSSC CICC 2021 2022 2023 2024 2025` | 命中光接收机/RC 振荡器/CICC 时钟发生器等非 PLL 线索（researchr/dblp 列表） |
| 3 | `"Shen-Iuan Liu" ISSCC JSSC TCAS 2021 2022 2023 2024 2025` | 普通搜索命中弱（多为无关页），改 Crossref 作者+机构核实，台大署名确认 |
| 4 | `"Jaehyouk Choi" ISSCC JSSC 2021 2022 2023 2024 2025` | 命中 HBM LDO/时钟、D-Band、ADC 等线索 |
| 5 | `"Salvatore Levantino" ISSCC JSSC CICC 2021 2022 2023 2024 2025 ADC` | 命中 Polimi CV/ORCID：ADC、电源、PLL 三线 |
| 6 | `"Kenichi Okada" ISSCC JSSC ESSCIRC 2021 2022 2023 2024 2025 transceiver` | 命中实验室主页：毫米波/太赫兹收发、相控阵、雷达线索 |
| 7 | `"Woogeun Rhee" JSSC A-SSCC ISCAS 2021 2022 2023 2024 2025` | 命中 UWB/BLE/相位跟踪接收机 JSSC 线索 |
| 8 | `"Pui-In Mak" OR "Carlo Samori" ISSCC JSSC 2021 2022 2023 2024 2025` | 命中澳门大学 ISSCC 列表与 Samori/Levantino 组论文线索 |
| 9 | `"Zhihua Wang" Tsinghua ISSCC JSSC 2021 2022 2023 2024 2025 UWB BLE` | 命中清华 UWB/BLE 与王志华主页（JSSC/TCAS 计数），同名靠清华署名+已知合著者消歧 |
| 10 | `"Wei Deng" Okada Tokyo ESSCIRC ISSCC JSSC 2021 2022 2023 2024 2025` | 确认邓伟现清华（东京工大博士、Okada 组出身），同名靠清华署名+Chi/Jia/Wang 合著消歧 |

## 查重结果

- 对照集：`data/cache/metadata.jsonl` 全部 seed_title/work.title/work.doi + `data/graph.json` papers 1,275 篇；归一化后既有 DOI 1,161 个、标题 1,587 条（含去 ISSCC session 编号前缀的变体）。
- Crossref 候选：顶会顶刊 container + 目标作者精确匹配，去 DOI 重复后 649 篇；其中图内已有 92 篇（DOI 或标题命中），图内缺失 557 篇。
- 缺失池再过滤：同名存疑 5 篇、editorial/tutorial/short-course 等非研究论文 12 篇，余 540 篇；标题模糊查重（token 预筛 + difflib，阈值 0.90）命中 2 篇疑似图内同题异版，剔除（见暂缓）。
- 入选 63 篇：DOI 与标题（原文/去 session 前缀）均不在对照集中，批次内 DOI 无重复。

## 结果分布

- 新增论文 **63 篇**。venue：JSSC 18、ISSCC 17、CICC 8、VLSI 8、A-SSCC 5、TCAS-II 4、ESSCIRC 2、TCAS-I 1。
- 年份：2021 年 2、2022 年 5、2023 年 7、2024 年 9、2025 年 29、2026 年 11。
- topic：transceiver/RF 18、VCO/oscillator 13、ADC/DAC 8、analog/mixed-signal 8、power 5、sensor/reference 4、PLL 4、wireline/optical 3。
- 按检索学者配额：Robert Bogdan Staszewski 7、Pavan Kumar Hanumolu 7、Shen-Iuan Liu 6、Zhihua Wang 5、Wei Deng 5、Jaehyouk Choi 6、Salvatore Levantino 6、Kenichi Okada 7、Woogeun Rhee 6、Carlo Samori 3、Pui-In Mak 5（Dartizio 0，见暂缓）。
- 按作者列表实际涉及目标学者（合著重复计）：Robert Bogdan Staszewski 7、Pavan Kumar Hanumolu 7、Shen-Iuan Liu 6、Zhihua Wang 14、Wei Deng 6、Jaehyouk Choi 6、Salvatore Levantino 6、Kenichi Okada 7、Woogeun Rhee 9、Carlo Samori 6、Pui-In Mak 5、Simone Mattia Dartizio 2。
- 作者名归一：仅 3 处与图内节点写法对齐（Rui Martins→Rui P. Martins、Simone M. Dartizio→Simone Mattia Dartizio、Mahmoud Khalil→Mahmoud A. Khalil，均有同组/同机构署名支持）；其余保持 Crossref 写法，未猜测展开缩写。

## 每篇核实出处（Crossref 逐 DOI，evidence_url=DOI 公开页）

| 年 | venue | 标题 | DOI | container（Crossref） |
|---|---|---|---|---|
| 2026 | CICC | A 0.5V 13.7pJ/pulse 802.15.4/4z UWB Tag and Coherent Quadrature-Hybrid-Correlation Receiver Chipset for Passive Localization Systems | [10.1109/cicc65509.2026.11509549](https://doi.org/10.1109/cicc65509.2026.11509549) | 2026 IEEE Custom Integrated Circuits Conference (CICC) |
| 2026 | ISSCC | 11.3 A 500MS/s 12b Pipe-SAR ADC Using a Triple-Cascode FIA with Virtual Supply Extension | [10.1109/isscc49663.2026.11409177](https://doi.org/10.1109/isscc49663.2026.11409177) | 2026 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2026 | ISSCC | A 1.59pJ/b 112Gb/s PAM-4 and 1.06pJ/b 168Gb/s PAM-8 Resistor-Less 7-Bit SST DAC-Based Transmitter with 8-Tap FFE in 28nm CMOS | [10.1109/isscc49663.2026.11409313](https://doi.org/10.1109/isscc49663.2026.11409313) | 2026 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2026 | ISSCC | A 7.15-to-7.95GHz Magnetically Enhanced Feedforward Waveform-Shaping CMOS Oscillator with Implicit Common-Mode Noise Cancellation Achieving −146.72 dBc/Hz PN@1MHz and 190.6dBc/Hz FoM | [10.1109/isscc49663.2026.11409001](https://doi.org/10.1109/isscc49663.2026.11409001) | 2026 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2026 | JSSC | A Coherent Polar Phase-Tracking Receiver With High ACR and Relaxed I/Q Generation | [10.1109/jssc.2026.3712802](https://doi.org/10.1109/jssc.2026.3712802) | IEEE Journal of Solid-State Circuits |
| 2026 | JSSC | A Command-Aware Hybrid LDO With Ultra-Small Voltage Droop and Fast Settling Time for Power-Supply-Induced Jitter Mitigation in HBM Interfaces | [10.1109/jssc.2025.3602459](https://doi.org/10.1109/jssc.2025.3602459) | IEEE Journal of Solid-State Circuits |
| 2026 | JSSC | A Low-Jitter and High-IRR W-Band Fully Symmetric Quadrature LO Generator With a Fast Quadrature Calibration Technique | [10.1109/jssc.2026.3764727](https://doi.org/10.1109/jssc.2026.3764727) | IEEE Journal of Solid-State Circuits |
| 2026 | JSSC | A Pseudo-Series Resonance CMOS Oscillator | [10.1109/jssc.2026.3663515](https://doi.org/10.1109/jssc.2026.3663515) | IEEE Journal of Solid-State Circuits |
| 2026 | JSSC | A SAR Time-to-Digital Converter Embedding Time-Domain Noise-Shaping Self-Calibration | [10.1109/jssc.2026.3715985](https://doi.org/10.1109/jssc.2026.3715985) | IEEE Journal of Solid-State Circuits |
| 2026 | JSSC | A Wideband Digitally Assisted Frequency Tripler With Adaptively Optimized Output Power in 55-nm SiGe BiCMOS | [10.1109/jssc.2026.3666591](https://doi.org/10.1109/jssc.2026.3666591) | IEEE Journal of Solid-State Circuits |
| 2026 | VLSI | A Switched Inductor-Capacitor Power Amplifier Supporting 100MHz 256-QAM | [10.1109/vlsitechnologyandcir65830.2026.11577369](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577369) | 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2025 | A-SSCC | A 25.48-29.25 GHz Rotary Traveling-Wave Oscillator Achieving -191dBc/Hz FoM at 10 MHz Offset Using RingInterleaved N/P Cross-Coupled Pairs in 22-nm CMOS | [10.1109/a-sscc67472.2025.11349518](https://doi.org/10.1109/a-sscc67472.2025.11349518) | 2025 IEEE Asian Solid-State Circuits Conference (A-SSCC) |
| 2025 | A-SSCC | A Coherent Polar PT-RX for 32-APSK/16-QAM/GFSK Demodulation with High ACR and Relaxed I/Q Generation | [10.1109/a-sscc67472.2025.11349648](https://doi.org/10.1109/a-sscc67472.2025.11349648) | 2025 IEEE Asian Solid-State Circuits Conference (A-SSCC) |
| 2025 | A-SSCC | A High-Efficient 154GHz 4TX/4RX FMCW Radar Chipset in 65nm CMOS | [10.1109/a-sscc67472.2025.11349382](https://doi.org/10.1109/a-sscc67472.2025.11349382) | 2025 IEEE Asian Solid-State Circuits Conference (A-SSCC) |
| 2025 | CICC | A 0.0022 mm2, 2 GS/s Resettable VCO-Based ADC With-out Quantization Noise Shaping | [10.1109/cicc63670.2025.10983154](https://doi.org/10.1109/cicc63670.2025.10983154) | 2025 IEEE Custom Integrated Circuits Conference (CICC) |
| 2025 | CICC | A 0.5V 0.55mm2 Bias-Current-Free BLE Transceiver with 1-Bit Delay-Based Demodulation for Energy-Harvesting IoT applications | [10.1109/cicc63670.2025.10983097](https://doi.org/10.1109/cicc63670.2025.10983097) | 2025 IEEE Custom Integrated Circuits Conference (CICC) |
| 2025 | CICC | A 1.8Gb/s 8GHz PSK-UWB Transceiver with Extended PPM/PWM Modulation and Embedded Carrier Spreading | [10.1109/cicc63670.2025.10983449](https://doi.org/10.1109/cicc63670.2025.10983449) | 2025 IEEE Custom Integrated Circuits Conference (CICC) |
| 2025 | CICC | A 20MHz-BW 12.3-ENOB NS SAR ADC with a 3rd-order Multi-Input Filter and a PVT-Robust Ratio-Based FIA | [10.1109/cicc63670.2025.10983265](https://doi.org/10.1109/cicc63670.2025.10983265) | 2025 IEEE Custom Integrated Circuits Conference (CICC) |
| 2025 | CICC | A 22.0-to-28.4GHz 192.2dBc/Hz FoM and 206.2dBc/Hz FoMA Dual-Core VCO Using Circular-Inverse-Class-F Topology Under Standard Supply Voltage in 65nm CMOS Process | [10.1109/cicc63670.2025.10982955](https://doi.org/10.1109/cicc63670.2025.10982955) | 2025 IEEE Custom Integrated Circuits Conference (CICC) |
| 2025 | ISSCC | 19.4 An 8.1-to-9.9GHz Single-Core Pseudo-Series-Resonance Oscillator Achieving -128.7dBc/Hz PN at 1MHz | [10.1109/isscc49661.2025.10904613](https://doi.org/10.1109/isscc49661.2025.10904613) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | 22.2: An $850\mu \mathrm{W}$ 2-to-5GHz Jitter-Filtering and Instant-Toggling Injection-Locked Quadrature-Clock Generator for Low-Power Clock Distribution in HBM Interfaces | [10.1109/isscc49661.2025.10904589](https://doi.org/10.1109/isscc49661.2025.10904589) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | 27.5: A $4,\ 100\mu\mathrm{m}^{2}$ Wire-Metal-Based Temperature Sensor with a Fractional-Discharge FLL and a Time-Domain Amplifier with $\pm 0.2^{\circ}\mathrm{C}$ Inaccuracy $(3\sigma)$ from −40 to $125^{\circ}\mathrm{C}$ and $45\text{fJ}\cdot \mathrm{K}^{2}$ Resolution FoM in 28nm CMOS | [10.1109/isscc49661.2025.10904592](https://doi.org/10.1109/isscc49661.2025.10904592) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | 34.2 A 380μW and −242.8dB FoM Digital-PLL-Based GFSK Modulator with Sub-20μs Settling Frequency Hopping for Bluetooth Low-Energy in 22nm CMOS | [10.1109/isscc49661.2025.10904691](https://doi.org/10.1109/isscc49661.2025.10904691) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | 36.7 A 1.54pJ/b 64Gb/s 16-QAM Intradyne Coherent Optical Receiver in 28nm CMOS | [10.1109/isscc49661.2025.10904665](https://doi.org/10.1109/isscc49661.2025.10904665) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | 8.5 A Command-Aware Hybrid LDO for Advanced HBM Interfaces with 150μA Quiescent Current and 20pF On-Chip Capacitor Achieving Sub-10mV Voltage Droop in 400ps Settling Time | [10.1109/isscc49661.2025.10904806](https://doi.org/10.1109/isscc49661.2025.10904806) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | ISSCC | A 94.8nW Battery-Free Intelligent Silicon Platform Enabling Distributed, Adaptive, and Event-Driven Multimodal Sensing at the Edge | [10.1109/isscc49661.2025.10904523](https://doi.org/10.1109/isscc49661.2025.10904523) | 2025 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2025 | JSSC | A 0.5-V 6.14- μW Trimming-Free Single-XO Dual-Output Frequency Reference With [5.1-nJ, 120- μs] XO Start-Up and [8.1-nJ, 200- μs] Successive-Approximation-Based RTC Calibration | [10.1109/jssc.2024.3449708](https://doi.org/10.1109/jssc.2024.3449708) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A 2-GS/s Time-Interleaved ADC With Embedded Background Calibrations and a Novel Reference Buffer for Reduced Inter-Channel Crosstalk | [10.1109/jssc.2024.3437168](https://doi.org/10.1109/jssc.2024.3437168) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A 26-Gb/s 140-GHz OOK CMOS Transmitter and Receiver Chipset for High-Speed Wireless and Dielectric Waveguide Communication | [10.1109/jssc.2024.3483818](https://doi.org/10.1109/jssc.2024.3483818) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A 27.9-mW 802.15.4/4z 1T2R Transceiver With FIR-Embedded Quadrature Hybrid Correlation and AoA Localization | [10.1109/jssc.2025.3532896](https://doi.org/10.1109/jssc.2025.3532896) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A Miniature Multinuclei NMR/MRI Platform With a High-Voltage SOI ASIC | [10.1109/jssc.2024.3485123](https://doi.org/10.1109/jssc.2024.3485123) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A Multi-Core Series-Resonance CMOS Oscillator | [10.1109/jssc.2025.3529600](https://doi.org/10.1109/jssc.2025.3529600) | IEEE Journal of Solid-State Circuits |
| 2025 | JSSC | A Polar Phase-Tracking Receiver With Two-Point Injection Technique | [10.1109/jssc.2025.3532105](https://doi.org/10.1109/jssc.2025.3532105) | IEEE Journal of Solid-State Circuits |
| 2025 | TCAS-I | A 0.07 pJ/b/dB 36-Gb/s PAM-3 Receiver Using Inductor-Reused CTLE and One-Tap Loop-Unrolled DFE in 22-nm CMOS | [10.1109/tcsi.2025.3536091](https://doi.org/10.1109/tcsi.2025.3536091) | IEEE Transactions on Circuits and Systems I: Regular Papers |
| 2025 | TCAS-II | An Analysis of Switch Thermal Noise in SAR Converters | [10.1109/tcsii.2025.3622315](https://doi.org/10.1109/tcsii.2025.3622315) | IEEE Transactions on Circuits and Systems II: Express Briefs |
| 2025 | TCAS-II | On the Application of the Principle of Energy Equipartition to Linear Time-Invariant RLC Networks | [10.1109/tcsii.2025.3612757](https://doi.org/10.1109/tcsii.2025.3612757) | IEEE Transactions on Circuits and Systems II: Express Briefs |
| 2025 | VLSI | A 0.184mm 2 $W$-Band Single-RTWO-Based Subharmonic RX Achieving 3.72 dB-NF and I/Q Mismatch < 0.8° in 22 nm CMOS | [10.23919/vlsitechnologyandcir65189.2025.11074785](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074785) | 2025 Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2025 | VLSI | A 9.1mW All-5V-CMOS Series-Capacitor AC-DC Converter with CF Reallocation Operations for 85-230VRMS Mains Achieving 85.6% Efficiency at 858mW/cm3 Density | [10.23919/vlsitechnologyandcir65189.2025.11075089](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075089) | 2025 Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2025 | VLSI | A Pipelined-SAR-TDC with Time-Domain Noise-Shaping Self-Calibration | [10.23919/vlsitechnologyandcir65189.2025.11075090](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075090) | 2025 Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2025 | VLSI | A Triple-Band Transceiver for Formation Flying Satellite Communication with Dual Circular Polarized Wireless Power and LO Transfer | [10.23919/vlsitechnologyandcir65189.2025.11074846](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074846) | 2025 Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2024 | A-SSCC | 35-60GHz Switchless IF Bi-Directional Amplifier Using 65nm CMOS for 300GHz-Band Transceivers | [10.1109/a-sscc60305.2024.10849327](https://doi.org/10.1109/a-sscc60305.2024.10849327) | 2024 IEEE Asian Solid-State Circuits Conference (A-SSCC) |
| 2024 | A-SSCC | A 0.91-pJ/b 20.8–32-Gb/s Reference-Less Sub-Baud-Rate CDR Circuit | [10.1109/a-sscc60305.2024.10848998](https://doi.org/10.1109/a-sscc60305.2024.10848998) | 2024 IEEE Asian Solid-State Circuits Conference (A-SSCC) |
| 2024 | ISSCC | 14.7 A 0.45V 0.72mW 2.4GHz Bias-Current-Free Fractional-N Hybrid PLL Using a Voltage-Mode Phase Interpolator in 28nm CMOS | [10.1109/isscc49657.2024.10454404](https://doi.org/10.1109/isscc49657.2024.10454404) | 2024 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2024 | ISSCC | 19.5 A 13.7-to-41.5GHz 214.1dBc/Hz FoMT Quad-Core Quad-Mode VCO Using an Oscillation-Mode-Splitting Technique | [10.1109/isscc49657.2024.10454356](https://doi.org/10.1109/isscc49657.2024.10454356) | 2024 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2024 | ISSCC | 29.4 A Cryo-CMOS Quantum Computing Unit Interface Chipset in 28nm Bulk CMOS with Phase-Detection Based Readout and Phase-Shifter Based Pulse Generation | [10.1109/isscc49657.2024.10454392](https://doi.org/10.1109/isscc49657.2024.10454392) | 2024 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2024 | ISSCC | 3.2 A 0.028mm² 32MHz RC Frequency Reference in 0.18μm CMOS with ±900ppm Inaccuracy from −40°C to 125°C and ±1600ppm Inaccuracy After Accelerated Aging | [10.1109/isscc49657.2024.10454366](https://doi.org/10.1109/isscc49657.2024.10454366) | 2024 IEEE International Solid-State Circuits Conference (ISSCC) |
| 2024 | JSSC | A Low-Complexity FM-UWB Transmitter With Digital Reuse and Analog Stacking | [10.1109/jssc.2023.3340890](https://doi.org/10.1109/jssc.2023.3340890) | IEEE Journal of Solid-State Circuits |
| 2024 | TCAS-II | A 250-MS/s 9.9-ENOB 80.7 dB-SFDR Top-Plate Input SAR ADC With Charge Linearization | [10.1109/tcsii.2023.3336943](https://doi.org/10.1109/tcsii.2023.3336943) | IEEE Transactions on Circuits and Systems II: Express Briefs |
| 2024 | TCAS-II | A 48-Gb/s Baud-Rate PAM-4 Receiver Using Modified Time-Interpolated Latches | [10.1109/tcsii.2024.3390653](https://doi.org/10.1109/tcsii.2024.3390653) | IEEE Transactions on Circuits and Systems II: Express Briefs |
| 2023 | CICC | A 0.009mm2, 6.5mW, 6.2b-ENOB 2.5GS/s Flash-and-VCO-Based Subranging ADC Using a Resistor-Ladder-Based Residue Shifter | [10.1109/cicc57935.2023.10121227](https://doi.org/10.1109/cicc57935.2023.10121227) | 2023 IEEE Custom Integrated Circuits Conference (CICC) |
| 2023 | ESSCIRC | A Compact Wide-Input-Range Time-Domain Buck Converter with Fast Transient Response for Industrial Applications | [10.1109/esscirc59616.2023.10268695](https://doi.org/10.1109/esscirc59616.2023.10268695) | ESSCIRC 2023- IEEE 49th European Solid State Circuits Conference (ESSCIRC) |
| 2023 | ISSCC | A $1.4\mu$ W/MHz 100MHz RC Oscillator with $\pm$ 1030ppm Inaccuracy from $-40^{\circ}\mathrm{C}$ to $85^{\circ}\mathrm{C}$ After Accelerated Aging for 500 Hours at $125^{\circ}\mathrm{C}$ | [10.1109/isscc42615.2023.10067729](https://doi.org/10.1109/isscc42615.2023.10067729) | 2023 IEEE International Solid- State Circuits Conference (ISSCC) |
| 2023 | ISSCC | A 7 pA/$\surd\text{Hz}$ Asymmetric Differential TIA for 100Gb/s PAM-4 links with −14dBm Optical Sensitivity in 16nm CMOS | [10.1109/isscc42615.2023.10067483](https://doi.org/10.1109/isscc42615.2023.10067483) | 2023 IEEE International Solid- State Circuits Conference (ISSCC) |
| 2023 | JSSC | A 1-μW/MHz RC Oscillator With Three-Point Trimmed 2.1-ppm/°C and Single-Point Trimmed 8.7-ppm/°C Stability From40 °C to 95 °C | [10.1109/jssc.2022.3227191](https://doi.org/10.1109/jssc.2022.3227191) | IEEE Journal of Solid-State Circuits |
| 2023 | JSSC | A Temperature- and Aging-Compensated RC Oscillator With ±1030-ppm Inaccuracy From40 °C to 85 °C After Accelerated Aging for 500 h at 125 °C | [10.1109/jssc.2023.3320709](https://doi.org/10.1109/jssc.2023.3320709) | IEEE Journal of Solid-State Circuits |
| 2023 | VLSI | A 5.2 Gb/s 3 mm Air-Gap 4.7 pJ/bit Capacitively-Coupled Transceiver for Giant Video Walls Enabled by a Dual-Edge Tracking Clock and Data Recovery Loop | [10.23919/vlsitechnologyandcir57934.2023.10185437](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185437) | 2023 IEEE Symposium on VLSI Technology and Circuits (VLSI Technology and Circuits) |
| 2022 | ISSCC | A Power-Efficient 24-to-71 GHz CMOS Phased-Array Receiver Utilizing Harmonic-Selection Technique Supporting 36dB Inter-Band Blocker Rejection for 5G NR | [10.1109/isscc42614.2022.9731619](https://doi.org/10.1109/isscc42614.2022.9731619) | 2022 IEEE International Solid- State Circuits Conference (ISSCC) |
| 2022 | JSSC | A 28-GHz Phased-Array Relay Transceiver for 5G Network Using Vector-Summing Backscatter With 24-GHz Wireless Power and LO Transfer | [10.1109/jssc.2021.3137336](https://doi.org/10.1109/jssc.2021.3137336) | IEEE Journal of Solid-State Circuits |
| 2022 | JSSC | A Power-Efficient CMOS Multi-Band Phased-Array Receiver Covering 24–71-GHz Utilizing Harmonic-Selection Technique With 36-dB Inter-Band Blocker Tolerance for 5G NR | [10.1109/jssc.2022.3214118](https://doi.org/10.1109/jssc.2022.3214118) | IEEE Journal of Solid-State Circuits |
| 2022 | VLSI | An Adaptive Digital PLL Based on BBPFD Transition Probability | [10.1109/vlsi-dat54769.2022.9768066](https://doi.org/10.1109/vlsi-dat54769.2022.9768066) | 2022 International Symposium on VLSI Design, Automation and Test (VLSI-DAT) |
| 2022 | VLSI | An Injection-Locked Clock Multiplier With Injection Strength Calibration | [10.1109/vlsi-dat54769.2022.9768051](https://doi.org/10.1109/vlsi-dat54769.2022.9768051) | 2022 International Symposium on VLSI Design, Automation and Test (VLSI-DAT) |
| 2021 | CICC | A second-order temperature compensated 1μW/MHz 100MHz RC oscillator with ±140ppm inaccuracy from -40°C to 95°C | [10.1109/cicc51472.2021.9431420](https://doi.org/10.1109/cicc51472.2021.9431420) | 2021 IEEE Custom Integrated Circuits Conference (CICC) |
| 2021 | ESSCIRC | A 0.0084-mV-FOM, Fast-Transient and Low-Power External-Clock-Less Digital LDO Using a Gear-Shifting Comparator for the Wide-Range Adaptive Sampling Frequency | [10.1109/esscirc53450.2021.9567821](https://doi.org/10.1109/esscirc53450.2021.9567821) | ESSCIRC 2021 - IEEE 47th European Solid State Circuits Conference (ESSCIRC) |

## 暂缓/剔除记录

- 同名存疑不报（5 篇）：王志华名下无清华署名且无已知合著者的 ADC/结构光/神经记录论文 4 篇（如 Peilin Yang 等 ISCAS 2021、Meng Ni 等 TVLSI 2021、Jiawen Xue 等 ISCAS 2021、Heng Huang 等 ISCAS 2023，疑为其他 Zhihua Wang）；Wei Deng 与 Eric R. Fossum 的 TED 2022 图像传感器论文 1 篇（非清华邓伟）。
- 非研究论文不报（12 篇）：Guest Editorial、Special Section 导言、New Associate Editor、Short Course、Tutorial、Session Overview、Correction、SE 特别场次等。
- 模糊查重剔除（2 篇）：2021 VLSI「A Digital Phase-Locked Loop With Background Supply Noise Cancellation」（10.1109/vlsi-dat52063.2021.9427357，相似度 0.952）与 2022 JSSC「A 12.5-GHz Fractional-N Type-I Sampling PLL…」（10.1109/jssc.2021.3123827，相似度 0.987），疑为图内已有论文的会议/期刊异版，未报以免重复计数；协调者合并时可再判定是否按 venue 分别计数。
- Simone Mattia Dartizio：2021–2026 顶会顶刊候选经查重后新增 0 篇（其 PLL 论文已在图内；本批 Levantino 2025 ISSCC GFSK 与 2026 JSSC 三倍频两篇作者列表含 Dartizio）。
- Carlo Samori 新增候选仅 3 篇（余多已在图内），已全数入选。Pui-In Mak 候选池 179 篇、王志华 79 篇、邓伟 97 篇、Staszewski 57 篇因配额只取一部分，余量留后续批次。
- 2026 年论文 11 篇：Crossref published 年份为 2026（含 JSSC early-access 后正式刊期），与图内 recent 口径（2021–2026）一致；若合并时改用 online 年份需复核个别篇。

