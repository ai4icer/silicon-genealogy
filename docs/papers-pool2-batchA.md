# 芯谱扩论文覆盖批次 2A（Makinwa / Nan Sun / Pilawa-Podgurski / Carusone）

日期：2026-12-30。基线 commit f994438（6,569 学者 / 2,946 边 / 1,903 论文）。本批只写 `data/papers_extra_pool2A.csv` 与本文件，未改主表/graph/site，未 commit/push。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥2.5 秒（复核轮 3 秒），未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- 召回补充：Nan Sun 主查询精确匹配散布至第 993 位（同名稀释，顶会顶刊仅 21 篇），另加 `query.container-title` 定向 9 组（ISSCC/JSSC/VLSI/CICC/ESSCIRC/A-SSCC/TCAS/ISCAS/RFIC，rows=300），候选扩至 89 篇。Carusone、Pilawa-Podgurski 主查询精确匹配止于第 31/169 位，仍各加 container 定向 5 组 + 变体名查询（Anthony C. Carusone、Robert C. N. Pilawa-Podgurski）复核，新增候选 0。Makinwa 精确匹配止于第 98 位，未补充。
- venue 口径：container-title 归一至 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC 优先于 ISSCC，VLSI 认 VLSI Technology and Circuits / VLSI Circuits，VLSI-DAT/VLSI-SoC 不计，ESSERC 计 ESSCIRC。
- 目标作者精确匹配（given 首词 + family；变体 Kofi Makinwa、Anthony Tony Chan Carusone 等均有同组合著证据，入 CSV 用 canonical 名）。排除 editorial/tutorial/short-course/live demonstration/welcome/综述邀请等非研究论文。
- Nan Sun 消歧：其人已由 UT Austin 转 Tsinghua（图内机构亦为 Tsinghua University），2022 年后候选机构多为 Tsinghua、合著圈连续（Yi Zhong、Lu Jie、Xiyuan Tang、Mingtao Zhan 等），按机构+合著圈确认同一人收录；澳门圈功率变换器 1 篇同名存疑剔除（见下）。
- 查重对照：`data/graph.json` papers + `data/papers_extra.csv` + `data/cache/metadata.jsonl`（seed_title/work.title/work.doi），既有 DOI 1790 个、归一标题 6508 条（去 ISSCC session 编号前缀）；模糊查重 token 预筛 + difflib ≥0.90。本批模糊命中 0。
- topic 按标题关键词：wireline/optical → PLL → sensor/reference → ADC/DAC → power → transceiver/RF → digital/EDA → device → VCO/oscillator → analog/mixed-signal。

## 限流与复核

- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份/作者顺序：**156/156 全部 200 且与候选一致，0 不一致，待复核 0**。
- 429 情况：首轮抓取首请求即 429，冷却约 4 分钟后恢复；首轮逐 DOI 复核至 78/156 遇 429 硬停，冷却约 5 分钟降速续跑至 140/156 时 VM 重启、/tmp checkpoint 丢失（已复核部分当时全一致）；重跑抓取（候选/入选集与首轮逐项一致）后逐 DOI 复核 156/156 一次完成，中途无 429。重跑抓取首请求亦遇一次 429，冷却约 4 分钟恢复。未绕限流、未轰炸。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**168 篇**；入选 CSV：**156 篇**。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。
- Kofi A. A. Makinwa：候选 70，入选 68（venue JSSC 29、ISSCC 23、VLSI 8、ESSCIRC 4、A-SSCC 1、ISCAS 1、TCAS-II 1、CICC 1；年份 2023 15、2021 15、2022 14、2025 10、2024 9、2026 5），剔除 2。
  - 剔除[DOI已有] 3.2 A 0.028mm² 32MHz RC Frequency Reference in 0.18μm CMOS with ±900ppm Inaccuracy from −40°C to 125（10.1109/isscc49657.2024.10454366）
  - 剔除[DOI已有] A 0.028-mm 2 32 -MHz RC Frequency Reference With an Inaccuracy of ±900 ppm From -40 ∘ C to 125 ∘ C a（10.1109/jssc.2025.3530944）
- Nan Sun 孙楠：候选 89，入选 81（venue JSSC 20、ISSCC 17、CICC 12、ISCAS 8、TCAS-I 8、ESSCIRC 6、VLSI 4、A-SSCC 3、TCAS-II 2、TCAD 1；年份 2026 17、2025 17、2023 16、2021 15、2024 8、2022 8），剔除 8。
  - 剔除[非研究] Welcome from the CICC Committee!（10.1109/cicc60959.2024.10528974）
  - 剔除[非研究] Short Course: Emerging Data Converter Concepts（10.1109/isscc42614.2022.11005789）
  - 剔除[非研究] Mitigating Sampling Noise for Energy-Efficient ADCs: A Tutorial Brief（10.1109/tcsii.2023.3337969）
  - 剔除[同名存疑（澳门圈功率变换器，2021 UT Austin 期无合著证据）] A 3-Phase Resonant Switched-Capacitor Converter for Data Center 48-V Rack Power Distribution（10.1109/tcsi.2021.3068564）
  - 剔除[非研究] Live Demonstration: Multi-Modal Agent for Interactive Multi-Process I/O Ring Generation（10.1109/iscas66217.2026.11562717）
  - 剔除[非研究] Live Demonstration: A Programmable A/D Converter Array with Interactive Compiler（10.1109/iscas56072.2025.11043355）
  - 剔除[DOI已有] A 22.4-25.6GHz Ping-Pong Sub-Sampling PLL Featuring Unified Supply Voltage and Balanced 2 nd Harmoni（10.1109/cicc63670.2025.10983523）
  - 剔除[非研究] Low-Power SAR ADC Design: Overview and Survey of State-of-the-Art Techniques（10.1109/tcsi.2022.3166792）
- Robert Pilawa-Podgurski：候选 3，入选 1（venue CICC 1；年份 2021 1），剔除 2。
  - 剔除[邀请/综述性（Emerging circuit techniques 单作者 IEDM）] Emerging circuit techniques to utilize wide-bandgap semiconductors in compact, lightweight, and effi（10.1109/iedm19574.2021.9720638）
  - 剔除[DOI已有] A 91.15% Efficient 2.3–5-V Input 10–35-V Output Hybrid Boost Converter for LED-Driver Applications（10.1109/jssc.2021.3098495）
- Anthony Chan Carusone：候选 6，入选 6（venue TCAS-II 2、ISCAS 2、ICCAD 1、CICC 1；年份 2021 2、2025 1、2024 1、2023 1、2022 1），剔除 0。

- venue 分布：JSSC 49、ISSCC 40、CICC 15、VLSI 12、ISCAS 11、ESSCIRC 10、TCAS-I 8、TCAS-II 5、A-SSCC 4、ICCAD 1、TCAD 1。
- 年份分布：2021 33、2023 32、2025 28、2022 23、2026 22、2024 18。
- topic 分布：ADC/DAC 70、sensor/reference 49、analog/mixed-signal 17、power 9、digital/EDA 7、wireline/optical 3、PLL 1。
- 注：Pilawa-Podgurski 主力 venue（TPEL/APEC/COMPEL/OJPE）不在顶会顶刊口径内，故仅入选 1 篇；Carusone 近年 wireline 产出多在口径外 venue，仅 6 篇。

