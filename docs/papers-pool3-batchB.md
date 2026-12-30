# 芯谱扩论文覆盖第三圈批次 B（Durgin / Arbabian / Abidi / Galton）

日期：2026-12-30。基线 commit fe12fd2（7,653 学者 / 2,600 论文）。本批只写 `data/papers_extra_pool3B.csv` 与本文件，未改主表/graph/site，未 commit/push。方法照 `docs/papers-pool2-batchA.md`。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 ≥2.5 秒（主查询/container 定向 2.6 秒，机构补充 3 秒，逐 DOI 复核 3 秒、遇 429 后降至 4 秒），未批量抓 Google Scholar。每位 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- 主查询精确匹配：Durgin 67 篇（末位第 138 位）、Arbabian 50 篇（末位第 98 位）、Abidi 14 篇（同名稀释、散布至第 874 位）、Galton 14 篇（末位第 173 位）。
- 召回补充：container 定向共 27 组（Durgin 6：TMTT/RFIC/ISCAS/TCAS/JSSC/TED；Arbabian 6：ISSCC/JSSC/RFIC/VLSI/ESSCIRC/CICC；Abidi 9：ISSCC/JSSC/CICC/RFIC/TCAS/ESSCIRC/VLSI/A-SSCC/ISCAS；Galton 6：JSSC/TCAS/CICC/ISSCC/VLSI/ESSCIRC，`query.author`+`query.container-title`，rows=300），新增候选 0。因 Abidi 稀释最重，再加机构/类型补充 6 组（Abidi：UCLA 机构、Broadcom 机构、`type:journal-article`；Galton：UCSD 机构；Durgin：Georgia Tech 机构；Arbabian：Stanford 机构，rows=1000），新增候选 0。
- venue 口径：container-title 归一至 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC 优先于 ISSCC，VLSI 认 VLSI Technology and Circuits / VLSI Circuits，VLSI-DAT/VLSI-SoC 不计，ESSERC 计 ESSCIRC。
- 目标作者精确匹配（given 首词 + family）。消歧：Arbabian 候选机构均为 Stanford、合著圈连续（So/Zhang/Singhvi/Murmann 等）；Abidi 机构 UCLA/Broadcom、合著圈 Darabi/Shi/Leng/Mundlapudi 连续；Galton 机构 UC San Diego、合著圈 Helal/Eissa/Alvarez-Fontecilla 及 UCSD 神经接口组（Le/Dayeh/Hall）连续；三人均无同名存疑篇。排除 editorial/tutorial/short-course/综述邀请等非研究论文。
- 查重对照：`data/graph.json` papers（2,600）+ `data/papers_extra.csv`（1,331 行）+ `data/cache/metadata.jsonl`（2,003 行，seed_title/work.title/work.doi），既有 DOI 2,492 个、归一标题 2,843 条（去 ISSCC session 编号前缀）；模糊查重 token 预筛 + difflib ≥0.90，命中 0。
- topic 按标题关键词与批次 2A 顺序：wireline/optical → PLL → sensor/reference → ADC/DAC → power → transceiver/RF → digital/EDA → device → VCO/oscillator → analog/mixed-signal；超声成像/传感/神经接口归 sensor/reference，超声供能 relay 归 power。
- 注：Abidi 单作者 TCAS-I 2025「The T-Coil Circuit Demystified」（vol.72, pp.4469-4480）标题带阐释性，但 Crossref 类型为 journal-article、无 tutorial/review 标记，按既往批次「标题标记者剔除」口径保留为分析性研究论文，特此标注供协调者复核。

## 限流与复核

- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核标题/container/年份/作者顺序：**30/30 全部 200 且与候选一致，0 不一致，待复核 0**。
- 429 情况：container 定向轮 2 次、机构补充轮 1 次、逐 DOI 复核轮 4 次，每次硬停冷却约 4 分钟后降速续跑，未绕限流、未轰炸。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（去 DOI 重复）：**35 篇**；入选 CSV：**30 篇**。批次内 DOI 无重复，与对照集 DOI/归一标题无重叠。
- Gregory D. Durgin：候选 0，入选 0，剔除 0。其 2021-2026 精确匹配 67 篇主力 venue 为 IEEE Journal of Radio Frequency Identification（15）、IEEE RFID 会议、WiSEE、ORSS 等，均不在顶会顶刊口径内；TMTT/RFIC/ISCAS/TCAS/JSSC/TED container 定向与 Georgia Tech 机构补充均 0 命中。
- Amin Arbabian：候选 14，入选 14（venue JSSC 4、ISSCC 3、RFIC 2、ESSCIRC 1、ISCAS 1、TCAS-I 1、TCAS-II 1、VLSI 1；年份 2025 1、2024 1、2023 2、2022 6、2021 4），剔除 0。
- Asad A. Abidi：候选 10，入选 7（venue TCAS-I 3、JSSC 2、CICC 1、RFIC 1；年份 2025 1、2023 1、2022 2、2021 3），剔除 3。
  - 剔除[非研究/tutorial] A Tutorial on Systematic Design of CMOS A/D Converters: Illustrated by a 10 b, 500 MS/s SAR ADC with 2 GHz RBW（10.1109/esscirc53450.2021.9567842）
  - 剔除[DOI已有] A Sub-100MHz Reference-Driven 25-to-28GHz Fractional-N PLL with −250dB FoM（10.1109/isscc42614.2022.9731628）
  - 剔除[DOI已有] A Harmonic-Mixing PLL Architecture for Millimeter-Wave Application（10.1109/jssc.2022.3209614）
- Ian Galton：候选 11，入选 9（venue TCAS-I 4、JSSC 3、CICC 2；年份 2025 3、2024 2、2023 1、2022 2、2021 1），剔除 2。
  - 剔除[DOI已有] A Time Amplifier Assisted Frequency-to-Digital Converter Based Digital Fractional-<i>N</i> PLL（10.1109/jssc.2020.3048650）
  - 剔除[DOI已有] Delta-Sigma FDC Enhancements for FDC-Based Digital Fractional-<i>N</i> PLLs（10.1109/tcsi.2020.3040346）

- venue 分布：JSSC 9、TCAS-I 8、CICC 3、ISSCC 3、RFIC 3、ESSCIRC 1、ISCAS 1、TCAS-II 1、VLSI 1。
- 年份分布：2025 5、2024 3、2023 4、2022 10、2021 8。
- topic 分布：transceiver/RF 9、sensor/reference 6、ADC/DAC 5、power 5、PLL 3、analog/mixed-signal 2。

## 作者名归一

