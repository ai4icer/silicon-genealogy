# 芯谱扩论文覆盖批次 D（中国组：任俊彦 / 陈文华 / 康凯 / 王华）

日期：2026-12-30。仓库基线 commit f994438（graph papers 1,903）。本批只写 `data/papers_extra_pool2D.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **复核状态警告（合并前必读）**：逐 DOI 复核被 Crossref 429 持续限流阻断（见「限流与复核」）。CSV 共 225 篇，其中 82 篇已逐 DOI 复核且与候选一致；其余 143 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，入选清单中标「待补」。合并入主表前应先补完待补篇的逐 DOI 复核，不一致者剔除。

## 方法

- Crossref `api.crossref.org/works` 顺序查询、间隔 ≥2.2 秒，未批量抓 Google Scholar（仅定向检索核实合著圈，见消歧节）。每位学者 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- 召回补充（主查询精确命中散布至第 974–999 位、顶会顶刊召回明显截断，如 Kai Kang 主查询仅 6 篇、Hua Wang 仅 13 篇）：每人加 `query.affiliation` 机构定向（Ren=Fudan University、Chen=Tsinghua University、Kang=University of Electronic Science and Technology of China、Wang=ETH Zurich 与 Georgia Institute of Technology 两查）、`offset=1000` 第二页、以及 container 定向 6 组（ISSCC/JSSC/VLSI/CICC/A-SSCC/TCAS 容器词，rows=300）。共 37 查，明细见下表。
- 过滤：container-title 归一为顶会顶刊规范名（ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；A-SSCC/ESSCIRC/ASP-DAC/TVLSI 长名优先判，VLSI 认 Symposium on VLSI Technology and Circuits，VLSI-DAT/VLSI-SoC 不计，沿批次 C 口径）；目标作者 given+family 精确匹配；排除 editorial/tutorial/guest editorial 等非研究论文。
- 同名消歧（四人均高同名风险，存疑不收）：入选须满足其一——(1) 目标作者本人机构署名命中本组机构（Ren=Fudan、Chen=Tsinghua、Kang=UESTC、Wang=ETH Zurich/Swiss Federal Institute of Technology/Georgia Institute of Technology）；(2) 无机构署名字段时，合著者含已知组内成员（强证据合著者 ≥1，或弱证据常见名 ≥2）。署名异机构且无已知合著者判同名剔除；无署名无已知合著判存疑不收（本批 0 篇，见下）。
- 查重对照集：`data/graph.json` papers 1,903 篇 + `data/papers_extra*.csv`（含 papers_extra.csv 629 篇及并行批次 poolA/B/C、pool2A/2C 文件）+ `data/cache/metadata.jsonl` seed_title/work.title/work.doi，归一化后既有 DOI 2,084 个、标题 2,357 条（标题归一含去 ISSCC session 编号前缀）。模糊查重 token 预筛 + difflib，阈值 0.90（入选最高相似度 0.674，无模糊剔除）。
- topic 按标题关键词规则分类（PLL→ADC/DAC→sensor/reference→VCO/oscillator→wireline/optical→transceiver/RF→power→digital/EDA→device，余 analog/mixed-signal）。CSV 按年份降序、venue、标题排序。

### 查询明细（返回 / 精确作者命中及排位 / 其中顶会顶刊）

| 查询 | 返回 | 精确命中 | 排位 | 顶会顶刊 |
|---|---:|---:|---|---:|
| Hua_Wang | 1000 | 392 | 2–981 | 13 |
| Hua_Wang_affETH | 1000 | 96 | 0–778 | 54 |
| Hua_Wang_affGT | 1000 | 65 | 0–992 | 25 |
| Hua_Wang_contASSCC | 300 | 58 | 0–282 | 51 |
| Hua_Wang_contCICC | 300 | 41 | 0–296 | 34 |
| Hua_Wang_contISSCC | 300 | 57 | 0–278 | 50 |
| Hua_Wang_contJSSC | 300 | 57 | 0–243 | 50 |
| Hua_Wang_contTCAS | 300 | 42 | 3–296 | 16 |
| Hua_Wang_contVLSI | 300 | 23 | 0–295 | 13 |
| Hua_Wang_off1000 | 1000 | 291 | 1–998 | 5 |
| Junyan_Ren | 1000 | 125 | 1–990 | 26 |
| Junyan_Ren_aff | 1000 | 83 | 0–333 | 22 |
| Junyan_Ren_contASSCC | 300 | 63 | 0–259 | 20 |
| Junyan_Ren_contCICC | 300 | 70 | 9–265 | 22 |
| Junyan_Ren_contISSCC | 300 | 65 | 0–285 | 20 |
| Junyan_Ren_contJSSC | 300 | 46 | 0–272 | 21 |
| Junyan_Ren_contTCAS | 300 | 44 | 0–95 | 26 |
| Junyan_Ren_contVLSI | 300 | 55 | 5–234 | 25 |
| Junyan_Ren_off1000 | 1000 | 11 | 26–637 | 2 |
| Kai_Kang | 1000 | 439 | 0–998 | 6 |
| Kai_Kang_aff | 1000 | 159 | 0–937 | 53 |
| Kai_Kang_contASSCC | 300 | 10 | 0–247 | 6 |
| Kai_Kang_contCICC | 300 | 32 | 30–294 | 14 |
| Kai_Kang_contISSCC | 300 | 10 | 0–282 | 6 |
| Kai_Kang_contJSSC | 300 | 9 | 0–239 | 6 |
| Kai_Kang_contTCAS | 300 | 38 | 0–299 | 19 |
| Kai_Kang_contVLSI | 300 | 43 | 85–287 | 20 |
| Kai_Kang_off1000 | 1000 | 228 | 1–999 | 19 |
| Wenhua_Chen | 1000 | 253 | 0–974 | 33 |
| Wenhua_Chen_aff | 1000 | 123 | 0–978 | 53 |
| Wenhua_Chen_contASSCC | 300 | 16 | 0–26 | 15 |
| Wenhua_Chen_contCICC | 300 | 39 | 0–267 | 29 |
| Wenhua_Chen_contISSCC | 300 | 16 | 0–19 | 15 |
| Wenhua_Chen_contJSSC | 290 | 16 | 0–33 | 15 |
| Wenhua_Chen_contTCAS | 300 | 47 | 0–289 | 37 |
| Wenhua_Chen_contVLSI | 300 | 24 | 150–297 | 16 |
| Wenhua_Chen_off1000 | 1000 | 92 | 34–985 | 12 |

## 限流与复核

- Crossref 429 多次硬停：首查即 429，冷却约 14 分钟后通（响应头限速 1/s）；container 定向与逐 DOI 复核阶段多次再遇 429，均硬停、冷却 5–10 分钟后降速续跑，未重试轰炸。VM 重启曾丢失 /tmp 抓取缓存，已全量重抓（37 查结果与重启前一致量级）。
- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核对标题/container/年份/作者顺序：已完成 82/225，全部 200 且四项与候选一致（不一致 0）；其余 143 篇因持续 429 暂缓，清单标「待补」。

## 消歧依据（逐人）

- **Junyan Ren 任俊彦（复旦）**：入选 27 篇中复旦署名 22 篇、靠已知合著 5 篇（Fan Ye / Shunli Ma / Chixiao Chen / Jincheng Zhang / Tianxiang Wu / Jingchao Lan 等复旦组）。同名剔除 1 篇：2024 TED 薄膜晶体管光电探测器，署名中科院宁波材料所（NIMTE），合著圈全异。
- **Wenhua Chen 陈文华（清华）**：入选 62 篇中清华署名 54 篇、靠已知合著 8 篇（Zhenghe Feng / Guansheng Lv / Xiaofan Chen / Xingcun Li / Shuyang Li / Fadhel M. Ghannouchi / Ruonan Han 等）。2026 ISSCC 330GHz GaN PA 一篇合著为 Keping Wang 组，但本人署名 Tsinghua University，确证为本人（跨组合作）。同名剔除 0 篇；非研究剔除 1 篇（TMTT Guest Editorial，本人署名清华）。
- **Kai Kang 康凯（电子科技大学）**：入选 53 篇全部 UESTC 署名（53/53），合著圈 Jingzhi Zhang / Chenxi Zhao / Yunqiu Wu / Huihua Liu / Yiming Yu / Wen-Yan Yin 等一致。同名剔除 0 篇；另 1 篇已入图剔除（2026 TCAS-I Crystal-Less BLE Transmitter，DOI 已在 papers_extra/graph）。
- **Hua Wang 王华（ETH Zurich，前 Georgia Tech）**：极高同名，入选 83 篇中 ETH/Georgia Tech 署名 71 篇、靠已知合著 12 篇（ETH IDEAS 组 Mohamed Eleraky / Basem Abdelaziz Abdelmagid / Boce Lin / Tzu-Yuan Huang / Thomas Burger / Hangxing Liu 等，及 Georgia Tech GEMS 组 Fei Wang / Edgar Felipe Garay / David Munzer / Sensen Li / Doohwan Jung / Min-Yu Huang / Amr Ahmed 等，后者经定向检索核实为其 GT 组员）。同名剔除 3 篇：2026 ISCAS 量子计算（署名国网甘肃电力）、2022/2024 TCAS-II 神经自适应控制 2 篇（署名南京工业大学机械学院）；非研究剔除 3 篇（2021 ISSCC Tutorial、JSSC/TMTT Guest Editorial，均本人署名）。

## 候选 / 剔除 / 入选

- 顶会顶刊 + 目标作者精确匹配候选（37 查并集、去 DOI 重复）：**234 篇**（Ren 28、Chen 63、Kang 54、Wang 89；四人间无合著重复）。
- 剔除 9 篇：同名 4、非研究论文 4、已入图 DOI 命中 1、标题命中 0、模糊查重 ≥0.90 0、存疑 0。明细见「剔除记录」。
- **入选 CSV：225 篇**（Ren 27、Chen 62、Kang 53、Wang 83），其中逐 DOI 复核通过 82 篇、待补复核 143 篇。批次内 DOI 无重复，与对照集 DOI/归一标题均无重叠。

## 分布

- venue：TMTT 50、JSSC 39、RFIC 26、ISSCC 25、TCAS-I 20、ISCAS 19、ESSCIRC 12、TCAS-II 12、CICC 8、TVLSI 8、VLSI 2、A-SSCC 2、TCAD 1、TED 1。
- 年份：2021 32、2022 41、2023 29、2024 29、2025 40、2026 54。
- topic：transceiver/RF 161、sensor/reference 21、analog/mixed-signal 18、ADC/DAC 9、digital/EDA 8、VCO/oscillator 3、device 2、power 2、wireline/optical 1。
- Junyan Ren 任俊彦（复旦大学）：27 篇（venue ISCAS 9、TCAS-I 5、TCAS-II 4、TVLSI 3、TMTT 2、A-SSCC 2、RFIC 1、ESSCIRC 1；年份 2021 5、2022 7、2023 5、2024 1、2025 7、2026 2）。
- Wenhua Chen 陈文华（清华大学）：62 篇（venue TMTT 22、JSSC 8、TCAS-I 8、RFIC 7、ISSCC 6、TCAS-II 5、CICC 2、TVLSI 2、ISCAS 1、ESSCIRC 1；年份 2021 8、2022 15、2023 9、2024 7、2025 9、2026 14）。
- Kai Kang 康凯（电子科技大学）：53 篇（venue TMTT 20、TCAS-I 7、ISCAS 6、RFIC 6、JSSC 4、TCAS-II 3、TVLSI 3、ESSCIRC 1、ISSCC 1、TCAD 1、TED 1；年份 2021 7、2022 7、2023 4、2024 8、2025 8、2026 19）。
- Hua Wang 王华（ETH Zurich，前 Georgia Tech）：83 篇（venue JSSC 27、ISSCC 18、RFIC 12、ESSCIRC 9、CICC 6、TMTT 6、ISCAS 3、VLSI 2；年份 2021 12、2022 12、2023 11、2024 13、2025 16、2026 19）。

## 作者名归一

- Adam Wang → Adam Y. Wang（9 处，同组证据确证）
- Basem Abdelaziz → Basem Abdelaziz Abdelmagid（2 处，同组证据确证）
- Islam Tolaib → Islam A. Tolaib（1 处，同组证据确证）
- Guansheng LV → Guansheng Lv（1 处，同组证据确证）
- Guanshen Lv → Guansheng Lv（1 处，同组证据确证）
- 其余保持 Crossref 写法，未猜测展开缩写。

## 剔除记录

- [Junyan Ren][homonym] 2024 TED「Metal-Rich Zn-Sn-O-N Channel-Based Thin Film Transistor Photodetectors」DOI 10.1109/ted.2024.3406266；署名异机构: Division of Functional Materials and Nano Devices, Ningbo Institute of Materials Technology and Engineering (NIMTE), Chinese Academy of Sciences (CAS), Ningbo, China；无已知合著
- [Wenhua Chen][nonresearch] 2025 TMTT「Guest Editorial」DOI 10.1109/tmtt.2025.3553773；机构署名: Department of Electronic Engineering, Tsinghua University, Beijing, China
- [Kai Kang][dup_doi] 2026 TCAS-I「A Crystal-Less 2.4-GHz BLE Transmitter Using an AI-Designed Hybrid-Mode Power-VCO via Designer-Inspired Reinforcement Learning」DOI 10.1109/tcsi.2026.3714478；机构署名: University of Electronic Science and Technology of China (UESTC)；已知合著 Ka-Fai Un, Jun Yin, Jingzhi Zhang, Rui P. Martins, Pui-In Mak
- [Hua Wang][nonresearch] 2021 ISSCC「Tutorial: Fundamentals of RF and Mm-Wave Power Amplifier Designs」DOI 10.1109/isscc42613.2021.11005915；机构署名: Georgia Institute of Technology, Atlanta, GA
- [Hua Wang][homonym] 2026 ISCAS「MA-RQAOA: A System-Algorithm Co-Design Framework for Coherence-Limited Topological Quantum Computing」DOI 10.1109/iscas66217.2026.11562873；署名异机构: State Grid Gansu Electric Power Company,Digital Business Division,Lanzhou,China；无已知合著
- [Hua Wang][nonresearch] 2026 JSSC「Guest Editorial Introduction to the Special Section on the 2025 European Solid-State Electronics Research Conference」DOI 10.1109/jssc.2026.3696602；机构署名: ETH Zürich, Zürich, Switzerland
- [Hua Wang][nonresearch] 2022 TMTT「Guest Editorial」DOI 10.1109/tmtt.2021.3133789；机构署名: Department of Electrical and Computer Engineering, Georgia Institute of Technology, Atlanta, GA, USA
- [Hua Wang][homonym] 2024 TCAS-II「Multilayer Neuroadaptive Output Feedback Control of Constrained Robotic Manipulators With Disturbance Compensation」DOI 10.1109/tcsii.2023.3307618；署名异机构: School of Mechanical and Power Engineering, Nanjing Tech University, Nanjing, China；无已知合著
- [Hua Wang][homonym] 2022 TCAS-II「Disturbance-Compensation-Based Multilayer Neuroadaptive Control of MIMO Uncertain Nonlinear Systems」DOI 10.1109/tcsii.2021.3116872；署名异机构: School of Mechanical and Power Engineering, Nanjing Tech University, Nanjing, China；无已知合著

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过，共 82 篇）

| 年 | venue | 学者 | 标题 | DOI | 复核 |
|---|---|---|---|---|---|
| 2026 | CICC | Wenhua Chen | A 28 GHz Ultra-Compact Two-Stage Doherty Power Amplifier with a Three-Transformer Footprint | [10.1109/cicc65509.2026.11509516](https://doi.org/10.1109/cicc65509.2026.11509516) | ✓ |
| 2026 | CICC | Wenhua Chen | An Energy-Efficient 197-to-210GHz 4×4 Beam-Steerable Radiator Array with Integrated Microbump Radiation and 1.35% DC-to-RF Efficiency in 65-nm CMOS | [10.1109/cicc65509.2026.11509550](https://doi.org/10.1109/cicc65509.2026.11509550) | ✓ |
| 2026 | ESSCIRC | Hua Wang | A 25-GHz Ultra-Compact, VSWR-Resilient Asymmetrical Doherty Power Amplifier with Reconfigurable Inductorless Adaptive Biasing Supporting 12 Gbps 64-QAM | [10.1109/esserc71398.2026.11782160](https://doi.org/10.1109/esserc71398.2026.11782160) | ✓ |
| 2026 | ESSCIRC | Hua Wang | A 36-43 GHz Ultra-Compact and Low-Loss 150-ps Bandpass True-Time Delay Circuit with Reduced Loss Variations and Parasitics Absorption | [10.1109/esserc71398.2026.11781905](https://doi.org/10.1109/esserc71398.2026.11781905) | ✓ |
| 2026 | ESSCIRC | Kai Kang | A Compact Single-Chip Four-Mode Reconfigurable CMOS Frequency Multiplier for 28/39/60/77-GHz Signal Generation | [10.1109/esserc71398.2026.11781971](https://doi.org/10.1109/esserc71398.2026.11781971) | ✓ |
| 2026 | ESSCIRC | Hua Wang | An Ultra-Compact Transformer-based 3-Way Series Doherty Power Amplifier in 22-nm CMOS FD-SOI for Q-band SATCOM Applications | [10.1109/esserc71398.2026.11782145](https://doi.org/10.1109/esserc71398.2026.11782145) | ✓ |
| 2026 | ISCAS | Hua Wang | A 30.4 dB Dynamic Range Pulse-Modulated Class-E RF PA with 11-bit Digital Pulse Modulation Unit Achieving 25.3 dBm P sat and 32.3% Peak PAE | [10.1109/iscas66217.2026.11562634](https://doi.org/10.1109/iscas66217.2026.11562634) | ✓ |
| 2026 | ISCAS | Kai Kang | A D-band CMOS Frequency Sextupler with 1.62-dB Conversion Gain and >20-dBc HRR in 65-nm CMOS | [10.1109/iscas66217.2026.11562431](https://doi.org/10.1109/iscas66217.2026.11562431) | ✓ |
| 2026 | ISCAS | Kai Kang | Live Demonstration: A 1TX/4RX Radar with Frequency-Dimension Virtual Aperture Expansion | [10.1109/iscas66217.2026.11562851](https://doi.org/10.1109/iscas66217.2026.11562851) | ✓ |
| 2026 | ISSCC | Hua Wang | 20.1 An Ultra-Compact Asymmetrically Load-Pulled Series Doherty Power Amplifier in 22Nm FDSOI CMOS with 25.3dBm P sat and 29.7% PAE 6dB for Ku-Band 6G FR3 | [10.1109/isscc49663.2026.11409069](https://doi.org/10.1109/isscc49663.2026.11409069) | ✓ |
| 2026 | ISSCC | Hua Wang | 20.4 An Ultra-Compact, Inherently Resilient FR3 Source-Follower Power Amplifier with 4:1 VSWR Resilience and RIMD Immunity for Large-Scale SATCOM and 6G Phased Arrays | [10.1109/isscc49663.2026.11409238](https://doi.org/10.1109/isscc49663.2026.11409238) | ✓ |
| 2026 | ISSCC | Wenhua Chen | 20.6 A 330-to-344GHz GaN Power Amplifier with Maximum-Available-Gain-Boosting Technique and Compact Tandem Coupler Achieving 86mW Output Power at 340GHz | [10.1109/isscc49663.2026.11409192](https://doi.org/10.1109/isscc49663.2026.11409192) | ✓ |
| 2026 | ISSCC | Hua Wang | 29.4 Shape-Memory Multi-Size Micro-Cage Array on CMOS with Integrated Electrochemical Sensors for Joint Bio-Sample Manipulation and Sensing | [10.1109/isscc49663.2026.11409324](https://doi.org/10.1109/isscc49663.2026.11409324) | ✓ |
| 2026 | ISSCC | Hua Wang | 33.2 An Infinite-Loop CMOS-Compatible Isolator Enabled True VSWR-Resilient Power Amplifier for 6G FR3 in Massive MIMO and Phased-Array Systems | [10.1109/isscc49663.2026.11409051](https://doi.org/10.1109/isscc49663.2026.11409051) | ✓ |
| 2026 | JSSC | Wenhua Chen | A 128-Core 340-GHz 2-D Steerable Array With Efficient Third-Harmonic Enhancement Network and 35-dBm Lensless EIRP in 65-nm CMOS | [10.1109/jssc.2026.3731143](https://doi.org/10.1109/jssc.2026.3731143) | ✓ |
| 2026 | JSSC | Kai Kang | A 22.4-to-30.7-GHz Phased-Array Receiver Front End With Beam-Pattern Null-Steering Technique for 5G New Radio | [10.1109/jssc.2025.3629865](https://doi.org/10.1109/jssc.2025.3629865) | ✓ |
| 2026 | JSSC | Hua Wang | A 28-GHz Extremely Compact Doherty Power Amplifier With a Single Transformer-Based Doherty Active Load Modulation Matching Network | [10.1109/jssc.2025.3626463](https://doi.org/10.1109/jssc.2025.3626463) | ✓ |
| 2026 | JSSC | Hua Wang | A 40k-Pixel Multimodal Biophysiology Monitoring Platform With 10k Concurrent Electrophysiology Channels and a Mixer-Embedded Σ Δ Impedance Sensor | [10.1109/jssc.2026.3684715](https://doi.org/10.1109/jssc.2026.3684715) | ✓ |
| 2026 | JSSC | Hua Wang | A Compact, Wideband Complex Cascode Power Amplifier With LC Neutralization for VSWR-Resilient Operation in High-Density Phased Arrays | [10.1109/jssc.2026.3654669](https://doi.org/10.1109/jssc.2026.3654669) | ✓ |
| 2026 | JSSC | Hua Wang | A MEMS-Free 4096-Pixel CMOS E-Nose Array With MOF-Based Molecular Selectivity, In-Pixel Thermal Regeneration, and a Compact Single-Coefficient Bandpass Sigma--Delta ADC | [10.1109/jssc.2026.3685410](https://doi.org/10.1109/jssc.2026.3685410) | ✓ |
| 2026 | JSSC | Kai Kang | A Multi-Frequency-Excited MIMO Radar Array Architecture Enabling Exponential-Order Improvement in Angular Resolution | [10.1109/jssc.2026.3654992](https://doi.org/10.1109/jssc.2026.3654992) | ✓ |
| 2026 | JSSC | Hua Wang | A Thermally Adaptive Ku-Band Array-Scalable Transmitter Incorporating VSWR-Resilient PA for Ground Terminal Phased-Array Applications | [10.1109/jssc.2026.3727539](https://doi.org/10.1109/jssc.2026.3727539) | ✓ |
| 2026 | JSSC | Hua Wang | An Ultra-Compact Series Doherty Power Amplifier With a Single-Footprint Output Combiner for Ku-Band FR3 | [10.1109/jssc.2026.3721926](https://doi.org/10.1109/jssc.2026.3721926) | ✓ |
| 2026 | JSSC | Hua Wang | An Ultra-Low-Loss On-Chip Isolator Featuring Coupling-Engineered Non-Reciprocal Infinite-Loop Enabling a VSWR-Resilient Power Amplifier | [10.1109/jssc.2026.3727696](https://doi.org/10.1109/jssc.2026.3727696) | ✓ |
| 2026 | JSSC | Hua Wang | V-/E-Band Joint-Feeding Gate/Source Broadband LNA With Three-Line Coupler for Simultaneous Noise/Power Matching | [10.1109/jssc.2025.3646869](https://doi.org/10.1109/jssc.2025.3646869) | ✓ |
| 2026 | RFIC | Hua Wang | A 110-170 GHz Phase-Insensitive and PVT-Robust Digital-Step Attenuator with Phase Compensation and Background Step Calibration | [10.1109/rfic70222.2026.11602396](https://doi.org/10.1109/rfic70222.2026.11602396) | ✓ |
| 2026 | RFIC | Wenhua Chen | A 2–18 GHz Integrated 4-Channel Transmit/Receive Beamformer in 65-nm CMOS | [10.1109/rfic70222.2026.11602280](https://doi.org/10.1109/rfic70222.2026.11602280) | ✓ |
| 2026 | RFIC | Kai Kang | A Blocker-Tolerant K-Band LNA with 52-dB Ka-Band TX Rejection for Satellite Communications | [10.1109/rfic70222.2026.11602381](https://doi.org/10.1109/rfic70222.2026.11602381) | ✓ |
| 2026 | RFIC | Hua Wang | An 8-28 GHz Bidirectional Variable-Gain Phase Shifter for 6G FR3/ 5G n258 FR2 Featuring a Magnitude-Equalized Self-Similar 90° Coupler and a Simultaneously Phase-Temperature Compensated Attenuator | [10.1109/rfic70222.2026.11602356](https://doi.org/10.1109/rfic70222.2026.11602356) | ✓ |
| 2026 | RFIC | Hua Wang | Top-Metal-Only RFIC Retargeting for Fast Specs-To-Silicon Iteration Enabled by AI-Assisted Inverse Design | [10.1109/rfic70222.2026.11602335](https://doi.org/10.1109/rfic70222.2026.11602335) | ✓ |
| 2026 | TCAS-I | Kai Kang | A 23--33-GHz Variable-Gain Phase Shifter With X-Type Attenuator Array and Complementary Control Scheme | [10.1109/tcsi.2026.3720641](https://doi.org/10.1109/tcsi.2026.3720641) | ✓ |
| 2026 | TCAS-I | Kai Kang | A 28/39-GHz Four-Channel Dual-Band Phased-Array Transmitter Front-End Exploiting Frequency Reconfigurable Technique | [10.1109/tcsi.2026.3678519](https://doi.org/10.1109/tcsi.2026.3678519) | ✓ |
| 2026 | TCAS-I | Junyan Ren | A 920-MS/s 12-bit Energy-Efficient SAR-Assisted Pipelined ADC With a Dynamic-Bias Floating Ring Amplifier | [10.1109/tcsi.2026.3726942](https://doi.org/10.1109/tcsi.2026.3726942) | ✓ |
| 2026 | TCAS-I | Junyan Ren | A Multi-Coarse Single-Fine 0.9-V 100-MS/s 14-bit SAR ADC With 5-Vp-p Input Range Achieving 70.3-dB SNDR and 171.3-dB FoMs | [10.1109/tcsi.2026.3696960](https://doi.org/10.1109/tcsi.2026.3696960) | ✓ |
| 2026 | TCAS-II | Kai Kang | Frequency-Dimension Virtual Array Expansion in MIMO Radars for Improved Angular Resolution | [10.1109/tcsii.2026.3680724](https://doi.org/10.1109/tcsii.2026.3680724) | ✓ |
| 2026 | TMTT | Kai Kang | A 0.03–6-GHz Mode-Decoupled GaN Power Amplifier With Frequency-Segmented Efficiency Enhancement | [10.1109/tmtt.2026.3681881](https://doi.org/10.1109/tmtt.2026.3681881) | ✓ |
| 2026 | TMTT | Wenhua Chen | A 2.2–5 GHz Differential AC-Stacked GaAs HBT Power Amplifier Using Compact Lumped Hybrid Three-Conductor Balun for Low-Voltage Handset Applications | [10.1109/tmtt.2026.3651554](https://doi.org/10.1109/tmtt.2026.3651554) | ✓ |
| 2026 | TMTT | Wenhua Chen | A 20--28-GHz Balanced Front End Using 3-dB Quadrature-Coupler Impedance Transformation in 65-nm CMOS | [10.1109/tmtt.2026.3742823](https://doi.org/10.1109/tmtt.2026.3742823) | ✓ |
| 2026 | TMTT | Kai Kang | A 320-GHz Scalable Equivalent-Circuit Model With Dispersive NQS Effect for CMOS Transistors: From Theory to Experimental Validation | [10.1109/tmtt.2025.3645232](https://doi.org/10.1109/tmtt.2025.3645232) | ✓ |
| 2026 | TMTT | Kai Kang | A Blocker-Tolerant K-Band LNA With Flat In-Band Gain and 52-dBc Ka-Band TX Rejection Relative to In-Band Peak Gain for Satellite Communications | [10.1109/tmtt.2026.3746552](https://doi.org/10.1109/tmtt.2026.3746552) | ✓ |
| 2026 | TMTT | Kai Kang | A Concentration-Dependent Adsorption-Coupled Multiphysics Equivalent-Circuit Model for Metal-Decorated Graphene–IDE RF Ammonia Gas Sensors | [10.1109/tmtt.2026.3753716](https://doi.org/10.1109/tmtt.2026.3753716) | ✓ |
| 2026 | TMTT | Wenhua Chen | A Gain-Enhanced GaN MMIC Doherty Power Amplifier With Adaptive Input-Power Division and Wideband Adaptive Biasing | [10.1109/tmtt.2026.3759341](https://doi.org/10.1109/tmtt.2026.3759341) | ✓ |
| 2026 | TMTT | Kai Kang | A Ka -Band Bidirectional Load-Modulated Balanced Amplifier With High Antenna VSWR Resilience | [10.1109/tmtt.2026.3738852](https://doi.org/10.1109/tmtt.2026.3738852) | ✓ |
| 2026 | TMTT | Kai Kang | A Leakage Current-Suppressed K/Ka-Band Bidirectional Amplifier for Satellite Communication Applications | [10.1109/tmtt.2026.3682386](https://doi.org/10.1109/tmtt.2026.3682386) | ✓ |
| 2026 | TMTT | Wenhua Chen | A Power-Efficient 308-to-331-GHz 4 × 2 Radiator Array Achieving 13.6-dBm Chip-Only EIRP in 65-nm CMOS | [10.1109/tmtt.2025.3642283](https://doi.org/10.1109/tmtt.2025.3642283) | ✓ |
| 2026 | TMTT | Kai Kang | A W-Band CMOS Radar Chipset With Antenna-in-Package and 30-GHz Chirp Bandwidth | [10.1109/tmtt.2026.3756126](https://doi.org/10.1109/tmtt.2026.3756126) | ✓ |
| 2026 | TMTT | Kai Kang | An Improved High-Frequency FinFET Model Capturing the Cryogenic Tunneling Effect | [10.1109/tmtt.2025.3644367](https://doi.org/10.1109/tmtt.2025.3644367) | ✓ |
| 2026 | TMTT | Kai Kang | Analysis and Design of Dual-Injection Injection-Locked Frequency Triplers With Wide Locking Range and High Harmonic Rejection | [10.1109/tmtt.2026.3678612](https://doi.org/10.1109/tmtt.2026.3678612) | ✓ |
| 2026 | TMTT | Wenhua Chen | Knowledge-Distillation-Aided Multimodel Residual Neural Network for Low-Complexity Configuration Adaptive Digital Predistortion | [10.1109/tmtt.2026.3742117](https://doi.org/10.1109/tmtt.2026.3742117) | ✓ |
| 2026 | TMTT | Wenhua Chen | State-Aware Digital Predistortion Using an AI-Based Mamba Architecture for Power Amplifiers | [10.1109/tmtt.2026.3748872](https://doi.org/10.1109/tmtt.2026.3748872) | ✓ |
| 2026 | TMTT | Wenhua Chen | Stream-Level Digital Predistortion for Extremely Large-Scale MIMO Transmitters | [10.1109/tmtt.2026.3651459](https://doi.org/10.1109/tmtt.2026.3651459) | ✓ |
| 2026 | TMTT | Wenhua Chen | Structured Decomposition for Low-Complexity Coefficient Adaptive Digital Predistortion Scheme Under Variable Bandwidth and Power Transmission | [10.1109/tmtt.2026.3748562](https://doi.org/10.1109/tmtt.2026.3748562) | ✓ |
| 2026 | TMTT | Wenhua Chen | Theory and Design Methodology of Magnetically Coupled Resonator Matching for Compact and Broadband On-Chip Wilkinson Power Dividers | [10.1109/tmtt.2026.3745901](https://doi.org/10.1109/tmtt.2026.3745901) | ✓ |
| 2026 | TVLSI | Kai Kang | A 71.3 dB-SNDR Fully Passive Speed Enhanced 4× OSR Second-Order NS SAR ADC With Excessive-Capacitor-Reset Switching Scheme | [10.1109/tvlsi.2026.3686072](https://doi.org/10.1109/tvlsi.2026.3686072) | ✓ |
| 2025 | CICC | Hua Wang | A 27-39GHz 48Gbit/s 8-Channel Phased Array Transceiver Frontend with Broadband TX/RX Co-Design Optimization | [10.1109/cicc63670.2025.10982748](https://doi.org/10.1109/cicc63670.2025.10982748) | ✓ |
| 2025 | ESSCIRC | Hua Wang | A 24 GHz Compact 3:1 VSWR-Resilient Power Amplifier with a Reconfigurable Output Matching Network and Integrated Power Sensors | [10.1109/esserc66193.2025.11213958](https://doi.org/10.1109/esserc66193.2025.11213958) | ✓ |
| 2025 | ESSCIRC | Hua Wang | Two 5.6 mW Over-Neutralized 120 Ghz Low-Noise Amplifiers in 14 nm FinFET CMOS | [10.1109/esserc66193.2025.11214122](https://doi.org/10.1109/esserc66193.2025.11214122) | ✓ |
| 2025 | ISCAS | Wenhua Chen | A 23–29 GHz 3-stack Power Amplifier in 22nm FD-SOI CMOS Technology | [10.1109/iscas56072.2025.11043519](https://doi.org/10.1109/iscas56072.2025.11043519) | ✓ |
| 2025 | ISCAS | Junyan Ren | A 4.8dB NF, 3-to-119GHz Distributed LNA With Three-Turn Transformer and Multiple Magnetic Coupling Feedback Network in 28nm CMOS | [10.1109/iscas56072.2025.11043627](https://doi.org/10.1109/iscas56072.2025.11043627) | ✓ |
| 2025 | ISCAS | Hua Wang | A Highly Efficient and Compact Pulse-Modulated Class-E RF Power Amplifier with 24.2-dBm Psat and 40% Peak PAE for NB-IoT and GNSS in 22nm FD-SOI CMOS | [10.1109/iscas56072.2025.11044083](https://doi.org/10.1109/iscas56072.2025.11044083) | ✓ |
| 2025 | ISCAS | Junyan Ren | An Effective Digital Calibration Method Based on Volterra Neural Network for Pipeline ADCs | [10.1109/iscas56072.2025.11043601](https://doi.org/10.1109/iscas56072.2025.11043601) | ✓ |
| 2025 | ISCAS | Kai Kang | Topology-Adaptive Design Automation for Ultra-Wideband CMOS D-Band Antennas | [10.1109/iscas56072.2025.11043313](https://doi.org/10.1109/iscas56072.2025.11043313) | ✓ |
| 2025 | ISSCC | Hua Wang | 10.3 A D-Band 2D-Scalable 4×4 Active Reflective Relay with Orthogonally Polarized on-Chip TX/RX Antennas and in-Front-End Common-Centroid Fast Azimuth/Elevation Angle-of-Arrival Detection | [10.1109/isscc49661.2025.10904706](https://doi.org/10.1109/isscc49661.2025.10904706) | ✓ |
| 2025 | ISSCC | Hua Wang | 20.4 MEMS-Free 4096-Pixel CMOS E-Nose Gas-Sensor Array with Molecular-Selective Metal-Organic-Framework Sensing and In-Pixel Thermodynamic Modulation for Fast Sensor Regeneration | [10.1109/isscc49661.2025.10904809](https://doi.org/10.1109/isscc49661.2025.10904809) | ✓ |
| 2025 | ISSCC | Hua Wang | 33.4: A Wideband Bidirectional Calibration-Free Frequency/Switching-Staggering $360^{\circ}$ D-Band Phase Shifter with Frequency-Invariant Codes Achieving lt; {2.38}^{\circ}/{0.63}\text{dB}$ RMS-Errors Over 24% Bandwidth | [10.1109/isscc49661.2025.10904552](https://doi.org/10.1109/isscc49661.2025.10904552) | ✓ |
| 2025 | ISSCC | Wenhua Chen | 5.1 A GaN SLCG-Doherty-Continuum Power Amplifier Achieving >38% 6dB Back-Off Efficiency Over 1.35 to 7.6GHz | [10.1109/isscc49661.2025.10904605](https://doi.org/10.1109/isscc49661.2025.10904605) | ✓ |
| 2025 | ISSCC | Hua Wang | 5.5 An Ultra-Compact Wideband Load-Insensitive Complex-Cascode LC-Neutralized Power Amplifier for 4:1-VSWR-Resilient Operations in Large-Scale Phased Arrays | [10.1109/isscc49661.2025.10904694](https://doi.org/10.1109/isscc49661.2025.10904694) | ✓ |
| 2025 | JSSC | Kai Kang | A 26/28/39-GHz Reconfigurable Phased-Array Receiver Front-End With Built-In Calibration Technique for 5G New Radio | [10.1109/jssc.2024.3425889](https://doi.org/10.1109/jssc.2024.3425889) | ✓ |
| 2025 | JSSC | Hua Wang | A 27–39-GHz VSWR-Resilient Compact True Power and Gain Sensor With Built-In Sensing Error Compensation for Integrated Power Amplifiers | [10.1109/jssc.2025.3525958](https://doi.org/10.1109/jssc.2025.3525958) | ✓ |
| 2025 | JSSC | Hua Wang | A D -Band Concurrent 20-Beam MIMO Transmitter Array With a Four-Element Joint Static/Dynamic Beam-Multiplication Beamformer | [10.1109/jssc.2024.3487619](https://doi.org/10.1109/jssc.2024.3487619) | ✓ |
| 2025 | JSSC | Hua Wang | A D-Band 120-GHz 2-D Scalable 4 × 4 Relay Array With Orthogonally Polarized On-Chip Antennas and In-Front-End Fast 2-D Angle-of-Arrival Detection | [10.1109/jssc.2025.3618324](https://doi.org/10.1109/jssc.2025.3618324) | ✓ |
| 2025 | JSSC | Wenhua Chen | A GaN Switchless-Class-G-Doherty-Continuum Power Amplifier With 140% Fractional Bandwidth | [10.1109/jssc.2025.3620156](https://doi.org/10.1109/jssc.2025.3620156) | ✓ |
| 2025 | JSSC | Hua Wang | A Ka-Band Doherty-Like Non-Load Modulated Power Amplifier | [10.1109/jssc.2025.3532578](https://doi.org/10.1109/jssc.2025.3532578) | ✓ |
| 2025 | JSSC | Wenhua Chen | Analysis and Design of Broadband Terahertz Push–Push Frequency Doublers With Second Harmonic Source Tuning | [10.1109/jssc.2025.3553750](https://doi.org/10.1109/jssc.2025.3553750) | ✓ |
| 2025 | JSSC | Hua Wang | Ultrawideband Distributed Amplifier With Positive Feedback and Intrastack Coupling | [10.1109/jssc.2024.3417605](https://doi.org/10.1109/jssc.2024.3417605) | ✓ |
| 2025 | RFIC | Wenhua Chen | A 110-to-203-GHz 18.3-dBm Broadband Power Amplifier Using Modified Three-Conductor Baluns in 130-nm SiGe BiCMOS | [10.1109/rfic61188.2025.11082940](https://doi.org/10.1109/rfic61188.2025.11082940) | ✓ |
| 2025 | RFIC | Kai Kang | A 15/30/60-GHz 1TX/4RX Radar Chipset Achieving 6° Angular Resolution Using Frequency Dimension for Virtual Aperture Expansion | [10.1109/rfic61188.2025.11082860](https://doi.org/10.1109/rfic61188.2025.11082860) | ✓ |
| 2025 | RFIC | Kai Kang | A 23.6-30.0GHz Phased-Array Transmitter With Wide-Angle-Scanning Load-Compensation Technique Achieving OTA-Tested 2.9dB Array-Gain Enhancement and 1.2dB EVM Improvement | [10.1109/rfic61188.2025.11082934](https://doi.org/10.1109/rfic61188.2025.11082934) | ✓ |
| 2025 | RFIC | Hua Wang | A 3.23dB Average NF and 2.32dB Minimum NF V-/E-Band Common-Gate/Common-Source Joint-Feeding LNA with Three-Line Coupler Input Matching for Simultaneous Noise/Power Matching | [10.1109/rfic61188.2025.11082870](https://doi.org/10.1109/rfic61188.2025.11082870) | ✓ |
| 2025 | RFIC | Kai Kang | A ±1V-DC to 20-GHz Front-End Chipset with 1.5-Vpp AC and 0.5-to-1V DC Outputs for Direct Sampling Real-Time Oscilloscopes | [10.1109/rfic61188.2025.11082804](https://doi.org/10.1109/rfic61188.2025.11082804) | ✓ |
| 2025 | TCAS-I | Kai Kang | A 23-41 GHz Broadband Power Amplifier With Common-Mode Stability Enhancement Technique in 65-nm CMOS Process | [10.1109/tcsi.2025.3563467](https://doi.org/10.1109/tcsi.2025.3563467) | ✓ |
| 2025 | TCAS-I | Kai Kang | A Single-Ended Phase and Impedance Invariant mm-Wave VGPA Based on Shunt CS-CG Topology | [10.1109/tcsi.2024.3483211](https://doi.org/10.1109/tcsi.2024.3483211) | ✓ |
| 2025 | TCAS-I | Wenhua Chen | Analytical Modeling of the Dual-Input Digital Doherty Power Amplifier for Efficiency and Linearity Optimization | [10.1109/tcsi.2025.3551096](https://doi.org/10.1109/tcsi.2025.3551096) | 待补 |
| 2025 | TCAS-I | Wenhua Chen | Design and Miniaturization of a 3.1–5.5-GHz Fully Distributed Efficient Power Amplifier MMIC in GaN-on-SiC HEMT Technology | [10.1109/tcsi.2025.3560540](https://doi.org/10.1109/tcsi.2025.3560540) | 待补 |
| 2025 | TCAS-II | Junyan Ren | A 24V-to-1V Triple Series-Capacitor Buck Converter With Low-Voltage Power Switches | [10.1109/tcsii.2024.3465832](https://doi.org/10.1109/tcsii.2024.3465832) | 待补 |
| 2025 | TCAS-II | Junyan Ren | A Low-Power and High-Efficiency Neural Network Based Scheme for Nonlinearity and Memory Effects in Single-Channel ADCs | [10.1109/tcsii.2025.3596481](https://doi.org/10.1109/tcsii.2025.3596481) | 待补 |
| 2025 | TMTT | Junyan Ren | A 3-to-78-GHz Distributed Low-Noise Amplifier Incorporating High-Gain Differential gm Cells and Balanced Active Balun in a 65-nm CMOS | [10.1109/tmtt.2024.3514684](https://doi.org/10.1109/tmtt.2024.3514684) | 待补 |
| 2025 | TMTT | Wenhua Chen | A 6–18 GHz 13 W GaN Push–Pull Power Amplifier MMIC With Better Than −23 dBc Second Harmonic Suppression | [10.1109/tmtt.2025.3529184](https://doi.org/10.1109/tmtt.2025.3529184) | 待补 |
| 2025 | TMTT | Hua Wang | A D-Band Scalable and LO-Less Time-Modulated Multibeam Active Relay Array With Broadcasting Capability for 6G Distributed MIMO Networks | [10.1109/tmtt.2025.3568127](https://doi.org/10.1109/tmtt.2025.3568127) | 待补 |
| 2025 | TMTT | Wenhua Chen | C–Ku-Band RF-Input Load Modulated Balanced Amplifier MMIC Utilizing Broadband Saturation Efficiency Enhancement Technique | [10.1109/tmtt.2024.3426985](https://doi.org/10.1109/tmtt.2024.3426985) | 待补 |
| 2025 | TMTT | Hua Wang | Design and Analysis of Complex Neutralization Gain-Boosting Technique With Low-Loss Power Combining for Efficient, Linear D-Band Power Amplifiers | [10.1109/tmtt.2024.3486585](https://doi.org/10.1109/tmtt.2024.3486585) | 待补 |
| 2025 | TMTT | Kai Kang | Physics-Enhanced BGA-RDL Interconnects Model for Millimeter-Wave 3-D Packaging | [10.1109/tmtt.2025.3611964](https://doi.org/10.1109/tmtt.2025.3611964) | 待补 |
| 2025 | TVLSI | Junyan Ren | A Comprehensive Digital Calibration for Pipelined ADCs Using Cascaded Nonlinearity Correction | [10.1109/tvlsi.2024.3496669](https://doi.org/10.1109/tvlsi.2024.3496669) | 待补 |
| 2025 | TVLSI | Junyan Ren | A Harmonic-Suppressed GaN Power Amplifier Using Artificial Coupled Resonator | [10.1109/tvlsi.2024.3487002](https://doi.org/10.1109/tvlsi.2024.3487002) | 待补 |
| 2024 | CICC | Hua Wang | A Co-Integrated Optical Phased Array, Mach-Zehnder Modulator and Mm-Wave Driver for Free-Space Communication | [10.1109/cicc60959.2024.10529031](https://doi.org/10.1109/cicc60959.2024.10529031) | 待补 |
| 2024 | CICC | Hua Wang | A Mm-Wave Phase-Time Co-Apertured Transceiver Array with Beam Squinting Mitigation for Wideband Beamforming/Spatial-Nulling | [10.1109/cicc60959.2024.10528972](https://doi.org/10.1109/cicc60959.2024.10528972) | 待补 |
| 2024 | ESSCIRC | Wenhua Chen | A 6.3 dBm 258-314 GHz Power Amplifier using a Broadband 8-way SQWL Power Combiner in 130-nm SiGe BiCMOS Technology | [10.1109/esserc62670.2024.10719572](https://doi.org/10.1109/esserc62670.2024.10719572) | 待补 |
| 2024 | ESSCIRC | Hua Wang | A CMOS Molecular Sensor for Personalized Diagnostics Featuring Enzyme-Free Reading and Encoding of Viral Variants at Single-Nucleotide Resolution | [10.1109/esserc62670.2024.10719586](https://doi.org/10.1109/esserc62670.2024.10719586) | 待补 |
| 2024 | ISCAS | Kai Kang | A Fast Transient Response Capless LDO Regulator Achieving -78 dB of PSR Up to 2 MHz | [10.1109/iscas58744.2024.10558458](https://doi.org/10.1109/iscas58744.2024.10558458) | 待补 |
| 2024 | ISCAS | Junyan Ren | Hardware-Implemented Calibration Based on Sinusoidal Fitting for Hybrid Pipeline ADC | [10.1109/iscas58744.2024.10557864](https://doi.org/10.1109/iscas58744.2024.10557864) | 待补 |
| 2024 | ISSCC | Hua Wang | 17.6 Fully Integrated CMOS Ferrofluidic Biomolecular Processing Platform with On-Chip Droplet-Based Manipulation, Multiplexing and Sensing | [10.1109/isscc49657.2024.10454430](https://doi.org/10.1109/isscc49657.2024.10454430) | 待补 |
| 2024 | ISSCC | Hua Wang | 32.10 A Compact Broadband VSWR-Resilient True-Power-and-Gain Sensor with Dynamic-Range Compensation for Phased-Array Applications | [10.1109/isscc49657.2024.10454458](https://doi.org/10.1109/isscc49657.2024.10454458) | 待补 |
| 2024 | ISSCC | Wenhua Chen | 32.8 A 27.8-to-38.7GHz Load-Modulated Balanced Power Amplifier with Scalable 7-to-1 Load-Modulated Power-Combine Network Achieving 27.2dBm Output Power and 28.8%/23.2%/16.3%/11.9% Peak/6/9/12dB Back-Off Efficiency | [10.1109/isscc49657.2024.10454540](https://doi.org/10.1109/isscc49657.2024.10454540) | 待补 |
| 2024 | ISSCC | Hua Wang | 32.9 An Ultra-Compact 28GHz Doherty Power Amplifier with an Asymmetrically-Coupled-Transformer Output Combiner | [10.1109/isscc49657.2024.10454274](https://doi.org/10.1109/isscc49657.2024.10454274) | 待补 |
| 2024 | ISSCC | Kai Kang | 5.4 A 22.4-to-30.7GHz Phased-Array Receiver with Beam-Pattern Null-Steering and Beam-Tracking Techniques Achieving >30.2dB OTA-Tested Spatial Rejection | [10.1109/isscc49657.2024.10454530](https://doi.org/10.1109/isscc49657.2024.10454530) | 待补 |
| 2024 | JSSC | Wenhua Chen | A 4.9–7.1-GHz High-Efficiency Post-Matching GaN Front-End Module for Wi-Fi 7 Application | [10.1109/jssc.2023.3288390](https://doi.org/10.1109/jssc.2023.3288390) | 待补 |
| 2024 | JSSC | Hua Wang | A Broadband Four-Way Parallel–Series Doherty Power Amplifier for 5G Communications | [10.1109/jssc.2023.3336018](https://doi.org/10.1109/jssc.2023.3336018) | 待补 |
| 2024 | JSSC | Hua Wang | A Highly Linear and Efficient V-Band CMOS Power Amplifier Using Hybrid NMOS/PMOS for Double Nonlinearity Cancellation With Four-Way Distributed-Active-Transformer | [10.1109/jssc.2024.3352576](https://doi.org/10.1109/jssc.2024.3352576) | 待补 |
| 2024 | RFIC | Kai Kang | A 17.4-26.4-GHz Dual-Injection Injection-Locked Frequency Tripler Featuring Low Power Consumption and High Harmonic Rejection | [10.1109/rfic61187.2024.10599930](https://doi.org/10.1109/rfic61187.2024.10599930) | 待补 |
| 2024 | RFIC | Hua Wang | A 25-40 GHz Three-Way Power Amplifier with No Load Modulation Achieving Broadband Deep Power Back-Off Efficiency Enhancement | [10.1109/rfic61187.2024.10600051](https://doi.org/10.1109/rfic61187.2024.10600051) | 待补 |
| 2024 | RFIC | Hua Wang | A D-Band Complex Neutralization Cascode Power Amplifier with A Source-Gate Driven Cascode for Enhanced Bandwidth and Efficiency | [10.1109/rfic61187.2024.10599968](https://doi.org/10.1109/rfic61187.2024.10599968) | 待补 |
| 2024 | TCAD | Kai Kang | Intelligent Inverse Designs of Impedance Matching Circuits With Generative Adversarial Network | [10.1109/tcad.2024.3385368](https://doi.org/10.1109/tcad.2024.3385368) | 待补 |
| 2024 | TCAS-I | Wenhua Chen | A 1.8–5.4-GHz GaN MMIC Distributed Efficient Power Amplifier With Reactance Compensation and Adaptive Biasing | [10.1109/tcsi.2024.3354923](https://doi.org/10.1109/tcsi.2024.3354923) | 待补 |
| 2024 | TCAS-I | Kai Kang | A 28-/60-GHz Dual-Band Receiver Front-End With Sideband-Selection Technique in 65-nm CMOS | [10.1109/tcsi.2024.3432171](https://doi.org/10.1109/tcsi.2024.3432171) | 待补 |
| 2024 | TCAS-II | Wenhua Chen | Linearization of Load Mismatched Power Amplifiers Using Reflection-Aware Augmented Polynomial Model | [10.1109/tcsii.2024.3376204](https://doi.org/10.1109/tcsii.2024.3376204) | 待补 |
| 2024 | TMTT | Kai Kang | A 20–43-GHz Low Phase Variation VGA With Feedforward Signal Suppression and Impedance-Invariant Techniques in 65-nm CMOS | [10.1109/tmtt.2023.3314112](https://doi.org/10.1109/tmtt.2023.3314112) | 待补 |
| 2024 | TMTT | Kai Kang | A Ka -Band Pseudo-Doherty Load-Modulated Balanced Amplifier With Gain Flatness Enhancement Technique | [10.1109/tmtt.2023.3329251](https://doi.org/10.1109/tmtt.2023.3329251) | 待补 |
| 2024 | TMTT | Kai Kang | A Ka-Band SiGe High-Gain Power Amplifier With Stability–Efficiency–Reliability-Enhanced Serial–Parallel Current-Reuse Technique | [10.1109/tmtt.2023.3308174](https://doi.org/10.1109/tmtt.2023.3308174) | 待补 |
| 2024 | TMTT | Hua Wang | An Ultra-Compact and Wideband Transformer-Based Coupler With Arbitrary Phase Difference and Arbitrary Power Division Ratio | [10.1109/tmtt.2023.3298191](https://doi.org/10.1109/tmtt.2023.3298191) | 待补 |
| 2024 | TVLSI | Wenhua Chen | A 24–40-GHz Broadband Beamforming TRX Front-End IC With Unified Phase and Gain Control for Multiband Phased Array Systems | [10.1109/tvlsi.2024.3395546](https://doi.org/10.1109/tvlsi.2024.3395546) | 待补 |
| 2024 | TVLSI | Wenhua Chen | Gain and Power Enhancement With Coupled Technique for a Distributed Power Amplifier in 0.25- μm GaN HEMT Technology | [10.1109/tvlsi.2024.3411143](https://doi.org/10.1109/tvlsi.2024.3411143) | 待补 |
| 2024 | VLSI | Hua Wang | A Subcellular-Resolution Multimodal CMOS Biosensor Array with 16K Ion-Selective Pixels for Real-Time Monitoring Potassium Dynamics | [10.1109/vlsitechnologyandcir46783.2024.10631479](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631479) | 待补 |
| 2024 | VLSI | Hua Wang | Highly Sensitive Multimodal CMOS Antifouling Sensor Array with Multi-Use Electrodes for Single-Cell-Level Profiling of Biophysical and Biochemical Parameters | [10.1109/vlsitechnologyandcir46783.2024.10631420](https://doi.org/10.1109/vlsitechnologyandcir46783.2024.10631420) | 待补 |
| 2023 | ESSCIRC | Hua Wang | A 137-GHz Ultra-Wide Bandwidth High-Linearity CMOS Distributed Amplifier for High-Speed Communication | [10.1109/esscirc59616.2023.10268751](https://doi.org/10.1109/esscirc59616.2023.10268751) | 待补 |
| 2023 | ESSCIRC | Hua Wang | A 256-Channel In-Pixel Electrochemical Platform in CMOS for Rapid Isothermal Genetic Amplification and Screening | [10.1109/esscirc59616.2023.10268777](https://doi.org/10.1109/esscirc59616.2023.10268777) | 待补 |
| 2023 | ISCAS | Junyan Ren | A 400-MS/s 12-bit Voltage-Time Hybrid ADC with a Ping-Pong SAR TDC for Speed Enhancement | [10.1109/iscas46773.2023.10181657](https://doi.org/10.1109/iscas46773.2023.10181657) | 待补 |
| 2023 | ISCAS | Junyan Ren | A High-Efficiency Double Step Down Converter With Dual-Mode Control and Seamless Mode Transition In A Wide Load Current Range | [10.1109/iscas46773.2023.10294240](https://doi.org/10.1109/iscas46773.2023.10294240) | 待补 |
| 2023 | ISCAS | Hua Wang | Non-Hermitian Physics-Inspired Voltage-Controlled Oscillators with Resistive Tuning | [10.1109/iscas46773.2023.10182137](https://doi.org/10.1109/iscas46773.2023.10182137) | 待补 |
| 2023 | ISSCC | Wenhua Chen | 24.3 A 200-to-350GHz SiGe BiCMOS Frequency Doubler with Slotline-Based Mode-Decoupling Harmonic-Tuning Technique Achieving 1.1-to-4.7dBm Output Power | [10.1109/isscc42615.2023.10067586](https://doi.org/10.1109/isscc42615.2023.10067586) | 待补 |
| 2023 | ISSCC | Hua Wang | A CMOS Multi-Functional Biosensor Array for Rapid Low-Concentration Analyte Detection with On-Chip DEP-Assisted Active Enrichment and Manipulation with No External Electrodes | [10.1109/isscc42615.2023.10067525](https://doi.org/10.1109/isscc42615.2023.10067525) | 待补 |
| 2023 | JSSC | Hua Wang | A mm-Wave Frequency Modulated Transmitter Array for Superior Resolution in Angular Localization Supporting Low-Latency Joint Communication and Sensing | [10.1109/jssc.2022.3212207](https://doi.org/10.1109/jssc.2022.3212207) | 待补 |
| 2023 | JSSC | Hua Wang | A Reconfigurable Phase-Time Array Transmitter Achieving Keyless Secured Transmission and Multi-Receiver Localization for Low-Latency Joint Communication and Sensing | [10.1109/jssc.2023.3237462](https://doi.org/10.1109/jssc.2023.3237462) | 待补 |
| 2023 | JSSC | Hua Wang | A Time-Modulated Concurrent Steerable Multibeam MIMO Receiver Array With Spectral-Spatial Mapping Using One Beamformer and Single-Wire Interface | [10.1109/jssc.2023.3253793](https://doi.org/10.1109/jssc.2023.3253793) | 待补 |
| 2023 | JSSC | Hua Wang | Broadband mm-Wave Current/Voltage Sensing-Based VSWR-Resilient True Power/Impedance Sensor Supporting Single-Ended Antenna Interfaces | [10.1109/jssc.2022.3211935](https://doi.org/10.1109/jssc.2022.3211935) | 待补 |
| 2023 | RFIC | Wenhua Chen | A 160-GHz FMCW Radar Transceiver with Slotline-based High Isolation Full-duplexer in 130nm SiGe BiCMOS Process | [10.1109/rfic54547.2023.10186158](https://doi.org/10.1109/rfic54547.2023.10186158) | 待补 |
| 2023 | RFIC | Kai Kang | A 24–30 GHz 4-Stream CMOS Transceiver Based on Dual-LO Phase-Shifting Fully Connected Architecture | [10.1109/rfic54547.2023.10186164](https://doi.org/10.1109/rfic54547.2023.10186164) | 待补 |
| 2023 | RFIC | Hua Wang | A 26-40 GHz 4-Way Hybrid Parallel-Series Role-Exchange Doherty PA with Broadband Deep Power Back-Off Efficiency Enhancement | [10.1109/rfic54547.2023.10186125](https://doi.org/10.1109/rfic54547.2023.10186125) | 待补 |
| 2023 | RFIC | Wenhua Chen | A 4.8-6.4-GHz GaN MMIC Front-End Module with Enhanced Back-off Efficiency and Compact Size | [10.1109/rfic54547.2023.10186156](https://doi.org/10.1109/rfic54547.2023.10186156) | 待补 |
| 2023 | TCAS-I | Junyan Ren | 28-nm CMOS Ultrasound AFE With Split Attenuation for Optimizing Gain-Range, Noise, and Area | [10.1109/tcsi.2023.3315282](https://doi.org/10.1109/tcsi.2023.3315282) | 待补 |
| 2023 | TCAS-I | Kai Kang | An 18~30 GHz Vector-Sum Phase Shifter With Two-Stage Transformer-Based Hybrid in 130-nm SiGe BiCMOS | [10.1109/tcsi.2023.3305613](https://doi.org/10.1109/tcsi.2023.3305613) | 待补 |
| 2023 | TCAS-I | Wenhua Chen | Analysis and Design of Broadband Balance-Compensated Transformer Baluns for Silicon-Based Millimeter-Wave Circuits | [10.1109/tcsi.2023.3280324](https://doi.org/10.1109/tcsi.2023.3280324) | 待补 |
| 2023 | TCAS-I | Wenhua Chen | Broadband Doherty Power Amplifier Using Short Ended λ /4 Transmission Lines Based on the Analysis of Negative Characteristic Impedance | [10.1109/tcsi.2022.3221926](https://doi.org/10.1109/tcsi.2022.3221926) | 待补 |
| 2023 | TCAS-II | Wenhua Chen | A Novel Impedance Matching Network Suitable for Designing High-Efficiency Power Amplifiers | [10.1109/tcsii.2022.3222540](https://doi.org/10.1109/tcsii.2022.3222540) | 待补 |
| 2023 | TCAS-II | Wenhua Chen | Behavior Modeling and Digital Predistortion of Mismatched Wireless Transmitters Using Convolutional Neural Networks | [10.1109/tcsii.2022.3207525](https://doi.org/10.1109/tcsii.2022.3207525) | 待补 |
| 2023 | TED | Kai Kang | A Dynamic Concentration-Dependent Analytical I ,– V Model for LG-GFET Biosensor | [10.1109/ted.2023.3268139](https://doi.org/10.1109/ted.2023.3268139) | 待补 |
| 2023 | TMTT | Junyan Ren | A 124-to-152-GHz Power Amplifier Exploiting Chebyshev-Type Two-Section Wideband and Low-Loss Power-Combining Technique in 28-nm CMOS | [10.1109/tmtt.2022.3231599](https://doi.org/10.1109/tmtt.2022.3231599) | 待补 |
| 2023 | TMTT | Hua Wang | A 23–37-GHz Autonomous 2-D MIMO Receiver Array With Rapid Full-FoV Spatial Filtering for Unknown Interference Suppression | [10.1109/tmtt.2023.3275180](https://doi.org/10.1109/tmtt.2023.3275180) | 待补 |
| 2023 | TMTT | Hua Wang | A Coupler Balun Load-Modulated Power Amplifier With Extremely Wide Bandwidth | [10.1109/tmtt.2022.3226770](https://doi.org/10.1109/tmtt.2022.3226770) | 待补 |
| 2023 | TMTT | Kai Kang | A Posterior h/p Adaptive Refinement Algorithm for 3-D Goal-Oriented Electromagnetic Problems | [10.1109/tmtt.2023.3257661](https://doi.org/10.1109/tmtt.2023.3257661) | 待补 |
| 2023 | TMTT | Wenhua Chen | Continuous Class-J/F -1 Mode Asymmetrical Doherty Power Amplifier With Extended Bandwidth and Enhanced Efficiency | [10.1109/tmtt.2023.3275177](https://doi.org/10.1109/tmtt.2023.3275177) | 待补 |
| 2023 | TMTT | Wenhua Chen | Load-Mismatch Tracking Digital Predistortion Technique for Mobile-Terminal Power Amplifiers | [10.1109/tmtt.2022.3224738](https://doi.org/10.1109/tmtt.2022.3224738) | 待补 |
| 2023 | TVLSI | Junyan Ren | A 4.5-W, 18.5–24.5-GHz GaN Power Amplifier Employing Chebyshev Matching Technique | [10.1109/tvlsi.2022.3225967](https://doi.org/10.1109/tvlsi.2022.3225967) | 待补 |
| 2022 | A-SSCC | Junyan Ren | A 140GHz 4TX-4RX Phased-Array FMCW-FSK Antenna-Packaged Radar Chipset With 25dBm EIRP and 16GHz BW | [10.1109/a-sscc56115.2022.9980679](https://doi.org/10.1109/a-sscc56115.2022.9980679) | 待补 |
| 2022 | CICC | Hua Wang | A 23-37GHz Autonomous Two-Dimensional MIMO Receiver Array with Rapid Full-FoV Spatial Filtering for Unknown Interference Suppression | [10.1109/cicc53496.2022.9772829](https://doi.org/10.1109/cicc53496.2022.9772829) | 待补 |
| 2022 | CICC | Hua Wang | A Compact Wideband Joint Bidirectional Class-G Digital Doherty Switched-Capacitor Transmitter and N-Path Quadrature Receiver through Capacitor Bank Sharing | [10.1109/cicc53496.2022.9772864](https://doi.org/10.1109/cicc53496.2022.9772864) | 待补 |
| 2022 | ESSCIRC | Hua Wang | A Joint Space/Time Modulation Lens-Coupled 230-GHz Terahertz Source with 40°/43°2-D Beam Steering for Fast High-Resolution Imaging/Sensing Applications | [10.1109/esscirc55480.2022.9911347](https://doi.org/10.1109/esscirc55480.2022.9911347) | 待补 |
| 2022 | ISCAS | Junyan Ren | A 2.5-GS/s Time-Interleaved SAR-Assisted Ringamp-Based Pipelined ADC with Digital Background Calibration | [10.1109/iscas48785.2022.9937296](https://doi.org/10.1109/iscas48785.2022.9937296) | 待补 |
| 2022 | ISCAS | Kai Kang | A 23.5-28.5 GHz High-Gain CMOS Transceiver Based on LO Phase-Shifting Architecture With Broadband LO/IF for 5G Communications | [10.1109/iscas48785.2022.9937254](https://doi.org/10.1109/iscas48785.2022.9937254) | 待补 |
| 2022 | ISCAS | Kai Kang | A Dual-Band Vector-Sum Phase Shifter for 28-GHz and 60-GHz Phased Arrays in 65-nm CMOS | [10.1109/iscas48785.2022.9937288](https://doi.org/10.1109/iscas48785.2022.9937288) | 待补 |
| 2022 | ISCAS | Junyan Ren | A Two-Way Current-Combining W-band Power Amplifier Achieving 17.4-dBm Output Power with 19.4% PAE in 65-nm Bulk CMOS | [10.1109/iscas48785.2022.9937261](https://doi.org/10.1109/iscas48785.2022.9937261) | 待补 |
| 2022 | ISSCC | Wenhua Chen | A 110-to-130GHz SiGe BiCMOS Doherty Power Amplifier With Slotline-Based Power-Combining Technique Achieving >22dBm Saturated Output Power and >10% Power Back-off Efficiency | [10.1109/isscc42614.2022.9731552](https://doi.org/10.1109/isscc42614.2022.9731552) | 待补 |
| 2022 | ISSCC | Wenhua Chen | A 140GHz Transceiver with Integrated Antenna, Inherent-Low-Loss Duplexing and Adaptive Self-Interference Cancellation for FMCW Monostatic Radar | [10.1109/isscc42614.2022.9731637](https://doi.org/10.1109/isscc42614.2022.9731637) | 待补 |
| 2022 | ISSCC | Hua Wang | A 26-to-39GHz Broadband Ultra-Compact High-Linearity Switchless Hybrid N/PMOS Bi-Directional PA/LNA Front-End for Multi-Band 5G Large-Scaled MIMO System | [10.1109/isscc42614.2022.9731651](https://doi.org/10.1109/isscc42614.2022.9731651) | 待补 |
| 2022 | ISSCC | Hua Wang | A Broadband Mm-Wave VSWR-Resilient Joint True-Power Detector and Impedance Sensor Supporting Single-Ended Antenna Interfaces | [10.1109/isscc42614.2022.9731769](https://doi.org/10.1109/isscc42614.2022.9731769) | 待补 |
| 2022 | ISSCC | Hua Wang | A CMOS Cellular Interface Array for Digital Physiology Featuring High-Density Multi-Modal Pixels and Reconfigurable Sampling Rate | [10.1109/isscc42614.2022.9731629](https://doi.org/10.1109/isscc42614.2022.9731629) | 待补 |
| 2022 | JSSC | Wenhua Chen | A 110-to-130 GHz SiGe BiCMOS Doherty Power Amplifier With a Slotline-Based Power Combiner | [10.1109/jssc.2022.3211828](https://doi.org/10.1109/jssc.2022.3211828) | 待补 |
| 2022 | JSSC | Wenhua Chen | A 140-GHz FMCW TX/RX-Antenna-Sharing Transceiver With Low-Inherent-Loss Duplexing and Adaptive Self-Interference Cancellation | [10.1109/jssc.2022.3202814](https://doi.org/10.1109/jssc.2022.3202814) | 待补 |
| 2022 | JSSC | Hua Wang | A 150 GHz Lens-Free Large FoV Regenerative 2 × 2 Transceiver Array With 31% DC-to-EIRP Efficiency and −70 dBm Sensitivity for a 70 cm Bidirectional Peer-to-Peer Link | [10.1109/jssc.2022.3149526](https://doi.org/10.1109/jssc.2022.3149526) | 待补 |
| 2022 | JSSC | Hua Wang | A 25–34-GHz Eight-Element MIMO Transmitter for Keyless High Throughput Directionally Secure Communication | [10.1109/jssc.2021.3135481](https://doi.org/10.1109/jssc.2021.3135481) | 待补 |
| 2022 | JSSC | Wenhua Chen | A High-Efficiency 142–182-GHz SiGe BiCMOS Power Amplifier With Broadband Slotline-Based Power Combining Technique | [10.1109/jssc.2021.3107428](https://doi.org/10.1109/jssc.2021.3107428) | 待补 |
| 2022 | JSSC | Kai Kang | Analysis and Design of High-Harmonic-Rejection Multi-Ratio mm-Wave Frequency Multipliers | [10.1109/jssc.2021.3101665](https://doi.org/10.1109/jssc.2021.3101665) | 待补 |
| 2022 | JSSC | Wenhua Chen | Highly Efficient Terahertz Beam-Steerable Integrated Radiator Based on Tunable Boundary Conditions | [10.1109/jssc.2022.3146720](https://doi.org/10.1109/jssc.2022.3146720) | 待补 |
| 2022 | RFIC | Junyan Ren | A 124–152 GHz > 15-dBm $\mathbf{P}_{\text{sat}}$ 28-nm CMOS PA Using Chebyshev Artificial- Transmission-Line-Based Matching for Wideband Power Splitting and Combining | [10.1109/rfic54546.2022.9863134](https://doi.org/10.1109/rfic54546.2022.9863134) | 待补 |
| 2022 | RFIC | Hua Wang | A 26-to-33GHz Time-Modulated Spectral-Spatial Mapping MIMO Receiver Array with Concurrent Steerable Multi-Beams Using Only One Beamformer and One Single-Wire Interface | [10.1109/rfic54546.2022.9863121](https://doi.org/10.1109/rfic54546.2022.9863121) | 待补 |
| 2022 | RFIC | Hua Wang | A 4.2-9.2GHz Cryogenic Transformer Feedback Low Noise Amplifier with 4.5K Noise Temperature and Noise-Power Matching in 22nm CMOS FDSOI | [10.1109/rfic54546.2022.9863208](https://doi.org/10.1109/rfic54546.2022.9863208) | 待补 |
| 2022 | RFIC | Wenhua Chen | A 5.1 dBm 127–162 GHz Frequency Sextupler with Broadband Compensated Transformer-Based Baluns in 22nm FD-SOI CMOS | [10.1109/rfic54546.2022.9863124](https://doi.org/10.1109/rfic54546.2022.9863124) | 待补 |
| 2022 | RFIC | Hua Wang | A Compact Single Transformer Footprint Hybrid Current-Voltage Digital Doherty Power Amplifier | [10.1109/rfic54546.2022.9863084](https://doi.org/10.1109/rfic54546.2022.9863084) | 待补 |
| 2022 | TCAS-I | Kai Kang | A K-/Ka-Band Broadband Low-Noise Amplifier Based on the Multiple Resonant Frequency Technique | [10.1109/tcsi.2022.3174292](https://doi.org/10.1109/tcsi.2022.3174292) | 待补 |
| 2022 | TCAS-I | Wenhua Chen | A Low Complexity Moving Average Nested GMP Model for Digital Predistortion of Broadband Power Amplifiers | [10.1109/tcsi.2022.3150408](https://doi.org/10.1109/tcsi.2022.3150408) | 待补 |
| 2022 | TCAS-I | Junyan Ren | High-Speed and Time-Interleaved ADCs Using Additive-Neural-Network-Based Calibration for Nonlinear Amplitude and Phase Distortion | [10.1109/tcsi.2022.3201016](https://doi.org/10.1109/tcsi.2022.3201016) | 待补 |
| 2022 | TCAS-I | Wenhua Chen | Novel Design Space of Broadband High-Efficiency Parallel-Circuit Class-EF Power Amplifiers | [10.1109/tcsi.2022.3177283](https://doi.org/10.1109/tcsi.2022.3177283) | 待补 |
| 2022 | TCAS-II | Junyan Ren | A 6.5-mm2 10.5–to-15.5–GHz Differential GaN PA With Coupled-Line-Based Matching Networks Achieving 10-W Peak Psat and 42% PAE | [10.1109/tcsii.2022.3184762](https://doi.org/10.1109/tcsii.2022.3184762) | 待补 |
| 2022 | TCAS-II | Junyan Ren | Effective Gain Analysis and Statistic Based Calibration for Ring Amplifier With Robustness to PVT Variation | [10.1109/tcsii.2021.3093571](https://doi.org/10.1109/tcsii.2021.3093571) | 待补 |
| 2022 | TMTT | Wenhua Chen | A Class-X Power Amplifier With Finite Number of Harmonics | [10.1109/tmtt.2022.3186311](https://doi.org/10.1109/tmtt.2022.3186311) | 待补 |
| 2022 | TMTT | Wenhua Chen | A Fully Integrated 3.5-/4.9-GHz Dual-Band GaN MMIC Doherty Power Amplifier Based on Multi-Resonant Circuits | [10.1109/tmtt.2021.3112163](https://doi.org/10.1109/tmtt.2021.3112163) | 待补 |
| 2022 | TMTT | Wenhua Chen | A Highly Linear GaN MMIC Doherty Power Amplifier Based on Phase Mismatch Induced AM–PM Compensation | [10.1109/tmtt.2021.3131199](https://doi.org/10.1109/tmtt.2021.3131199) | 待补 |
| 2022 | TMTT | Kai Kang | A Ka -Band CMOS Phase-Invariant and Ultralow Gain Error Variable Gain Amplifier With Active Cross-Coupling Neutralization and Asymmetric Capacitor Techniques | [10.1109/tmtt.2021.3125326](https://doi.org/10.1109/tmtt.2021.3125326) | 待补 |
| 2022 | TMTT | Wenhua Chen | A Uniform Neural Network Digital Predistortion Model of RF Power Amplifiers for Scalable Applications | [10.1109/tmtt.2022.3205930](https://doi.org/10.1109/tmtt.2022.3205930) | 待补 |
| 2022 | TMTT | Wenhua Chen | Broadband Three-Stage Pseudoload Modulated Balanced Amplifier With Power Back-Off Efficiency Enhancement | [10.1109/tmtt.2022.3162867](https://doi.org/10.1109/tmtt.2022.3162867) | 待补 |
| 2022 | TMTT | Wenhua Chen | High-Efficiency Dual-Band Filtering Doherty Power Amplifier Based on Multi-Function Circuit | [10.1109/tmtt.2022.3154756](https://doi.org/10.1109/tmtt.2022.3154756) | 待补 |
| 2022 | TMTT | Hua Wang | Single-Ended Quadrature Coupler-Based VSWR Resilient Joint mm-Wave True Power Detector and Impedance Sensor | [10.1109/tmtt.2022.3149538](https://doi.org/10.1109/tmtt.2022.3149538) | 待补 |
| 2022 | TMTT | Kai Kang | Temperature-Dependent Threshold Voltage Extraction of FinFETs Using Noise Measurements | [10.1109/tmtt.2022.3159244](https://doi.org/10.1109/tmtt.2022.3159244) | 待补 |
| 2022 | TVLSI | Kai Kang | A Ku-Band Eight-Element Phased-Array Transmitter With Built-in Self-Test Capability in 180-nm CMOS Technology | [10.1109/tvlsi.2022.3151383](https://doi.org/10.1109/tvlsi.2022.3151383) | 待补 |
| 2021 | A-SSCC | Junyan Ren | A 3-to-78GHz Differential Distributed Amplifier with Ultra- Balanced Active Balun and Gain Boosting Techniques in 65-nm CMOS Process | [10.1109/a-sscc53895.2021.9634822](https://doi.org/10.1109/a-sscc53895.2021.9634822) | 待补 |
| 2021 | CICC | Hua Wang | A 26-32 GHz Dual-Polarization Receiver with Autonomous Polarization Alignment for Fast-Response Mm-Wave MIMO Links in Highly Dynamic Mobile Environments | [10.1109/cicc51472.2021.9431534](https://doi.org/10.1109/cicc51472.2021.9431534) | 待补 |
| 2021 | ESSCIRC | Junyan Ren | A 35-to-50 GHz CMOS Low-Noise Amplifier with 22.2% -1-dB Fractional Bandwidth and 30.5-dB Maximum Gain for 5G New Radio | [10.1109/esscirc53450.2021.9567743](https://doi.org/10.1109/esscirc53450.2021.9567743) | 待补 |
| 2021 | ISCAS | Junyan Ren | A Partially Binarized and Fixed Neural Network Based Calibrator for SAR-Pipelined ADCs Achieving 95.0-dB SFDR | [10.1109/iscas51556.2021.9401089](https://doi.org/10.1109/iscas51556.2021.9401089) | 待补 |
| 2021 | ISCAS | Junyan Ren | An 11-Bit 500 MS/s Two-Step SAR ADC with Non-Attenuated Passive Residue Transfer | [10.1109/iscas51556.2021.9401056](https://doi.org/10.1109/iscas51556.2021.9401056) | 待补 |
| 2021 | ISSCC | Hua Wang | 26.1 A 26-to-60GHz Continuous Coupler-Doherty Linear Power Amplifier for Over-An-Octave Back-Off Efficiency Enhancement | [10.1109/isscc42613.2021.9365858](https://doi.org/10.1109/isscc42613.2021.9365858) | 待补 |
| 2021 | ISSCC | Hua Wang | 26.3 A mm-Wave Power Amplifier for 5G Communication Using a Dual-Drive Topology Exhibiting a Maximum PAE of 50% and Maximum DE of 60% at 30GHz | [10.1109/isscc42613.2021.9365830](https://doi.org/10.1109/isscc42613.2021.9365830) | 待补 |
| 2021 | ISSCC | Hua Wang | Session 20 Overview: High-Performance VCOs | [10.1109/isscc42613.2021.9365970](https://doi.org/10.1109/isscc42613.2021.9365970) | 待补 |
| 2021 | JSSC | Hua Wang | A 43–97-GHz Mixer-First Front-End With Quadrature Input Matching and On-Chip Image Rejection | [10.1109/jssc.2020.3045046](https://doi.org/10.1109/jssc.2020.3045046) | 待补 |
| 2021 | JSSC | Hua Wang | A Broadband Linear Ultra-Compact mm-Wave Power Amplifier With Distributed-Balun Output Network: Analysis and Design | [10.1109/jssc.2021.3078485](https://doi.org/10.1109/jssc.2021.3078485) | 待补 |
| 2021 | JSSC | Hua Wang | A CMOS 21 952-Pixel Multi-Modal Cell-Based Biosensor With Four-Point Impedance Sensing for Holistic Cellular Characterization | [10.1109/jssc.2021.3085571](https://doi.org/10.1109/jssc.2021.3085571) | 待补 |
| 2021 | JSSC | Hua Wang | A High-Power Broadband Multi-Primary DAT-Based Doherty Power Amplifier for mm-Wave 5G Applications | [10.1109/jssc.2021.3070800](https://doi.org/10.1109/jssc.2021.3070800) | 待补 |
| 2021 | JSSC | Hua Wang | A MM-Wave Current-Mode Inverse Outphasing Transmitter Front-End: A Circuit Duality of Conventional Voltage-Mode Outphasing | [10.1109/jssc.2020.3038882](https://doi.org/10.1109/jssc.2020.3038882) | 待补 |
| 2021 | JSSC | Hua Wang | Broadband Active Load-Modulation Power Amplification Using Coupled-Line Baluns: A Multifrequency Role-Exchange Coupler Doherty Amplifier Architecture | [10.1109/jssc.2021.3078322](https://doi.org/10.1109/jssc.2021.3078322) | 待补 |
| 2021 | RFIC | Wenhua Chen | 300-335 GHz Highly Efficient Beam-Steerable Radiator Based on Tunable Boundary Conditions | [10.1109/rfic51843.2021.9490472](https://doi.org/10.1109/rfic51843.2021.9490472) | 待补 |
| 2021 | RFIC | Wenhua Chen | 305-325 GHz Non-Reciprocal Isolator Based on Peak-Control Gain-boosting Magnetless Non-reciprocal Metamaterials | [10.1109/rfic51843.2021.9490490](https://doi.org/10.1109/rfic51843.2021.9490490) | 待补 |
| 2021 | RFIC | Hua Wang | A Millimeter-Wave LNA in 45nm CMOS SOI with Over 23dB Peak Gain and Sub-3dB NF for Different 5G Operating Bands and Improved Dynamic Range | [10.1109/rfic51843.2021.9490455](https://doi.org/10.1109/rfic51843.2021.9490455) | 待补 |
| 2021 | RFIC | Hua Wang | A Mm-Wave Transmitter MIMO with Constellation Decomposition Array (CDA) for Keyless Physically Secured High-Throughput Links | [10.1109/rfic51843.2021.9490442](https://doi.org/10.1109/rfic51843.2021.9490442) | 待补 |
| 2021 | TCAS-I | Junyan Ren | A 91.0-dB SFDR Single-Coarse Dual-Fine Pipelined-SAR ADC With Split-Based Background Calibration in 28-nm CMOS | [10.1109/tcsi.2020.3037295](https://doi.org/10.1109/tcsi.2020.3037295) | 待补 |
| 2021 | TCAS-I | Wenhua Chen | Multi-Stream Spatial Digital Predistortion for Fully-Connected Hybrid Beamforming Massive MIMO Transmitters | [10.1109/tcsi.2021.3072591](https://doi.org/10.1109/tcsi.2021.3072591) | 待补 |
| 2021 | TCAS-II | Kai Kang | A 21-to-41-GHz High-Gain Low Noise Amplifier With Triple-Coupled Technique for Multiband Wireless Applications | [10.1109/tcsii.2020.3047726](https://doi.org/10.1109/tcsii.2020.3047726) | 待补 |
| 2021 | TCAS-II | Wenhua Chen | A 24-29.5 GHz Voltage-Combined Doherty Power Amplifier Based on Compact Low-Loss Combiner | [10.1109/tcsii.2021.3053309](https://doi.org/10.1109/tcsii.2021.3053309) | 待补 |
| 2021 | TCAS-II | Kai Kang | A Wideband CMOS Frequency Quadrupler With Transformer-Based Tail Feedback Loop | [10.1109/tcsii.2020.3031877](https://doi.org/10.1109/tcsii.2020.3031877) | 待补 |
| 2021 | TCAS-II | Wenhua Chen | Hybrid Harmonic Cancellation Digital Predistortion With a Feedback Loop Compensation | [10.1109/tcsii.2020.3037808](https://doi.org/10.1109/tcsii.2020.3037808) | 待补 |
| 2021 | TMTT | Wenhua Chen | 2-D Magnitude-Selective Affine Function-Based Digital Predistortion for Concurrent Dual-Band Terminal Power Amplifiers | [10.1109/tmtt.2021.3076184](https://doi.org/10.1109/tmtt.2021.3076184) | 待补 |
| 2021 | TMTT | Wenhua Chen | A 24–44 GHz Broadband Transmit–Receive Front End in 0.13-μm SiGe BiCMOS for Multistandard 5G Applications | [10.1109/tmtt.2021.3069858](https://doi.org/10.1109/tmtt.2021.3069858) | 待补 |
| 2021 | TMTT | Kai Kang | A 60-GHz Variable Gain Phase Shifter With 14.8-dB Gain Tuning Range and 6-Bit Phase Resolution Across −25 °C–110 °C | [10.1109/tmtt.2021.3057390](https://doi.org/10.1109/tmtt.2021.3057390) | 待补 |
| 2021 | TMTT | Wenhua Chen | A Fully Integrated 47.6% Fractional Bandwidth GaN MMIC Distributed Efficient Power Amplifier With Modified Input Matching and Power Splitting Network | [10.1109/tmtt.2021.3067034](https://doi.org/10.1109/tmtt.2021.3067034) | 待补 |
| 2021 | TMTT | Kai Kang | A SiGe Power Amplifier With Double Gain Peaks Based on the Control of Stationary Points of Impedance Transformation | [10.1109/tmtt.2021.3057393](https://doi.org/10.1109/tmtt.2021.3057393) | 待补 |
| 2021 | TMTT | Kai Kang | An Improved Large-Signal Equivalent Circuit Model for Partially Depleted Silicon-on-Insulator MOSFET | [10.1109/tmtt.2021.3074583](https://doi.org/10.1109/tmtt.2021.3074583) | 待补 |
| 2021 | TMTT | Kai Kang | An Improved Six-Port Equivalent-Circuit Model for Millimeter-Wave On-Chip Transformers With Accurate Coupling Factor Modeling | [10.1109/tmtt.2021.3092342](https://doi.org/10.1109/tmtt.2021.3092342) | 待补 |
| 2021 | TVLSI | Kai Kang | A 33–41-GHz SiGe-BiCMOS Digital Step Attenuator With Minimized Unit Impedance Variation | [10.1109/tvlsi.2020.3046016](https://doi.org/10.1109/tvlsi.2020.3046016) | 待补 |