## 作者名归一

共 29 处（目标作者变体 + 其他作者与图内/批内写法对齐，均有同组合著证据）：
- Kofi Makinwa → Kofi A. A. Makinwa（9 处）
- Kofi A.A. Makinwa → Kofi A. A. Makinwa（3 处）
- Jan Angevare → Jan A. Angevare（2 处）
- Lucien Breems → Lucien J. Breems（2 处）
- Xiaopeng Yu → Xiao-Peng Yu（2 处）
- Çağrı Gürleyük → Cagri Gurleyuk（2 处）
- Miguel Gandara → Miguel Francisco Gandara（2 处）
- Arthur C. De Oliveira → Arthur Campos de Oliveira（1 处）
- Arthur C. de Oliveira → Arthur Campos de Oliveira（1 处）
- Kofi. A. A. Makinwa → Kofi A. A. Makinwa（1 处）
- Robert Van Veldhoven → Robert van Veldhoven（1 处）
- Oiang Li → Qiang Li（1 处）
- Ahmet Faruk Budak → Ahmet F. Budak（1 处）
- Anthony Tony Chan Carusone → Anthony Chan Carusone（1 处）

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | ESSCIRC | 孙楠 | A 9.7mW 70.3dB-SNDR 100MHz-BW CT ∆Σ Modulator with 1ps rms -Jitter Tolerance Using Evolved-Direct-Charge-Dump Feedback with Efficient Positive-Feedback Charger | [10.1109/esserc71398.2026.11782002](https://doi.org/10.1109/esserc71398.2026.11782002) | ✓ |
| 2026 | ISCAS | 孙楠 | A 4GS/s 8b Time-Interleaved SAR ADC with LSB-Repeating-Based Background Offset Calibration and Adaptive-Average Residue Estimator | [10.1109/iscas66217.2026.11562772](https://doi.org/10.1109/iscas66217.2026.11562772) | ✓ |
| 2026 | ISCAS | 孙楠 | A Highly Linear SAR ADC Architecture with a Correction-Free Hybrid DAC | [10.1109/iscas66217.2026.11563005](https://doi.org/10.1109/iscas66217.2026.11563005) | ✓ |
| 2026 | ISCAS | 孙楠 | A Single Channel Two-Stage 12b 500MS/s Pipelined-SAR ADC with Reset-independent Asynchronous SAR Logic and Differential Flipped Voltage Follower Based Two-Stage Open-Loop Dynamic Amplifier | [10.1109/iscas66217.2026.11562505](https://doi.org/10.1109/iscas66217.2026.11562505) | ✓ |
| 2026 | ISSCC | Makinwa | 21.4 A Background-Calibrated NPN-Based Temperature Sensor with 0.05°C ($3 \sigma$) Inaccuracy from −70°C to 125°C | [10.1109/isscc49663.2026.11409074](https://doi.org/10.1109/isscc49663.2026.11409074) | ✓ |
| 2026 | ISSCC | 孙楠 | 21.8 A CMOS Hybrid Common-Gate Current-Integrating Sampler with >37dB SNDR Across 51GHz BW in a 128GS/s Front-End | [10.1109/isscc49663.2026.11409117](https://doi.org/10.1109/isscc49663.2026.11409117) | ✓ |
| 2026 | ISSCC | 孙楠 | A 13b 500MS/s 94dB-SFDR Resistive-Input Pipelined-SAR ADC with Linear and Efficient Current-Buffer-Based Integrating Sampler | [10.1109/isscc49663.2026.11409164](https://doi.org/10.1109/isscc49663.2026.11409164) | ✓ |
| 2026 | ISSCC | 孙楠 | A 98.5dB-SNDR 250kHz-BW 1V-Supply Continuous-Time Zoom ADC with Smart-Tracking and Floating-Tail-Resistor Linearized Gm-C Loop Filter | [10.1109/isscc49663.2026.11409150](https://doi.org/10.1109/isscc49663.2026.11409150) | ✓ |
| 2026 | JSSC | 孙楠 | A 0.0035-mm 2 86-dB-SNR 1.25-MHz-BW Noise-Shaping SAR ADC Enabling kT/C Noise Shaping | [10.1109/jssc.2025.3616265](https://doi.org/10.1109/jssc.2025.3616265) | ✓ |
| 2026 | JSSC | Makinwa | A 16 MHz RC Frequency Reference With ±450 ppm Inaccuracy From –45 ° C to 85 ° C After Accelerated Aging | [10.1109/jssc.2026.3673972](https://doi.org/10.1109/jssc.2026.3673972) | ✓ |
| 2026 | JSSC | 孙楠 | A 16-bit 10-GS/s DAC Achieving >65-dBc SFDR and <–75-dBc IM3 up to the Nyquist in 28-nm CMOS | [10.1109/jssc.2025.3583372](https://doi.org/10.1109/jssc.2025.3583372) | ✓ |
| 2026 | JSSC | 孙楠 | A 200-MHz-BW Time-Interleaved Pipelined-SAR ADC With Shared Residue Integrator | [10.1109/jssc.2026.3661191](https://doi.org/10.1109/jssc.2026.3661191) | ✓ |
| 2026 | JSSC | 孙楠 | A 22.4–25.6-GHz Ping-Pong Sub-Sampling PLL Featuring Unified Supply Voltage Level and Balanced 2nd Harmonic Extraction | [10.1109/jssc.2025.3621088](https://doi.org/10.1109/jssc.2025.3621088) | ✓ |
| 2026 | JSSC | 孙楠 | A 40-nm 26.4 mW, 18.6 MS/s Image Reconstruction Processor for IoT Compressive Sensing | [10.1109/jssc.2025.3596162](https://doi.org/10.1109/jssc.2025.3596162) | ✓ |
| 2026 | JSSC | 孙楠 | A Continuous-Time Incremental Zoom ADC With Extended Quantization, Easy-to-Drive Capacitive Input and Deadband-Embedded Gm-C Loop Filter | [10.1109/jssc.2026.3717666](https://doi.org/10.1109/jssc.2026.3717666) | ✓ |
| 2026 | JSSC | 孙楠 | A Power-Efficient Jitter-Insensitive 3.2-GHz 1-bit CT ΔΣ Modulator With Direct Charge Dump Feedback | [10.1109/jssc.2025.3638779](https://doi.org/10.1109/jssc.2025.3638779) | ✓ |
| 2026 | JSSC | Makinwa | A Self-Calibrated NPN-Based Temperature Sensor With ±0.05 °C (3 σ ) Inaccuracy From −70 °C to 125 °C and 100 fJ⋅K 2 Resolution FoM | [10.1109/jssc.2026.3721315](https://doi.org/10.1109/jssc.2026.3721315) | ✓ |
| 2026 | JSSC | Makinwa | A Wide-Dynamic-Range Photovoltaic Energy Harvester With Adaptive Power-Scalable MPPT Control and Direct Power-to-Digital Converter | [10.1109/jssc.2026.3675521](https://doi.org/10.1109/jssc.2026.3675521) | ✓ |
| 2026 | JSSC | 孙楠 | An 8-bit 4.8-GS/s Four-Channel Time-Interleaved SAR ADC With Ping-Pong Comparators Using Global-Dither-Based Timing-Skew Calibration and Bit-Distribution-Based Offset Calibration | [10.1109/jssc.2026.3677867](https://doi.org/10.1109/jssc.2026.3677867) | ✓ |
| 2026 | TCAS-I | 孙楠 | Hybrid Delay Alignment Techniques for Low-Area Wideband Continuous-Time Pipelined ADCs | [10.1109/tcsi.2026.3720218](https://doi.org/10.1109/tcsi.2026.3720218) | ✓ |
| 2026 | TCAS-I | 孙楠 | Power Supply Ripple Rejection Analysis of Low-Dropout Regulators With a Buffer Stage | [10.1109/tcsi.2026.3687445](https://doi.org/10.1109/tcsi.2026.3687445) | ✓ |
| 2026 | VLSI | Makinwa | A 75nW BJT-Based Temperature Sensor with ±0.1°C Inaccuracy from −40°C to 85°C | [10.1109/vlsitechnologyandcir65830.2026.11577631](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577631) | ✓ |
| 2025 | A-SSCC | 孙楠 | A Heterogeneous Programmable A/D Converter Array Covering 2-500MHz BW and 81.4-58.7dB SNDR with over 170dB FoMs | [10.1109/a-sscc67472.2025.11349401](https://doi.org/10.1109/a-sscc67472.2025.11349401) | ✓ |
| 2025 | A-SSCC | Makinwa | An Aging-Robust 32MHz RC Frequency Reference with 0.4ppm Allan Deviation and ±1550ppm Inaccuracy from -40°C to 125°C after a 1-Point Trim | [10.1109/a-sscc67472.2025.11349560](https://doi.org/10.1109/a-sscc67472.2025.11349560) | ✓ |
| 2025 | CICC | 孙楠 | A 0.16mm 2 450MHz-BW 72dB-SNDR Continuous-time Pipeline ADC with APF+HPF and APF+FIR Hybrid Delay Alignment Techniques | [10.1109/cicc63670.2025.10983217](https://doi.org/10.1109/cicc63670.2025.10983217) | ✓ |
| 2025 | CICC | 孙楠 | A Power-Efficient Jitter-Insensitive 3.2GHz 1-bit CT ΔΣ ADC with Direct Charge Dump Feedback | [10.1109/cicc63670.2025.10982938](https://doi.org/10.1109/cicc63670.2025.10982938) | ✓ |
| 2025 | ESSCIRC | Makinwa | A 16 MHz RC Frequency Reference with ± 450 ppm Inaccuracy from −45°C to 85° C After Accelerated Aging | [10.1109/esserc66193.2025.11214134](https://doi.org/10.1109/esserc66193.2025.11214134) | ✓ |
| 2025 | ESSCIRC | Makinwa | A Buck-Boost Photovoltaic Energy Harvester Employing Adaptive Power-Scalable MPPT Control Achieving >98% MPPT Efficiency and >82% Power Conversion Efficiency Across a 100,000× Dynamic Range | [10.1109/esserc66193.2025.11214032](https://doi.org/10.1109/esserc66193.2025.11214032) | ✓ |
| 2025 | ESSCIRC | 孙楠 | A Single-Channel 12-Bit 2GS/s 1.7GHz-ERBW Aperture-Error-Free Pipelined ADC with Flash-Embedded MDAC | [10.1109/esserc66193.2025.11214067](https://doi.org/10.1109/esserc66193.2025.11214067) | ✓ |
| 2025 | ISCAS | 孙楠 | A 75-MHz-BW 3rd-order Time-Interleaved Noise-Shaping SAR ADC with Shared EF-CIFF Loop Filter and Ring Buffer | [10.1109/iscas56072.2025.11043207](https://doi.org/10.1109/iscas56072.2025.11043207) | ✓ |
| 2025 | ISCAS | 孙楠 | A Hierarchical Compilation Method for Programmable Analog-to-Digital Converter Arrays | [10.1109/iscas56072.2025.11042940](https://doi.org/10.1109/iscas56072.2025.11042940) | ✓ |
| 2025 | ISCAS | Makinwa | An Event-Based Digital Compute-In-Memory Accelerator with Flexible Operand Resolution and Layer-Wise Weight/Output Stationarity | [10.1109/iscas56072.2025.11043507](https://doi.org/10.1109/iscas56072.2025.11043507) | ✓ |
| 2025 | ISSCC | 孙楠 | 24.1 A 12b 3GS/s Pipelined ADC with Gated-LMS-Based Piecewise-Linear Nonlinearity Calibration | [10.1109/isscc49661.2025.10904536](https://doi.org/10.1109/isscc49661.2025.10904536) | ✓ |
| 2025 | ISSCC | Makinwa | 27.2 A Voltage-Biased CMOS Hall Sensor with $1.0\mu \mathrm{T}(3\sigma)$ Offset and a $60\text{nT}/ \sqrt{\text{Hz}}$ Noise-Floor | [10.1109/isscc49661.2025.10904555](https://doi.org/10.1109/isscc49661.2025.10904555) | ✓ |
| 2025 | ISSCC | Makinwa | 27.4 A BJT-Based Temperature Sensor with an 80fJ.K 2 Resolution FoM | [10.1109/isscc49661.2025.10904777](https://doi.org/10.1109/isscc49661.2025.10904777) | ✓ |
| 2025 | ISSCC | 孙楠 | 3.4: A CMOS Operational Amplifier Achieving $\pm 5.8 \mu \mathrm{V}\ 3 \sigma$ Offset and $\pm 88\text{nV}/{{}^{\circ}}\mathrm{C}\ 3\sigma$ Offset Drift Using an on-Chip Heater-Based Self-Trimming Technique | [10.1109/isscc49661.2025.10904577](https://doi.org/10.1109/isscc49661.2025.10904577) | ✓ |
| 2025 | ISSCC | 孙楠 | A 70dB SNDR 80MHz BW Filter-Embedded Pipeline-SAR ADC Achieving 172dB FoMs with Progressive Conversion and Floating-Charge-Transfer Amplifier | [10.1109/isscc49661.2025.10904746](https://doi.org/10.1109/isscc49661.2025.10904746) | ✓ |
| 2025 | ISSCC | 孙楠 | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | [10.1109/isscc49661.2025.10904751](https://doi.org/10.1109/isscc49661.2025.10904751) | ✓ |
| 2025 | JSSC | Makinwa | A 0.8-V BJT-Based Temperature Sensor With an Inaccuracy of ±0.4 °C (3σ) From −40 °C to 125 °C in 22-nm CMOS | [10.1109/jssc.2024.3523482](https://doi.org/10.1109/jssc.2024.3523482) | ✓ |
| 2025 | JSSC | 孙楠 | A 1-GS/s 11-b Time-Interleaved SAR ADC With Robust, Fast, and Accurate Autocorrelation-Based Background Timing-Skew Calibration | [10.1109/jssc.2024.3421363](https://doi.org/10.1109/jssc.2024.3421363) | ✓ |
| 2025 | JSSC | Makinwa | A PNP-Based Temperature Sensor With Continuous-Time Readout and ±0.1 ∘ C (3σ) Inaccuracy From -55 ∘ C to 125 ∘ C | [10.1109/jssc.2024.3402131](https://doi.org/10.1109/jssc.2024.3402131) | ✓ |
| 2025 | TCAS-I | 孙楠 | A 470 μW 20 kHz-BW 107.3 dB-SNDR Nested CT DSM Using Negative-R-Based Cross-RC Integrator and Weighted Multi-Threshold MSB-Pass Quantizer | [10.1109/tcsi.2025.3561452](https://doi.org/10.1109/tcsi.2025.3561452) | ✓ |
| 2025 | TCAS-I | 孙楠 | Programmable Analog-to-Digital Converter Array Supporting Architecture Restructuring and Mode Concurrency | [10.1109/tcsi.2025.3533539](https://doi.org/10.1109/tcsi.2025.3533539) | ✓ |
| 2025 | TCAS-II | 孙楠 | A 28-nm 8-Bit 16-GS/ DAC With >60 dBc/>40 dBc SFDR Up To 2.3 GHz/5.4 GHz Using 4-Channel NRZ-Output-Overlapped Time-Interleaving | [10.1109/tcsii.2024.3518084](https://doi.org/10.1109/tcsii.2024.3518084) | ✓ |
| 2025 | TCAS-II | Makinwa | A Sub-1-V Capacitively-Biased Voltage Reference With an Auto-Zeroed Buffer and a TC of 18-ppm/°C | [10.1109/tcsii.2024.3454348](https://doi.org/10.1109/tcsii.2024.3454348) | ✓ |
| 2025 | TCAS-II | Carusone | An FPGA-Accelerated Platform for Post-FEC BER Analysis of 200 Gb/s Wireline Systems | [10.1109/tcsii.2025.3547997](https://doi.org/10.1109/tcsii.2025.3547997) | ✓ |
| 2025 | TCAS-II | 孙楠 | First-In-Last-Out Data Weighted Averaging Technique for Multi-Bit ΔΣ ADCs | [10.1109/tcsii.2025.3554617](https://doi.org/10.1109/tcsii.2025.3554617) | ✓ |
| 2025 | VLSI | 孙楠 | A 0.0035mm 2 86dB-SNR 1.25MHz-BW Noise-Shaping SAR ADC Enabling kT/C Noise Shaping | [10.23919/vlsitechnologyandcir65189.2025.11075144](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11075144) | ✓ |
| 2025 | VLSI | Makinwa | A 4GHz 2b 5 th Order Continuous-Time $\boldsymbol{\Delta} \boldsymbol{\Sigma}$ Modulator with –100.1dBc THD and 122DBFS SFDR in 100MHz BW | [10.23919/vlsitechnologyandcir65189.2025.11074991](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074991) | ✓ |
| 2025 | VLSI | 孙楠 | A 94.4dB-SNDR 500kHz-BW Multi-Rate MASH 0-1-0 ADC with Easy-to-Drive Capacitive Input and Deadband-Embedded Gm-C Loop Filter | [10.23919/vlsitechnologyandcir65189.2025.11074988](https://doi.org/10.23919/vlsitechnologyandcir65189.2025.11074988) | ✓ |
| 2024 | A-SSCC | 孙楠 | A 1.2GS/s 11b Time-Interleaved SAR ADC with Low-Cost Derivative-Based Background Timing-Skew Calibration and Variable-Load Comparators | [10.1109/a-sscc60305.2024.10849123](https://doi.org/10.1109/a-sscc60305.2024.10849123) | ✓ |
| 2024 | CICC | 孙楠 | A 16-bit 10-GS/s Calibration-Free DAC Achieving <-77dBc IM3 up to 4.95GHz in 28nm CMOS | [10.1109/cicc60959.2024.10529022](https://doi.org/10.1109/cicc60959.2024.10529022) | ✓ |
| 2024 | CICC | 孙楠 | A 470μW 20kHz-BW 107.3dB-SNDR Nested CT DSM Employing Negative-R-Based Cross-RC Filter and Weighted Multi-Threshold MSB-Pass Quantizer | [10.1109/cicc60959.2024.10529103](https://doi.org/10.1109/cicc60959.2024.10529103) | ✓ |
| 2024 | ESSCIRC | Makinwa | A Direct Conversion Transceiver for Portable Microfluidic NMR Flowmeters | [10.1109/esserc62670.2024.10719403](https://doi.org/10.1109/esserc62670.2024.10719403) | ✓ |
| 2024 | ISCAS | 孙楠 | A Dithered-Digital-Mixing Background Timing-Skew Calibration Method for Time-Interleaved ADCs | [10.1109/iscas58744.2024.10558642](https://doi.org/10.1109/iscas58744.2024.10558642) | ✓ |
| 2024 | ISCAS | Carusone | Design of a Linearized Power-Efficient Dynamic Amplifier in 22nm FDSOI | [10.1109/iscas58744.2024.10558034](https://doi.org/10.1109/iscas58744.2024.10558034) | ✓ |
| 2024 | ISSCC | 孙楠 | 22.4 A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration | [10.1109/isscc49657.2024.10454299](https://doi.org/10.1109/isscc49657.2024.10454299) | ✓ |
| 2024 | ISSCC | Makinwa | 3.4 A 14b 98Hz-to-5.9kHz 1.7-to-50.8 μ W BW/Power Scalable Sensor Interface with a Dynamic Bandgap Reference and an Untrimmed Gain Error of ± 0.26 % from −40°C to 125°C | [10.1109/isscc49657.2024.10454378](https://doi.org/10.1109/isscc49657.2024.10454378) | ✓ |
| 2024 | ISSCC | Makinwa | 3.7 A β-Compensated NPN-Based Temperature Sensor with ±0.1°C (3σ) Inaccuracy from -55°C to 125°C and a 200fJ·K 2 Resolution FoM | [10.1109/isscc49657.2024.10454408](https://doi.org/10.1109/isscc49657.2024.10454408) | ✓ |
| 2024 | ISSCC | 孙楠 | 9.3 A 71dB SNDR 200MHz BW Interleaved Pipe-SAR ADC with a Shared Residue Integrating Amplifier Achieving 173dB FoMs | [10.1109/isscc49657.2024.10454431](https://doi.org/10.1109/isscc49657.2024.10454431) | ✓ |
| 2024 | JSSC | 孙楠 | A 0.004-mm 2 200-MS/s Pipelined SAR ADC With kT/C Noise Cancellation and Robust Ring-Amp | [10.1109/jssc.2023.3344461](https://doi.org/10.1109/jssc.2023.3344461) | ✓ |
| 2024 | JSSC | Makinwa | A 120-MHz BW, 122-dBFS SFDR CTΔΣ ADC With a Multi-Path Multi-Frequency Chopping Scheme | [10.1109/jssc.2024.3354574](https://doi.org/10.1109/jssc.2024.3354574) | ✓ |
| 2024 | JSSC | Makinwa | A 14-b BW /Power Scalable Sensor Interface With a Dynamic Bandgap Reference | [10.1109/jssc.2024.3471820](https://doi.org/10.1109/jssc.2024.3471820) | ✓ |
| 2024 | JSSC | Makinwa | A Bias-Flip Rectifier With Duty-Cycle-Based MPPT for Piezoelectric Energy Harvesting | [10.1109/jssc.2023.3313733](https://doi.org/10.1109/jssc.2023.3313733) | ✓ |
| 2024 | JSSC | Makinwa | A Single-Stage Dual-Output Regulating Voltage Doubler for Wireless Power Transfer | [10.1109/jssc.2024.3378675](https://doi.org/10.1109/jssc.2024.3378675) | ✓ |
| 2024 | JSSC | Makinwa | A β -Compensated NPN-Based Temperature Sensor With ±0.1 °C (3σ) Inaccuracy From -55 °C to 125 °C and 200fJ · K² Resolution FoM | [10.1109/jssc.2024.3440071](https://doi.org/10.1109/jssc.2024.3440071) | ✓ |
| 2024 | JSSC | 孙楠 | An Energy-Efficient Computing-in-Memory NN Processor With Set-Associate Blockwise Sparsity and Ping-Pong Weight Update | [10.1109/jssc.2023.3324954](https://doi.org/10.1109/jssc.2023.3324954) | ✓ |
| 2024 | VLSI | Makinwa | A 0.8V Capacitively-Biased BJT-Based Temperature Sensor with an Inaccuracy of ±0.4°C ($\mathbf{3}\mathbf{\sigma}$) from −40°C to 125°C in 22nm CMOS | [10.1109/vlsitechnologyandcir46783.2024.10631507](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631507) | ✓ |
| 2023 | CICC | 孙楠 | A 0.69-Noise-Efficiency-Factor 4 x-Current-Reuse Dynamic Comparator with A Stacking FIA | [10.1109/cicc57935.2023.10121319](https://doi.org/10.1109/cicc57935.2023.10121319) | ✓ |
| 2023 | CICC | Makinwa | A 13.56MHz Fully Integrated 91.8% Efficiency Single-Stage Dual-Output Regulating Voltage Doubler for Biomedical Wireless Power Transfer | [10.1109/cicc57935.2023.10121186](https://doi.org/10.1109/cicc57935.2023.10121186) | ✓ |
| 2023 | CICC | 孙楠 | A 1GS/s6-Core Programmable A/D Converter Array Supporting Architecture Restructuring and Multitasking | [10.1109/cicc57935.2023.10121311](https://doi.org/10.1109/cicc57935.2023.10121311) | ✓ |
| 2023 | CICC | 孙楠 | A Fully-Dynamic kT/C-Noise-Canceled SAR ADC with Trimming-Free Dynamic Amplifier | [10.1109/cicc57935.2023.10121326](https://doi.org/10.1109/cicc57935.2023.10121326) | ✓ |
| 2023 | CICC | 孙楠 | An 80.2-to-89.1dB-SNDR 24k-to-200kHz-BW VCO-Based Synthesized ?S ADC with 105dB SFDR in 28-nm CMOS | [10.1109/cicc57935.2023.10121245](https://doi.org/10.1109/cicc57935.2023.10121245) | ✓ |
| 2023 | ESSCIRC | 孙楠 | A 0.021mm 2 92dB-SNDR 88kHz-BW Incremental Zoom ADC with 2 nd -order RT-DEM and Quiet Chopping | [10.1109/esscirc59616.2023.10268741](https://doi.org/10.1109/esscirc59616.2023.10268741) | ✓ |
| 2023 | ESSCIRC | 孙楠 | A 12b 1GS/s Pipelined ADC with Digital Background Calibration of Inter-stage Gain, Capacitor Mismatch, and Kick-back Errors | [10.1109/esscirc59616.2023.10268748](https://doi.org/10.1109/esscirc59616.2023.10268748) | ✓ |
| 2023 | ESSCIRC | 孙楠 | A 3.7mW 11b 1GS/s Time-Interleaved SAR ADC with Robust One-Stage Correlation-Based Background Timing-Skew Calibration | [10.1109/esscirc59616.2023.10268795](https://doi.org/10.1109/esscirc59616.2023.10268795) | ✓ |
| 2023 | ICCAD | Carusone | Design and Optimization of Low-Dropout Voltage Regulator Using Relational Graph Neural Network and Reinforcement Learning in Open-Source SKY130 Process | [10.1109/iccad57390.2023.10323720](https://doi.org/10.1109/iccad57390.2023.10323720) | ✓ |
| 2023 | ISSCC | 孙楠 | 17.5 A 10mW 10-ENOB 1GS/s Ring-Amp-Based Pipelined TI-SAR ADC with Split MDAC and Switched Reference Decoupling Capacitor | [10.1109/isscc42615.2023.10067475](https://doi.org/10.1109/isscc42615.2023.10067475) | ✓ |
| 2023 | ISSCC | Makinwa | 23.2 A 40A Shunt-Based Current Sensor with ±0.2% Gain Error from −40°C to 125°C and Self-Calibration | [10.1109/isscc42615.2023.10067304](https://doi.org/10.1109/isscc42615.2023.10067304) | ✓ |
| 2023 | ISSCC | Makinwa | 23.3 A 51A Hybrid Magnetic Current Sensor with a Dual Differential DC Servo Loop and 43mA rms Resolution in a 5MHz Bandwidth | [10.1109/isscc42615.2023.10067677](https://doi.org/10.1109/isscc42615.2023.10067677) | ✓ |
| 2023 | ISSCC | Makinwa | 23.5 A Sub-1V 810nW Capacitively-Biased BJT-Based Temperature Sensor with an Inaccuracy of ±0.15°C (3σ) from −55°C to 125°C | [10.1109/isscc42615.2023.10067695](https://doi.org/10.1109/isscc42615.2023.10067695) | ✓ |
| 2023 | ISSCC | Makinwa | 23.7 A BJT-Based Temperature Sensor with $\pm 0.1^{\circ}\mathrm{C}(3\sigma)$ Inaccuracy from -55°C to 125°C and a 0.85pJ.K 2 Resolution FoM Using Continuous-Time Readout | [10.1109/isscc42615.2023.10067457](https://doi.org/10.1109/isscc42615.2023.10067457) | ✓ |
| 2023 | ISSCC | Makinwa | 3.1 A 120.9dB DR, -111.2dB THD+N Digital-Input Capacitively-Coupled Chopper Class-D Audio Amplifier | [10.1109/isscc42615.2023.10067400](https://doi.org/10.1109/isscc42615.2023.10067400) | ✓ |
| 2023 | ISSCC | Makinwa | 30.3 A Bias-Flip Rectifier with a Duty-Cycle-Based MPPT Algorithm for Piezoelectric Energy Harvesting with 98% Peak MPPT Efficiency and 738% Energy-Extraction Enhancement | [10.1109/isscc42615.2023.10067284](https://doi.org/10.1109/isscc42615.2023.10067284) | ✓ |
| 2023 | ISSCC | Makinwa | A 0.01 mm 2 10MHz RC Frequency Reference with a 1-Point On-Chip-Trimmed Inaccuracy of $\boldsymbol{\pm 0.28\%}$ from $\boldsymbol{-45^{\mathrm{o}}\mathrm{C}}$ to $\boldsymbol{125^{\mathrm{o}}\mathrm{C}}$ in 0.18μm CMOS | [10.1109/isscc42615.2023.10067530](https://doi.org/10.1109/isscc42615.2023.10067530) | ✓ |
| 2023 | JSSC | 孙楠 | A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor | [10.1109/jssc.2023.3307435](https://doi.org/10.1109/jssc.2023.3307435) | ✓ |
| 2023 | JSSC | Makinwa | A 120.9-dB DR Digital-Input Capacitively Coupled Chopper Class-D Audio Amplifier | [10.1109/jssc.2023.3318731](https://doi.org/10.1109/jssc.2023.3318731) | ✓ |
| 2023 | JSSC | 孙楠 | A 4-Bit Mixed-Signal MAC Macro With One-Shot ADC Conversion | [10.1109/jssc.2023.3269076](https://doi.org/10.1109/jssc.2023.3269076) | ✓ |
| 2023 | JSSC | 孙楠 | A Bandwidth-Adaptive Pipelined SAR ADC With Three-Stage Cascoded Floating Inverter Amplifier | [10.1109/jssc.2023.3268719](https://doi.org/10.1109/jssc.2023.3268719) | ✓ |
| 2023 | JSSC | Makinwa | A Compact 10-MHz RC Frequency Reference With a Versatile Temperature Compensation Scheme | [10.1109/jssc.2023.3322307](https://doi.org/10.1109/jssc.2023.3322307) | ✓ |
| 2023 | JSSC | Makinwa | A Hybrid Magnetic Current Sensor With a Dual Differential DC Servo Loop | [10.1109/jssc.2023.3307471](https://doi.org/10.1109/jssc.2023.3307471) | ✓ |
| 2023 | JSSC | Makinwa | A Hybrid Magnetic Current Sensor With a Multiplexed Ripple-Reduction Loop | [10.1109/jssc.2023.3273389](https://doi.org/10.1109/jssc.2023.3273389) | ✓ |
| 2023 | JSSC | Makinwa | A Sub-1 V Capacitively Biased BJT-Based Temperature Sensor With an Inaccuracy of ±0.15 °C (3σ) From—55 °C to 125 °C | [10.1109/jssc.2023.3308554](https://doi.org/10.1109/jssc.2023.3308554) | ✓ |
| 2023 | JSSC | 孙楠 | An In-Memory-Computing Charge-Domain Ternary CNN Classifier | [10.1109/jssc.2023.3238725](https://doi.org/10.1109/jssc.2023.3238725) | ✓ |
| 2023 | TCAS-I | 孙楠 | A 16-Bit 4.0-GS/s Calibration-Free 65 nm DAC Achieving >70 dBc SFDR and < −80 dBc IM3 Up to 1 GHz With Enhanced Constant-Switching-Activity Data-Weighted-Averaging | [10.1109/tcsi.2023.3242658](https://doi.org/10.1109/tcsi.2023.3242658) | ✓ |
| 2023 | TCAS-I | 孙楠 | A Power-Efficient 13-Tap FIR Filter and an IIR Filter Embedded in a 10-Bit SAR ADC | [10.1109/tcsi.2023.3260085](https://doi.org/10.1109/tcsi.2023.3260085) | ✓ |
| 2023 | VLSI | 孙楠 | A 26.4mW, 18.6MS/s Image Reconstruction Processor for IoT Compressive Sensing | [10.23919/vlsitechnologyandcir57934.2023.10185357](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185357) | ✓ |
| 2023 | VLSI | 孙楠 | A 5.6-89.9TOPS/W Heterogeneous Computing-in-Memory SoC with High-Utilization Producer-Consumer Architecture and High-Frequency Read-Free CIM Macro | [10.23919/vlsitechnologyandcir57934.2023.10185315](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185315) | ✓ |
| 2023 | VLSI | Makinwa | A 6GHz Multi-Path Multi-Frequency Chopping CTΔΣ Modulator achieving 122dBFS SFDR from 150kHz to 120MHz BW | [10.23919/vlsitechnologyandcir57934.2023.10185356](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185356) | ✓ |
| 2023 | VLSI | Makinwa | A 720 nW Current Sensor with 0-to-15 V Input Common-Mode Range and ±0.5% Gain Error from −40 to 85 °C | [10.23919/vlsitechnologyandcir57934.2023.10185309](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185309) | ✓ |
| 2022 | A-SSCC | 孙楠 | A 78.6 dB-SNDR 520mVpp-full-scale 620MΩ-Zin 105dBCMRR VCO-based Sensor Readout Circuit Using FVF-Based Gm-Input Structure | [10.1109/a-sscc56115.2022.9980716](https://doi.org/10.1109/a-sscc56115.2022.9980716) | ✓ |
| 2022 | CICC | 孙楠 | A 0.37mm 2 250kHz-BW 95dB-SNDR CTDSM with Low-Cost 2 nd -order Vector-Quantizer DEM | [10.1109/cicc53496.2022.9772865](https://doi.org/10.1109/cicc53496.2022.9772865) | ✓ |
| 2022 | CICC | Carusone | A 112 Gb/s -8.2 dBm Sensitivity 4-PAM Linear TIA in 16nm CMOS with Co-Packaged Photodiodes | [10.1109/cicc53496.2022.9772827](https://doi.org/10.1109/cicc53496.2022.9772827) | ✓ |
| 2022 | ESSCIRC | Makinwa | A 590 µW, 106.6 dB SNDR, 24 kHz BW Continuous-Time Zoom ADC with a Noise-Shaping 4-bit SAR ADC | [10.1109/esscirc55480.2022.9911295](https://doi.org/10.1109/esscirc55480.2022.9911295) | ✓ |
| 2022 | ISCAS | 孙楠 | A Fast Converging Correlation-Based Background Timing Skew Calibration Technique by Digital Windowing for Time-Interleaved ADCs | [10.1109/iscas48785.2022.9937769](https://doi.org/10.1109/iscas48785.2022.9937769) | ✓ |
| 2022 | ISCAS | 孙楠 | A Second-Order VCO-Based ΔΣ ADC with Fully Digital Feedback Summation | [10.1109/iscas48785.2022.9937991](https://doi.org/10.1109/iscas48785.2022.9937991) | ✓ |
| 2022 | ISSCC | Makinwa | A -91 dB THD+N Resistor-Less Class-D Piezoelectric Speaker Driver Using a Dual Voltage/ Current Feedback for LC Resonance Damping | [10.1109/isscc42614.2022.9731736](https://doi.org/10.1109/isscc42614.2022.9731736) | ✓ |
| 2022 | ISSCC | 孙楠 | A 0.004mm 2 200MS/S Pipelined SAR ADC with kT/C Noise Cancellation and Robust Ring-Amp | [10.1109/isscc42614.2022.9731599](https://doi.org/10.1109/isscc42614.2022.9731599) | ✓ |
| 2022 | ISSCC | 孙楠 | A 0.014mm 2 10kHz-BW Zoom-Incremental-Counting ADC Achieving 103dB SNDR and 100dB Full-Scale CMRR | [10.1109/isscc42614.2022.9731742](https://doi.org/10.1109/isscc42614.2022.9731742) | ✓ |
| 2022 | ISSCC | Makinwa | A 121.4dB DR, -109.8dB THD+N Capacitively-Coupled Chopper Class-D Audio Amplifier | [10.1109/isscc42614.2022.9731737](https://doi.org/10.1109/isscc42614.2022.9731737) | ✓ |
| 2022 | ISSCC | Makinwa | A MEMS Coriolis-Based Mass-Flow-to-Digital Converter with $100\mu\mathrm{g}/\mathrm{h}/\surd\text{Hz}$ Noise i Floor and Zero Stability of $\pm$ 0.35mg/h | [10.1109/isscc42614.2022.9731704](https://doi.org/10.1109/isscc42614.2022.9731704) | ✓ |
| 2022 | ISSCC | Makinwa | A ±25A Versatile Shunt-Based Current Sensor with 10kHz Bandwidth and ±0.25% Gain Error from -40°C to 85°C Using 2-Current Calibration | [10.1109/isscc42614.2022.9731777](https://doi.org/10.1109/isscc42614.2022.9731777) | ✓ |
| 2022 | JSSC | Makinwa | A 0.9-V 28-MHz Highly Digital CMOS Dual-RC Frequency Reference With ±200 ppm Inaccuracy From −40 °C to 85 °C | [10.1109/jssc.2021.3135939](https://doi.org/10.1109/jssc.2021.3135939) | ✓ |
| 2022 | JSSC | Makinwa | A 121.4-dB DR Capacitively Coupled Chopper Class-D Audio Amplifier | [10.1109/jssc.2022.3207907](https://doi.org/10.1109/jssc.2022.3207907) | ✓ |
| 2022 | JSSC | Makinwa | A 16 MHz CMOS RC Frequency Reference With ±90 ppm Inaccuracy From −45 °C to 85 °C | [10.1109/jssc.2022.3142662](https://doi.org/10.1109/jssc.2022.3142662) | ✓ |
| 2022 | JSSC | Makinwa | A MEMS Coriolis-Based Mass-Flow-to-Digital Converter for Low Flow Rate Sensing | [10.1109/jssc.2022.3210003](https://doi.org/10.1109/jssc.2022.3210003) | ✓ |
| 2022 | JSSC | Makinwa | A Versatile ±25-A Shunt-Based Current Sensor With ±0.25% Gain Error From −40 °C to 85 °C | [10.1109/jssc.2022.3204520](https://doi.org/10.1109/jssc.2022.3204520) | ✓ |
| 2022 | JSSC | Makinwa | A −121.5-dB THD Class-D Audio Amplifier With 49-dB LC Filter Nonlinearity Suppression | [10.1109/jssc.2021.3125526](https://doi.org/10.1109/jssc.2021.3125526) | ✓ |
| 2022 | JSSC | Makinwa | A −91 dB THD+N, Class-D Piezoelectric Speaker Driver Using Dual Voltage/Current Feedback for Resistor-Less LC Resonance Damping | [10.1109/jssc.2022.3207386](https://doi.org/10.1109/jssc.2022.3207386) | ✓ |
| 2022 | JSSC | Makinwa | An Auto-Zero-Stabilized Voltage Buffer With a Quiet Chopping Scheme and Constant Sub-pA Input Current | [10.1109/jssc.2021.3127462](https://doi.org/10.1109/jssc.2021.3127462) | ✓ |
| 2022 | TCAD | 孙楠 | An Efficient Analog Circuit Sizing Method Based on Machine Learning Assisted Global Optimization | [10.1109/tcad.2021.3081405](https://doi.org/10.1109/tcad.2021.3081405) | ✓ |
| 2022 | TCAS-I | 孙楠 | A 10-bit 100-MS/s SAR ADC With Always-On Reference Ripple Cancellation | [10.1109/tcsi.2022.3184010](https://doi.org/10.1109/tcsi.2022.3184010) | ✓ |
| 2022 | VLSI | Makinwa | A 210nW BJT-based Temperature Sensor with an Inaccuracy of ±0.15°C (3σ) from −15°C to 85°C | [10.1109/vlsitechnologyandcir46769.2022.9830266](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830266) | ✓ |
| 2021 | CICC | 孙楠 | An 81.5dB-DR 1.25MHz-BW VCO-Based CT ΔΣ ADC with Double-PFD Quantizer | [10.1109/cicc51472.2021.9431499](https://doi.org/10.1109/cicc51472.2021.9431499) | ✓ |
| 2021 | CICC | 孙楠 | An In-Memory-Computing Charge-Domain Ternary CNN Classifier | [10.1109/cicc51472.2021.9431398](https://doi.org/10.1109/cicc51472.2021.9431398) | ✓ |
| 2021 | CICC | 孙楠 | MAGICAL 1.0: An Open-Source Fully-Automated AMS Layout Synthesis Framework Verified With a 40-nm 1GS/s Δ∑ ADC | [10.1109/cicc51472.2021.9431521](https://doi.org/10.1109/cicc51472.2021.9431521) | ✓ |
| 2021 | CICC | Pilawa-Podgurski | Quad Gate-Driver Controller with Start-Up and Shutdown for Cascaded Resonant Switched-Capacitor Converter | [10.1109/cicc51472.2021.9431571](https://doi.org/10.1109/cicc51472.2021.9431571) | ✓ |
| 2021 | ESSCIRC | 孙楠 | A 16-Bit 4.0-GS/s Calibration-Free 65nm DAC with >70dBc SFDR and <-80dBc IM3 up to 1GHz Using Constant-Activity Element Switching | [10.1109/esscirc53450.2021.9567883](https://doi.org/10.1109/esscirc53450.2021.9567883) | ✓ |
| 2021 | ISCAS | Carusone | Pre-FEC and Post-FEC BER as Criteria for Optimizing Wireline Transceivers | [10.1109/iscas51556.2021.9401125](https://doi.org/10.1109/iscas51556.2021.9401125) | ✓ |
| 2021 | ISSCC | 孙楠 | 10.4 A 3.7mW 12.5MHz 81dB-SNDR 4th-Order CTDSM with Single-OTA and 2nd-Order NS-SAR | [10.1109/isscc42613.2021.9366023](https://doi.org/10.1109/isscc42613.2021.9366023) | ✓ |
| 2021 | ISSCC | 孙楠 | 15.2 A 2.75-to-75.9TOPS/W Computing-in-Memory NN Processor Supporting Set-Associate Block-Wise Zero Skipping and Ping-Pong CIM with Simultaneous Computation and Weight Updating | [10.1109/isscc42613.2021.9365958](https://doi.org/10.1109/isscc42613.2021.9365958) | ✓ |
| 2021 | ISSCC | 孙楠 | 27.1 A 250kHz-BW 93dB-SNDR 4 th -Order Noise-Shaping SAR Using Capacitor Stacking and Dynamic Buffering | [10.1109/isscc42613.2021.9366008](https://doi.org/10.1109/isscc42613.2021.9366008) | ✓ |
| 2021 | ISSCC | 孙楠 | 27.4 A 0.4-to-40MS/s 75.7dB-SNDR Fully Dynamic Event-Driven Pipelined ADC with 3-Stage Cascoded Floating Inverter Amplifier | [10.1109/isscc42613.2021.9365753](https://doi.org/10.1109/isscc42613.2021.9365753) | ✓ |
| 2021 | ISSCC | 孙楠 | 27.7 A 79dB-SNDR 167dB-FoM Bandpass ΔΣ ADC Combining N-Path Filter with Noise-Shaping SAR | [10.1109/isscc42613.2021.9365962](https://doi.org/10.1109/isscc42613.2021.9365962) | ✓ |
| 2021 | ISSCC | Makinwa | 31.2 A 0.9V 28MHz Dual-RC Frequency Reference with 5pJ/Cycle and ±200 ppm Inaccuracy from -40°C to 85°C | [10.1109/isscc42613.2021.9366021](https://doi.org/10.1109/isscc42613.2021.9366021) | ✓ |
| 2021 | ISSCC | Makinwa | 31.3 A 0.14mm 2 16MHz CMOS RC Frequency Reference with a 1-Point Trimmed Inaccuracy of ±400ppm from -45°C to 85°C | [10.1109/isscc42613.2021.9365795](https://doi.org/10.1109/isscc42613.2021.9365795) | ✓ |
| 2021 | ISSCC | Makinwa | 31.4 A Chopper-Stabilized Amplifier with -107dB IMD and 28dB Suppression of Chopper-Induced IMD | [10.1109/isscc42613.2021.9365790](https://doi.org/10.1109/isscc42613.2021.9365790) | ✓ |
| 2021 | ISSCC | Makinwa | 5.3 A Highly Digital 2210μm 2 Resistor-Based Temperature Sensor with a 1-Point Trimmed Inaccuracy of ± 1.3 ° C (3 σ) from -55 ° C to 125 ° C in 65nm CMOS | [10.1109/isscc42613.2021.9365995](https://doi.org/10.1109/isscc42613.2021.9365995) | ✓ |
| 2021 | ISSCC | Makinwa | 5.4 A Hybrid Thermal-Diffusivity/Resistor-Based Temperature Sensor with a Self-Calibrated Inaccuracy of ±0.25° C(3 Σ) from -55°C to 125°C | [10.1109/isscc42613.2021.9366032](https://doi.org/10.1109/isscc42613.2021.9366032) | ✓ |
| 2021 | ISSCC | Makinwa | 5.6 A 25A Hybrid Magnetic Current Sensor with 64mA Resolution, 1.8MHz Bandwidth, and a Gain Drift Compensation Scheme | [10.1109/isscc42613.2021.9365767](https://doi.org/10.1109/isscc42613.2021.9365767) | ✓ |
| 2021 | ISSCC | Makinwa | 5.7 A MEMS Coriolis Mass Flow Sensor with 300 μ g/h/√Hz Resolution and ± 0.8mg/h Zero Stability | [10.1109/isscc42613.2021.9365946](https://doi.org/10.1109/isscc42613.2021.9365946) | ✓ |
| 2021 | JSSC | Makinwa | A 10 fJ·K 2 Wheatstone Bridge Temperature Sensor With a Tail-Resistor-Linearized OTA | [10.1109/jssc.2020.3018164](https://doi.org/10.1109/jssc.2020.3018164) | ✓ |
| 2021 | JSSC | Makinwa | A 200- μ W Interface for High-Resolution Eddy-Current Displacement Sensors | [10.1109/jssc.2020.3044027](https://doi.org/10.1109/jssc.2020.3044027) | ✓ |
| 2021 | JSSC | Makinwa | A 440-μW, 109.8-dB DR, 106.5-dB SNDR Discrete-Time Zoom ADC With a 20-kHz BW | [10.1109/jssc.2020.3044896](https://doi.org/10.1109/jssc.2020.3044896) | ✓ |
| 2021 | JSSC | 孙楠 | A 51-pJ/Pixel 33.7-dB PSNR 4× Compressive CMOS Image Sensor With Column-Parallel Single-Shot Compressive Sensing | [10.1109/jssc.2021.3071875](https://doi.org/10.1109/jssc.2021.3071875) | ✓ |
| 2021 | JSSC | 孙楠 | A 74.5-dB Dynamic Range 10-MHz BW CT-ΔΣ ADC With Distributed-Input VCO and Embedded Capacitive- π Network in 40-nm CMOS | [10.1109/jssc.2020.3012623](https://doi.org/10.1109/jssc.2020.3012623) | ✓ |
| 2021 | JSSC | 孙楠 | A 77.1-dB-SNDR 6.25-MHz-BW Pipeline SAR ADC With Enhanced Interstage Gain Error Shaping and Quantization Noise Shaping | [10.1109/jssc.2020.3038914](https://doi.org/10.1109/jssc.2020.3038914) | ✓ |
| 2021 | JSSC | 孙楠 | A 90-dB-SNDR Calibration-Free Fully Passive Noise-Shaping SAR ADC With 4× Passive Gain and Second-Order DAC Mismatch Error Shaping | [10.1109/jssc.2021.3087661](https://doi.org/10.1109/jssc.2021.3087661) | ✓ |
| 2021 | JSSC | Makinwa | A Fill-In Technique for Robust IMD Suppression in Chopper Amplifiers | [10.1109/jssc.2021.3107350](https://doi.org/10.1109/jssc.2021.3107350) | ✓ |
| 2021 | JSSC | 孙楠 | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | [10.1109/jssc.2021.3072034](https://doi.org/10.1109/jssc.2021.3072034) | ✓ |
| 2021 | JSSC | Makinwa | A High-Linearity and Low-EMI Multilevel Class-D Amplifier | [10.1109/jssc.2020.3043815](https://doi.org/10.1109/jssc.2020.3043815) | ✓ |
| 2021 | JSSC | Makinwa | A Self-Calibrated Hybrid Thermal-Diffusivity/Resistor-Based Temperature Sensor | [10.1109/jssc.2021.3094166](https://doi.org/10.1109/jssc.2021.3094166) | ✓ |
| 2021 | TCAS-I | 孙楠 | Portable CMOS NMR System With 50-kHz IF, 10-μs Dead Time, and Frequency Tracking | [10.1109/tcsi.2021.3107286](https://doi.org/10.1109/tcsi.2021.3107286) | ✓ |
| 2021 | TCAS-II | Carusone | Peak-SNR Analysis of CMOS TDCs for SPAD-Based TCSPC 3D Imaging Applications | [10.1109/tcsii.2020.3023631](https://doi.org/10.1109/tcsii.2020.3023631) | ✓ |
| 2021 | VLSI | Makinwa | A ±2A/15A Current Sensor with 1.4 μA Supply Current and ±0.35%/0.6% Gain Error From −40 to 85°C using an Analog Temperature-Compensation Scheme | [10.23919/vlsicircuits52068.2021.9492361](https://doi.org/10.23919/vlsicircuits52068.2021.9492361) | ✓ |
| 2021 | VLSI | Makinwa | A −121.5 dB THD Class-D Audio Amplifier with 49 dB Suppression of LC Filter Nonlinearity and Robust to +/−30% LC Filter Spread | [10.23919/vlsicircuits52068.2021.9492441](https://doi.org/10.23919/vlsicircuits52068.2021.9492441) | ✓ |