共 7 处（与图内 canonical 名对齐，均有同组合著证据）：
- Drew A. Hall → Drew Hall（3 处）
- Angad S. Rekhi → Angad Rekhi（1 处）
- Asad Abidi → Asad A. Abidi（1 处）
- Sraavan Mundlapudi → Sraavan R. Mundlapudi（1 处）
- Shadi A. Dayeh → Shadi Dayeh（1 处）

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2025 | CICC | Galton | A Scalable 256-Channel 12-mA 0.06%-Current-Mismatch 22-V Neurostimulator with Real-Time Current Calibration and Compliance Monitoring | [10.1109/cicc63670.2025.10983608](https://doi.org/10.1109/cicc63670.2025.10983608) | ✓ |
| 2025 | JSSC | Galton | A 2.5–20 kS/s In-Pixel Direct Digitization ECoG Front End With Submillisecond Stimulation Artifact Recovery | [10.1109/jssc.2024.3508544](https://doi.org/10.1109/jssc.2024.3508544) | ✓ |
| 2025 | JSSC | Arbabian | A W-Band TX/RX Chipset With 2.4-GHz LO Synchronization Enabling Full Scalability for FMCW Radar | [10.1109/jssc.2024.3514667](https://doi.org/10.1109/jssc.2024.3514667) | ✓ |
| 2025 | TCAS-I | Galton | Enhanced ISI Analysis and Fast Circuit Simulation of High-Speed Current-Steering DACs | [10.1109/tcsi.2024.3524949](https://doi.org/10.1109/tcsi.2024.3524949) | ✓ |
| 2025 | TCAS-I | Abidi | The T-Coil Circuit Demystified | [10.1109/tcsi.2024.3524127](https://doi.org/10.1109/tcsi.2024.3524127) | ✓ |
| 2024 | CICC | Galton | A 2.5-20kSps in-Pixel Direct Digitization Front-End for ECoG with In-Stimulation Recording | [10.1109/cicc60959.2024.10529096](https://doi.org/10.1109/cicc60959.2024.10529096) | ✓ |
| 2024 | ISSCC | Arbabian | 6.1 12Mb/s 4×4 Ultrasound MIMO Relay with Wireless Power and Communication for Neural Interfaces | [10.1109/isscc49657.2024.10454377](https://doi.org/10.1109/isscc49657.2024.10454377) | ✓ |
| 2024 | TCAS-I | Galton | A Duty-Cycle-Error-Immune Reference Frequency Doubling Technique for Fractional-<i>N</i> Digital PLLs | [10.1109/tcsi.2024.3439210](https://doi.org/10.1109/tcsi.2024.3439210) | ✓ |
| 2023 | ISSCC | Arbabian | 18.1 A W-Band Transceiver Array with 2.4GHz LO Synchronization Enabling Full Scalability for FMCW Radar | [10.1109/isscc42615.2023.10067317](https://doi.org/10.1109/isscc42615.2023.10067317) | ✓ |
| 2023 | RFIC | Arbabian | A W-Band Spillover-Tolerant Mixer-First Receiver for FMCW Radars | [10.1109/rfic54547.2023.10186120](https://doi.org/10.1109/rfic54547.2023.10186120) | ✓ |
| 2023 | TCAS-I | Galton | Adaptive Cancellation of Inter-Symbol Interference in High-Speed Continuous-Time DACs | [10.1109/tcsi.2023.3301714](https://doi.org/10.1109/tcsi.2023.3301714) | ✓ |
| 2023 | TCAS-I | Abidi | Second-Order Transimpedance Amplifiers in Mixer-First Receivers: Design for Optimum Blocker Tolerance | [10.1109/tcsi.2023.3244925](https://doi.org/10.1109/tcsi.2023.3244925) | ✓ |
| 2022 | ESSCIRC | Arbabian | A 56 GS/s 8-bit 0.011 mm<sup>2</sup> 4x Delta-Interleaved Switched-Capacitor DAC in 16nm FinFET CMOS | [10.1109/esscirc55480.2022.9911426](https://doi.org/10.1109/esscirc55480.2022.9911426) | ✓ |
| 2022 | ISCAS | Arbabian | Dynamic Tuning of Sensitivity and Bandwidth of High-Q Transducers via Nested Phase Modulations | [10.1109/iscas48785.2022.9937917](https://doi.org/10.1109/iscas48785.2022.9937917) | ✓ |
| 2022 | ISSCC | Arbabian | An Electronically Tunable Multi-Frequency Air-Coupled CMUT Receiver Array with sub-100µPa Minimum Detectable Pressure Achieving a 28kb/s Wireless Uplink Across a Water-Air Interface | [10.1109/isscc42614.2022.9731648](https://doi.org/10.1109/isscc42614.2022.9731648) | ✓ |
| 2022 | JSSC | Galton | An ISI Scrambling Technique for Dynamic Element Matching Current-Steering DACs | [10.1109/jssc.2021.3085587](https://doi.org/10.1109/jssc.2021.3085587) | ✓ |
| 2022 | JSSC | Arbabian | An RF-Ultrasound Relay for Adaptive Wireless Powering Across Tissue Interfaces | [10.1109/jssc.2022.3171233](https://doi.org/10.1109/jssc.2022.3171233) | ✓ |
| 2022 | JSSC | Abidi | Design and Analysis of an Electrical Balance Duplexer With Independent and Concurrent Dual-Band TX-RX Isolation | [10.1109/jssc.2021.3135509](https://doi.org/10.1109/jssc.2021.3135509) | ✓ |
| 2022 | JSSC | Abidi | Envelope Tracking Supply Modulator with Trellis-Search-Based Switching and 160-MHz Capability | [10.1109/jssc.2021.3128394](https://doi.org/10.1109/jssc.2021.3128394) | ✓ |
| 2022 | JSSC | Arbabian | Multi-Watt-Level 4.9-GHz Silicon Power Amplifier for Portable Thermoacoustic Imaging | [10.1109/jssc.2022.3149910](https://doi.org/10.1109/jssc.2022.3149910) | ✓ |
| 2022 | TCAS-I | Galton | DTC Linearization via Mismatch-Noise Cancellation for Digital Fractional-<i>N</i> PLLs | [10.1109/tcsi.2022.3200047](https://doi.org/10.1109/tcsi.2022.3200047) | ✓ |
| 2022 | TCAS-II | Arbabian | A Thermoacoustic Imaging System for Noninvasive and Nondestructive Root Phenotyping | [10.1109/tcsii.2022.3159448](https://doi.org/10.1109/tcsii.2022.3159448) | ✓ |
| 2021 | CICC | Abidi | Envelope-Tracking Supply Modulator with Trellis Search-Based Switching and 160MHz Capability | [10.1109/cicc51472.2021.9431477](https://doi.org/10.1109/cicc51472.2021.9431477) | ✓ |
| 2021 | JSSC | Arbabian | A 2✖ Time-Interleaved 28-GS/s 8-Bit 0.03-mm <sup>2</sup> Switched-Capacitor DAC in 16-nm FinFET CMOS | [10.1109/jssc.2021.3057608](https://doi.org/10.1109/jssc.2021.3057608) | ✓ |
| 2021 | JSSC | Galton | Spectral Breathing and Its Mitigation in Digital Fractional-<i>N</i> PLLs | [10.1109/jssc.2021.3074814](https://doi.org/10.1109/jssc.2021.3074814) | ✓ |
| 2021 | RFIC | Abidi | An Electrical Balance Duplexer for FDD Radios that Isolates TX from RX Independently in Two Bands | [10.1109/rfic51843.2021.9490459](https://doi.org/10.1109/rfic51843.2021.9490459) | ✓ |
| 2021 | RFIC | Arbabian | Portable Thermoacoustic Imaging for Biometric Authentication using a 37.3 dBm peak Psat 4.9 GHz Power Amplifier in 55nm BiCMOS | [10.1109/rfic51843.2021.9490497](https://doi.org/10.1109/rfic51843.2021.9490497) | ✓ |
| 2021 | TCAS-I | Abidi | Approximate Equivalent Circuits to Understand Tradeoffs in Geometry of On-Chip Inductors | [10.1109/tcsi.2020.3047987](https://doi.org/10.1109/tcsi.2020.3047987) | ✓ |
| 2021 | TCAS-I | Arbabian | CRADLE: Combined RF/Acoustic Detection and Localization of Passive Tags | [10.1109/tcsi.2021.3064990](https://doi.org/10.1109/tcsi.2021.3064990) | ✓ |
| 2021 | VLSI | Arbabian | An RF-Ultrasound Relay for Powering Deep Implants Across Air-Tissue Interfaces with a Multi-Output Regulating Rectifier and Ultrasound Beamforming | [10.23919/vlsicircuits52068.2021.9492509](https://doi.org/10.23919/vlsicircuits52068.2021.9492509) | ✓ |
