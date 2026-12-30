# 芯谱扩论文覆盖批次 pool2-B（Chandrakasan / Pan / Palacios / Yu Wang / Deming Chen）

日期：2026-12-30。仓库基线 commit f994438（6,569 学者 / 2,946 边 / 1,903 论文）。本批只写 `data/papers_extra_pool2B.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **复核状态警告（合并前必读）**：逐 DOI 复核被 Crossref 429 限流阻断（见下「限流与复核」）。CSV 共 188 篇，其中 69 篇逐 DOI 复核一致；其余 119 篇元数据来自 Crossref 检索 API（同一注册库），尚未完成逐 DOI 复核，清单见文末「暂缓：待逐 DOI 复核」。合并入主表前应先补完这 119 篇的逐 DOI 复核，不一致者剔除。

## 方法

- Crossref `api.crossref.org/works`，顺序请求、间隔 3 秒，未批量抓 Google Scholar。每位学者 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；David Z. Pan / Deming Chen / Yu Wang 另加 `query.affiliation`（UT Austin / University of Illinois / Tsinghua University）补召回。
- 召回补充：主查询中 venue 匹配散布至第 794–993 位（相关性排序被同名稀释），故 5 位学者均另加 `query.author` + `query.container-title` 定向查询共 38 组（按学者领域选 ISSCC/JSSC/VLSI/CICC/SSCC/ISCAS/TCAS/RFIC/IEDM/TED/DAC/ICCAD/DATE/ASP-DAC/TCAD/TVLSI 容器词，rows=300；Yu Wang 组另带清华 affiliation）。共 45 次查询。
- 过滤：container-title 归一为顶会顶刊规范名（ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI）；A-SSCC/ESSCIRC/ASP-DAC/ICCAD 长名优先判，避免误判 ISSCC/DAC；VLSI 只认 Symposium on VLSI Technology and Circuits / VLSI Circuits，VLSI-DAT/VLSI-TSA/ISVLSI/VLSI-SoC 不计；ESSERC（ESSCIRC 后继）不在本批 venue 清单内，不计。DAC/ICCAD/DATE/ASP-DAC 为 proceedings 级记录，逐篇核作者字段完整性；IEDM 元数据含机构署名，逐篇核。
- 目标作者精确匹配：family 全等 + given 为全名或全名+单字母中间名（Anantha P. / David Z. / Tomás/Tomas 变体归一去重音）；连字符名如 Yu-Hui Wang、Yu-He Wang 不算 Yu Wang。
- 同名消歧（存疑不收）：Yu Wang 须清华大学署名（目标作者本人 affiliation）或清华 EDA/AI 芯片合著圈确证（Huazhong Yang / Zhenhua Zhu / Guohao Dai / Xuefei Ning 等）；Deming Chen 须 UIUC 署名或 UIUC 合著圈确证（Xiaofan Zhang / Jinjun Xiong 等）；David Z. Pan 须 UT Austin 署名或 EDA 合著圈确证（Bei Yu / Yibo Lin / Mingjie Liu / Nan Sun 等，含无署名但合著圈确证的 2021 年 DAC/DATE/TCAD 篇）；Chandrakasan / Palacios 姓名区分度高且署名均为 MIT。
- 排除非研究论文：guest editorial / tutorial / lightning talk / survey keynote / review article。Invited Paper 与 DAC Late Breaking Results 为 proceedings 研究论文，保留并在清单中可辨（标题含 Invited/Late Breaking 字样者共 10 篇）。
- 查重对照集：`data/graph.json` papers 1,903 篇 + `data/papers_extra.csv` 629 篇 + `data/cache/metadata.jsonl` seed_title/work.title/work.doi，归一化后既有 DOI 1,790 个、标题 2,111 条（标题归一含去 ISSCC session 编号前缀）。模糊查重 token 预筛 + difflib，阈值 0.90。
- topic 按标题关键词规则分类（device → PLL → ADC/DAC → sensor/reference → power → VCO/oscillator → transceiver/RF → wireline/optical → digital/EDA，EDA 三位学者兜底 digital/EDA）。

## 限流与复核

- 首轮抓取首请求即遇 Crossref 429，硬停冷却约 9 分钟后降速（间隔 3 秒）续跑成功；VM 重启丢失首轮 checkpoint 后全量重跑，重跑中在第 41 组查询（deming_cont_date）再遇 429，硬停冷却约 9 分钟后从 checkpoint 续跑完成 45 组查询，未换端点/未绕限流。
- 逐 DOI 复核 `api.crossref.org/works/{doi}` 核对标题/container/年份/作者顺序（间隔 3 秒）：复核至 59/188 时遇 429 硬停，冷却约 10 分钟降速（间隔 5 秒）续跑再得 10 篇、累计 69/188 后再遇 429，按口径硬停未再重试。一致 69 篇，不一致 0 篇，待补 119 篇（清单见文末，合并前须补复核）。

## 候选 / 剔除 / 入选

- 顶会顶刊 container + 目标作者精确匹配候选（去 DOI 重复）：**200 篇**。按学者（合著重复计）：chandrakasan 40、pan 75、palacios 20、yuwang 47、deming 21（以英文 key 计：chandrakasan/pan/palacios/yuwang/deming）。
- 剔除 12 篇：图内已有（DOI+标题双命中）2 篇；同名存疑 3 篇；非研究论文 7 篇；模糊查重 ≥0.90 剔除 0 篇。明细见「暂缓 / 剔除记录」。
- **入选 CSV：188 篇**（逐 DOI 复核一致 69 篇、待补复核 119 篇）。批次内 DOI 无重复，与对照集 DOI/归一标题均无重叠。
- 按作者列表实际涉及（合著重复计）：Anantha P. Chandrakasan 37、David Z. Pan 72、Tomás Palacios 18、Yu Wang 44、Deming Chen 20（含目标学者间合著 3 篇：Chandrakasan×Palacios 2、Pan×Deming Chen 1）。

## 分布

- venue：TCAD 33、DAC 30、ICCAD 22、ASP-DAC 21、DATE 18、JSSC 15、CICC 10、RFIC 7、ISSCC 6、VLSI 5、IEDM 5、TVLSI 3、ISCAS 3、TCAS-I 3、TED 3、TMTT 2、ESSCIRC 1、TCAS-II 1。
- 年份：2021 29、2022 33、2023 35、2024 29、2025 37、2026 25。
- topic：digital/EDA 126、device 21、sensor/reference 15、ADC/DAC 11、wireline/optical 8、transceiver/RF 4、power 3。
- Anantha P. Chandrakasan：37 篇（venue JSSC 12、CICC 9、ISSCC 5、VLSI 3、RFIC 3、TVLSI 2、ISCAS 1、TCAS-I 1、ESSCIRC 1）。
- David Z. Pan：72 篇（venue TCAD 20、ICCAD 14、ASP-DAC 12、DATE 10、DAC 10、JSSC 3、RFIC 1、CICC 1、ISSCC 1）。
- Tomás Palacios：18 篇（venue IEDM 5、RFIC 3、TED 3、TMTT 2、VLSI 2、JSSC 1、TCAS-I 1、CICC 1）。
- Yu Wang 汪玉：44 篇（venue DAC 12、TCAD 11、DATE 8、ICCAD 5、ASP-DAC 4、ISCAS 2、TVLSI 1、TCAS-I 1）。
- Deming Chen：20 篇（venue DAC 8、ASP-DAC 5、ICCAD 3、TCAD 2、DATE 1、TCAS-II 1）。

## 作者名归一

- `Anantha Chandrakasan` → `Anantha P. Chandrakasan`（无中间名写法，MIT 署名/同组合著确证）；`Tomas Palacios` → `Tomás Palacios`；`David Pan` → `David Z. Pan`（2025 ICCAD 两篇，UT Austin 署名 + Bei Yu 合著确证）。其余保持 Crossref 写法，未猜测展开缩写。

## 暂缓 / 剔除记录

- already in graph: dup_doi:graph,dup_title:graph：2026 JSSC「A 60-GHz Low-Noise mmWave Divider-Less Fractional- N Cascaded PLL Achieving −250.2-dB FoM J in 28-nm CMOS」（10.1109/jssc.2026.3652928）。
- already in graph: dup_doi:graph,dup_title:graph：2025 VLSI「A 55.8-to-64.2GHz, $58.3\text{fs}_{\text{rms}}$ -Jitter, $-250.2\text{dB-FoM}_{\mathrm{J}}$ Fractional-N Cascaded PLL in 28nm CMOS」（10.23919/vlsitechnologyandcir65189.2025.11075118）。
- homonym: Yu Wang affil Kiwimoore Semiconductors (Fudan circle), not Tsinghua：2025 ISSCC「37.4 SHINSAI: A 586mm2 Reusable Active TSV Interposer with Programmable Interconnect Fabric and 512Mb 3D Underdeck Memory」（10.1109/isscc49661.2025.10904819）。
- homonym: Yu Wang affil UC Santa Barbara (Peng Li group), not Tsinghua：2024 ICCAD「ADO-LLM: Analog Design Bayesian Optimization with In-Context Learning of Large Language Models」（10.1145/3676536.3676816）。
- homonym: Yu Wang affil Nanjing Xiaozhuang University, not Tsinghua：2022 TVLSI「High-Throughput Low-Latency Pipelined Divider for Single-Precision Floating-Point Numbers」（10.1109/tvlsi.2022.3147946）。
- non-research: Guest Editorial：2025 TED「Guest Editorial Introduction to the Joint Special Issue on Semiconductor Design for Manufacturing (DFM)」（10.1109/ted.2025.3562018）。
- non-research: Tutorial and Perspectives：2023 TCAS-II「Tutorial and Perspectives on MAGICAL: A Silicon-Proven Open-Source Analog IC Layout System」（10.1109/tcsii.2022.3172869）。
- non-research: Lightning Talk：2023 DAC「Lightning Talk: The Next Wave of High-level Synthesis」（10.1109/dac56929.2023.10247880）。
- non-research: Survey keynote paper (MLCAD)：2022 TCAD「MLCAD: A Survey of Research in Machine Learning for CAD Keynote Paper」（10.1109/tcad.2021.3124762）。
- non-research: Review article (Emerging Terahertz Integrated Systems)：2021 TCAS-I「Emerging Terahertz Integrated Systems in Silicon」（10.1109/tcsi.2021.3087604）。
- non-research: Review article (Vertical GaN Part II)：2021 TED「Vertical GaN Power Devices: Device Principles and Fabrication Technologies—Part II」（10.1109/ted.2021.3083209）。
- non-research: Review article (Vertical GaN Part I)：2021 TED「Vertical GaN Power Devices: Device Principles and Fabrication Technologies—Part I」（10.1109/ted.2021.3083239）。
- 首轮抓取曾召回的同名篇 2023 A-SSCC「GCFP-ACIM」（Yu Wang 署名复旦大学，10.1109/a-sscc58667.2023.10347986）重跑未召回（Crossref 相关性排序波动），本就不入选，仅记录。
- venue 清单外不计：2025「A 33.7% Tx Efficiency Crystal-Less BLE-Compatible Transmitter with Adaptive PA Output Power Calibration for Ingestible Devices」（10.1109/esserc66193.2025.11214054，container: 2025 IEEE European Solid-State Electronics Research Conference (ESSERC)）。
- venue 清单外不计：2023「Graphene and MoS2: Pushing the Limits of Electronics Through Heterogeneous Integration」（10.1109/vlsi-tsa/vlsi-dat57221.2023.10134206，container: 2023 International VLSI Symposium on Technology, Systems and Applications (VLSI-TSA/VLSI-DAT)）。
- venue 清单外不计：2022「WESCO: Weight-encoded Reliability and Security Co-design for In-memory Computing Systems」（10.1109/isvlsi54635.2022.00065，container: 2022 IEEE Computer Society Annual Symposium on VLSI (ISVLSI)）。
- venue 清单外不计：2022「Efficient Autonomous Driving System Design: From Software to Hardware」（10.1109/isvlsi54635.2022.00083，container: 2022 IEEE Computer Society Annual Symposium on VLSI (ISVLSI)）。
- 跨批重叠：与 `data/papers_extra_pool2A.csv` 有 5 篇 DOI 重叠（均为 David Z. Pan × Nan Sun 合著：10.1109/cicc51472.2021.9431521、10.1109/isscc42613.2021.9365753、10.1109/jssc.2023.3238725、10.1109/jssc.2023.3268719、10.1109/tcad.2021.3081405），合并时按 DOI 去重；与 pool2C/pool2D 无重叠（2026-12-30 核）。
- 召回边界：Crossref `query.author` 为相关性检索而非作者全集，主查询 + 机构补召回 + container 定向已尽量覆盖；个别无机构署名、合著亦不在已知圈内的真论文可能漏召回，后续可按 venue 逐刊补查。2026 年论文按 Crossref published 年份计（含 early-access 后正式刊期）。

## 入选清单（evidence_url = DOI 公开页；✓ = 逐 DOI 复核通过）

| 年 | venue | 标题 | DOI | topic | 复核 |
|---|---|---|---|---|---|
| 2026 | ASP-DAC | ENLighten: Lighten the Transformer, Enable Efficient Optical Acceleration | [10.1109/asp-dac66049.2026.11420774](https://doi.org/10.1109/asp-dac66049.2026.11420774) | wireline/optical | ✓ |
| 2026 | ASP-DAC | SpAct-NDP: Efficient LLM Inference via Sparse Activation on NDP-GPU Heterogeneous Architecture | [10.1109/asp-dac66049.2026.11420624](https://doi.org/10.1109/asp-dac66049.2026.11420624) | digital/EDA | ✓ |
| 2026 | CICC | A 65nm CMOS-based Ingestible Capsule for Adaptable and pH-controlled Electrical Stimulation in GI-tract | [10.1109/cicc65509.2026.11509579](https://doi.org/10.1109/cicc65509.2026.11509579) | sensor/reference | ✓ |
| 2026 | DAC | Can Asymmetric Tile Buffering Be Beneficial? | [10.1145/3770743.3804079](https://doi.org/10.1145/3770743.3804079) | digital/EDA | ✓ |
| 2026 | DAC | GREEN: Towards Scalable Energy-Efficient Workload Scheduling and Placement in the Cloud | [10.1145/3770743.3804408](https://doi.org/10.1145/3770743.3804408) | digital/EDA | ✓ |
| 2026 | DAC | Late Breaking Results: Hybrid-Bonding Architecture with Stage-Aware Mapping for Masked Autoregressive Model Inference | [10.1145/3770743.3807731](https://doi.org/10.1145/3770743.3807731) | digital/EDA | ✓ |
| 2026 | DAC | SchemaCoder: Automatic Log Schema Extraction Coder with Residual Q-Tree Boosting | [10.1145/3770743.3804228](https://doi.org/10.1145/3770743.3804228) | digital/EDA | ✓ |
| 2026 | DATE | Endor: Exploit Nearly-Decode-Only Opportunities of LLM Reasoning on Near-Memory Architecture | [10.23919/date69613.2026.11539383](https://doi.org/10.23919/date69613.2026.11539383) | digital/EDA | ✓ |
| 2026 | DATE | GRAIN: A Design-Intent-Driven Analog Layout Migration Framework | [10.23919/date69613.2026.11539204](https://doi.org/10.23919/date69613.2026.11539204) | digital/EDA | ✓ |
| 2026 | DATE | LATIAS: A General Architecture-Operator Model for Spatial Accelerators with Complex Topology and Memory Hierarchy | [10.23919/date69613.2026.11539710](https://doi.org/10.23919/date69613.2026.11539710) | digital/EDA | ✓ |
| 2026 | DATE | PICoSNN: Partially Incoherent Configurable Optical Computing Architecture for SNN Acceleration | [10.23919/date69613.2026.11539300](https://doi.org/10.23919/date69613.2026.11539300) | wireline/optical | ✓ |
| 2026 | ISSCC | Self-Programmable Twin PUFs via Photovoltaic Energy Harvesting During the Pre-Wafer-Dicing Stage | [10.1109/isscc49663.2026.11409258](https://doi.org/10.1109/isscc49663.2026.11409258) | power | ✓ |
| 2026 | JSSC | A Fully-Integrated Wireless Ingestible CMOS Drug-Delivery Chip With Electrochemical Energy Harvesting and pH-Adaptive MPPT for Personalized Therapeutics | [10.1109/jssc.2025.3647275](https://doi.org/10.1109/jssc.2025.3647275) | sensor/reference | ✓ |
| 2026 | JSSC | MEGA.mini: An Energy-Efficient NPU Leveraging a Novel Big/Little Core With Hybrid Input Activation for Generative AI Acceleration | [10.1109/jssc.2025.3626894](https://doi.org/10.1109/jssc.2025.3626894) | digital/EDA | ✓ |
| 2026 | RFIC | A 4 W Heterogeneous Power Amplifier With Gan-On-Si Dielets in Single-Crystal Diamond Interposer for 6G Fr3 Applications | [10.1109/rfic70222.2026.11602311](https://doi.org/10.1109/rfic70222.2026.11602311) | device | ✓ |
| 2026 | TCAD | AnalogCoder-Pro: Unifying Analog Circuit Generation and Optimization via Multimodal LLMs | [10.1109/tcad.2026.3673493](https://doi.org/10.1109/tcad.2026.3673493) | digital/EDA | ✓ |
| 2026 | TCAD | LIMCA: LLM for Automating Analog In-Memory Computing Architecture Design Exploration | [10.1109/tcad.2026.3694341](https://doi.org/10.1109/tcad.2026.3694341) | digital/EDA | ✓ |
| 2026 | TCAD | NUA-Timer++: Timing Prediction for Hierarchical RTL under Non-Uniform Input Arrival Times | [10.1109/tcad.2026.3753479](https://doi.org/10.1109/tcad.2026.3753479) | digital/EDA | ✓ |
| 2026 | TCAD | SASRO: Hardware--Software Codesign of Real-Time Self-Adaptive Deep Stereo Toward Robotic Applications | [10.1109/tcad.2026.3663250](https://doi.org/10.1109/tcad.2026.3663250) | digital/EDA | ✓ |
| 2026 | TCAD | TopoSizing: An LLM-Aided Framework of Topology-Based Understanding and Sizing for AMS Circuits | [10.1109/tcad.2026.3685525](https://doi.org/10.1109/tcad.2026.3685525) | digital/EDA | ✓ |
| 2026 | TMTT | 3-D-Millimeter Wave Integrated Circuits (3D-mmWIC) Using GaN-on-Si Dielets With Si CMOS for 5G FR2 Power Amplifiers | [10.1109/tmtt.2026.3653256](https://doi.org/10.1109/tmtt.2026.3653256) | device | ✓ |
| 2026 | TMTT | Integrated Circuit-on-Glass (ICoG): A Self-Packaged 3D-Heterogeneous Integration (3DHI) Platform for Millimeter-Wave Circuits With Embedded GaN-on-Si Dielets | [10.1109/tmtt.2025.3627479](https://doi.org/10.1109/tmtt.2025.3627479) | device | ✓ |
| 2026 | TVLSI | Securing DNN Acceleration From Off-Chip Memory Vulnerabilities With Low-Overhead Authenticated Encryption | [10.1109/tvlsi.2025.3650411](https://doi.org/10.1109/tvlsi.2025.3650411) | digital/EDA | ✓ |
| 2026 | VLSI | GMINI: Gut Modulating Neural Interface Chip for Closed-Loop Non-Invasive Therapies | [10.1109/vlsitechnologyandcir65830.2026.11577556](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577556) | sensor/reference | ✓ |
| 2026 | VLSI | Performance Demonstration of Monolayer MoS 2 Transistors at Cryogenic Temperatures Down to 6 K for Ultralow-Power Electronics | [10.1109/vlsitechnologyandcir65830.2026.11577568](https://doi.org/10.1109/vlsitechnologyandcir65830.2026.11577568) | device | ✓ |
| 2025 | ASP-DAC | ML-Assisted RF IC Design Enablement: the New Frontier of AI for EDA | [10.1145/3658617.3703637](https://doi.org/10.1145/3658617.3703637) | digital/EDA | ✓ |
| 2025 | CICC | A Fully-Integrated Wireless Ingestible Drug Delivery Chip with Electrochemical Energy Harvesting and pH-Based MPPT | [10.1109/cicc63670.2025.10983564](https://doi.org/10.1109/cicc63670.2025.10983564) | sensor/reference | ✓ |
| 2025 | DAC | DIAS: Distance-based Attention Sparsity for Ultra-Long-Sequence Transformer with Tree-like Processing-in-Memory Architecture | [10.1109/dac63849.2025.11133343](https://doi.org/10.1109/dac63849.2025.11133343) | digital/EDA | ✓ |
| 2025 | DAC | HPIM-NoC: A Priori-Knowledge-Based Optimization Framework for Heterogeneous PIM-Based NoCs | [10.1109/dac63849.2025.11132638](https://doi.org/10.1109/dac63849.2025.11132638) | digital/EDA | ✓ |
| 2025 | DAC | INSIGHT: A Universal Neural Simulator Framework for Analog Circuits with Autoregressive Transformers | [10.1109/dac63849.2025.11133292](https://doi.org/10.1109/dac63849.2025.11133292) | digital/EDA | ✓ |
| 2025 | DAC | Late Breaking Results: Breaking Symmetry— Unconventional Placement of Analog Circuits using Multi-Level Multi-Agent Reinforcement Learning | [10.1109/dac63849.2025.11132657](https://doi.org/10.1109/dac63849.2025.11132657) | digital/EDA | ✓ |
| 2025 | DAC | PARO: Hardware-Software Co-design with Pattern-aware Reorder-based Attention Quantization in Video Generation Models | [10.1109/dac63849.2025.11133383](https://doi.org/10.1109/dac63849.2025.11133383) | digital/EDA | ✓ |
| 2025 | DAC | TransRoute: A Novel Hierarchical Transistor-Level Routing Framework Beyond Standard-Cell Methodology | [10.1109/dac63849.2025.11132558](https://doi.org/10.1109/dac63849.2025.11132558) | device | ✓ |
| 2025 | ICCAD | Differentiable Timing-Driven FPGA Placement with Smooth Optimization and ML-Based Delay Calibration | [10.1109/iccad66269.2025.11240642](https://doi.org/10.1109/iccad66269.2025.11240642) | digital/EDA | ✓ |
| 2025 | ICCAD | GPU Acceleration for Versatile Buffer Insertion | [10.1109/iccad66269.2025.11240837](https://doi.org/10.1109/iccad66269.2025.11240837) | digital/EDA | ✓ |
| 2025 | ICCAD | How Do Errors Impact NN Accuracy on Non-Ideal Analog PIM? Fast Evaluation via an Error-Injected Robustness Metric | [10.1109/iccad66269.2025.11240851](https://doi.org/10.1109/iccad66269.2025.11240851) | digital/EDA | ✓ |
| 2025 | ICCAD | Invited Paper: Hardware-Software Co-Design for Highly Optimized, Customized, and Reliable AI Systems | [10.1109/iccad66269.2025.11240678](https://doi.org/10.1109/iccad66269.2025.11240678) | digital/EDA | ✓ |
| 2025 | ICCAD | Invited Paper: Towards Generative AI for Analog and RF IC Design: From Spec to Layout | [10.1109/iccad66269.2025.11240831](https://doi.org/10.1109/iccad66269.2025.11240831) | digital/EDA | ✓ |
| 2025 | ICCAD | M3: Mamba-assisted Multi-Circuit Optimization via Model-based RL with Effective Scheduling | [10.1109/iccad66269.2025.11240790](https://doi.org/10.1109/iccad66269.2025.11240790) | digital/EDA | ✓ |
| 2025 | ICCAD | MM-GRADE: A Multi-Modal EDA Tool Documentation QA Framework Leveraging Retrieval Augmented Generation | [10.1109/iccad66269.2025.11240857](https://doi.org/10.1109/iccad66269.2025.11240857) | digital/EDA | ✓ |
| 2025 | ICCAD | NUA-Timer: Pre-Synthesis Timing Prediction Under Non-Uniform Input Arrival Times | [10.1109/iccad66269.2025.11240652](https://doi.org/10.1109/iccad66269.2025.11240652) | digital/EDA | ✓ |
| 2025 | ICCAD | PPAAS: PVT and Pareto Aware Analog Sizing via Goal-conditioned Reinforcement Learning | [10.1109/iccad66269.2025.11240795](https://doi.org/10.1109/iccad66269.2025.11240795) | digital/EDA | ✓ |
| 2025 | IEDM | Gate Stack Engineering and Carrier Dynamics of Optically Triggered GaN Transistors on 650V GaN-on-Si Power Platform | [10.1109/iedm50572.2025.11353658](https://doi.org/10.1109/iedm50572.2025.11353658) | device | ✓ |
| 2025 | IEDM | Reliability Study of MoS 2 Transistors with Channel Length Scaling and Sub-1-nm EOT | [10.1109/iedm50572.2025.11353649](https://doi.org/10.1109/iedm50572.2025.11353649) | device | ✓ |
| 2025 | ISCAS | Efficient Circuit Performance Prediction Using Machine Learning: From Schematic to Layout and Silicon Measurement with Minimal Data Input | [10.1109/iscas56072.2025.11044054](https://doi.org/10.1109/iscas56072.2025.11044054) | digital/EDA | ✓ |
| 2025 | ISCAS | Kung-Fu: An Energy-Efficient Compute-In-Memory Approach for Neural Network Inference Using Multi-Level Binary Computing Fusion | [10.1109/iscas56072.2025.11043740](https://doi.org/10.1109/iscas56072.2025.11043740) | digital/EDA | ✓ |
| 2025 | ISSCC | MEGA.mini: A Universal Generative AI Processor with a New Big/Little Core Architecture for NPU | [10.1109/isscc49661.2025.10904514](https://doi.org/10.1109/isscc49661.2025.10904514) | digital/EDA | ✓ |
| 2025 | JSSC | A 0.7 cm2, 3.5 GHz, −31 dBm Sensitivity Battery-Free 5G Energy-Harvester Backscatterer With 20 s Cold-Start Wake-Up Time for IoT-Enabled Warehouses | [10.1109/jssc.2024.3498602](https://doi.org/10.1109/jssc.2024.3498602) | sensor/reference | ✓ |
| 2025 | JSSC | Digital In-Memory Compute for Machine Learning Applications With Input and Model Security | [10.1109/jssc.2025.3534753](https://doi.org/10.1109/jssc.2025.3534753) | digital/EDA | ✓ |
| 2025 | RFIC | 3D-Millimeter Wave Integrated Circuit (3D-mmWIC): A Gold-Free 3D-Integration Platform for Scaled RF GaN-on-Si Dielets with Intel 16 Si CMOS | [10.1109/rfic61188.2025.11082852](https://doi.org/10.1109/rfic61188.2025.11082852) | device | ✓ |
| 2025 | RFIC | A Fully Integrated 263-GHz Retro-Backscatter Circuit with 105°/82° Reading Angle and 12-dB Conversion Loss | [10.1109/rfic61188.2025.11082847](https://doi.org/10.1109/rfic61188.2025.11082847) | sensor/reference | ✓ |
| 2025 | RFIC | Heterogeneously-Integrated Amplifier-on-Glass with Embedded Gallium Nitride (GaN) Dielet for mmWave Applications | [10.1109/rfic61188.2025.11082889](https://doi.org/10.1109/rfic61188.2025.11082889) | device | ✓ |
| 2025 | TCAD | A Point Transformer Accelerator With Distribution-Aware Heuristic Distance Calculation | [10.1109/tcad.2024.3445262](https://doi.org/10.1109/tcad.2024.3445262) | digital/EDA | ✓ |
| 2025 | TCAD | Enabling Efficient Sparse Multiplications on GPUs With Heuristic Adaptability | [10.1109/tcad.2024.3518413](https://doi.org/10.1109/tcad.2024.3518413) | digital/EDA | ✓ |
| 2025 | TCAD | Exploiting the Memory-Compute-Coupling Feature for CIM Accelerator Design Optimization | [10.1109/tcad.2025.3565487](https://doi.org/10.1109/tcad.2025.3565487) | digital/EDA | ✓ |
| 2025 | TCAD | ICMarks: A Robust Watermarking Framework for Integrated Circuit Physical Design IP Protection | [10.1109/tcad.2025.3552503](https://doi.org/10.1109/tcad.2025.3552503) | digital/EDA | ✓ |
| 2025 | TCAD | Multiobjective Optimization for Common-Centroid Placement of Analog Transistors | [10.1109/tcad.2024.3520521](https://doi.org/10.1109/tcad.2024.3520521) | device | ✓ |
| 2025 | TCAS-I | A Highly Power- and Area-Efficient PMU for Cell-Size Autonomous Microsystems | [10.1109/tcsi.2024.3484537](https://doi.org/10.1109/tcsi.2024.3484537) | power | ✓ |
| 2025 | TCAS-I | Efficient Circuit Performance Prediction Using Machine Learning: From Schematic to Layout and Silicon Measurement With Minimal Data Input | [10.1109/tcsi.2025.3591557](https://doi.org/10.1109/tcsi.2025.3591557) | digital/EDA | ✓ |
| 2025 | TED | Degradation Analysis of InAlN/GaN Transistors Under Simulated Venus Surface Conditions | [10.1109/ted.2025.3625950](https://doi.org/10.1109/ted.2025.3625950) | device | ✓ |
| 2025 | TVLSI | Detect and Replace: Efficient Soft Error Protection of FPGA-Based CNN Accelerators | [10.1109/tvlsi.2024.3443834](https://doi.org/10.1109/tvlsi.2024.3443834) | digital/EDA | ✓ |
| 2025 | TVLSI | Heterogeneously Integrated Nitrogen-Vacancy Sensing for Real-Time CMOS Security Threat Detection | [10.1109/tvlsi.2025.3591749](https://doi.org/10.1109/tvlsi.2025.3591749) | digital/EDA | ✓ |
| 2024 | ASP-DAC | HomeSGN: A Smarter Home with Novel Rule Mining Enabled by a Scorer-Generator GAN | [10.1109/asp-dac58780.2024.10473909](https://doi.org/10.1109/asp-dac58780.2024.10473909) | device | ✓ |
| 2024 | ASP-DAC | Invited Paper: Software/Hardware Co-design for LLM and Its Application for Design Verification | [10.1109/asp-dac58780.2024.10473893](https://doi.org/10.1109/asp-dac58780.2024.10473893) | digital/EDA | ✓ |
| 2024 | ASP-DAC | ISOP-Yield: Yield-Aware Stack-Up Optimization for Advanced Package using Machine Learning | [10.1109/asp-dac58780.2024.10473886](https://doi.org/10.1109/asp-dac58780.2024.10473886) | digital/EDA | ✓ |
| 2024 | ASP-DAC | Toward End-to-End Analog Design Automation with ML and Data-Driven Approaches (Invited Paper) | [10.1109/asp-dac58780.2024.10473840](https://doi.org/10.1109/asp-dac58780.2024.10473840) | digital/EDA | ✓ |
| 2024 | ASP-DAC | TransPlace: A Scalable Transistor-Level Placer for VLSI Beyond Standard-Cell-Based Design | [10.1109/asp-dac58780.2024.10473978](https://doi.org/10.1109/asp-dac58780.2024.10473978) | device | ✓ |
| 2024 | CICC | A 0.7cm2 3.5GHz, -31 dBm Sensitivity Batteryless 5G Energy Harvester Backscattering Chip for Asset Identification in IoT-Enabled Warehouses | [10.1109/cicc60959.2024.10529021](https://doi.org/10.1109/cicc60959.2024.10529021) | sensor/reference | ✓ |
| 2024 | CICC | A Secure Digital In-Memory Compute (IMC) Macro with Protections for Side-Channel and Bus Probing Attacks | [10.1109/cicc60959.2024.10529033](https://doi.org/10.1109/cicc60959.2024.10529033) | digital/EDA | ✓ |
| 2024 | DAC | DySpMM: From Fix to Dynamic for Sparse Matrix-Matrix Multiplication Accelerators | [10.1145/3649329.3657362](https://doi.org/10.1145/3649329.3657362) | digital/EDA | 待补 |
| 2024 | DAC | EPIM: Efficient Processing-In-Memory Accelerators based on Epitome | [10.1145/3649329.3657377](https://doi.org/10.1145/3649329.3657377) | digital/EDA | 待补 |
| 2024 | DAC | Invited: Automatic Hardware/Software Design for High-Speed Autonomous Unmanned Aerial Vehicles Guided by a Flight Model | [10.1145/3649329.3663516](https://doi.org/10.1145/3649329.3663516) | digital/EDA | 待补 |
| 2024 | DAC | Invited: New Solutions on LLM Acceleration, Optimization, and Application | [10.1145/3649329.3663517](https://doi.org/10.1145/3649329.3663517) | digital/EDA | 待补 |
| 2024 | DATE | A Data-Driven Analog Circuit Synthesizer with Automatic Topology Selection and Sizing | [10.23919/date58400.2024.10546840](https://doi.org/10.23919/date58400.2024.10546840) | digital/EDA | 待补 |
| 2024 | DATE | Analog Transistor Placement Optimization Considering Nonlinear Spatial Variations | [10.23919/date58400.2024.10546584](https://doi.org/10.23919/date58400.2024.10546584) | device | 待补 |
| 2024 | DATE | DyPIM: Dynamic-Inference-Enabled Processing - In-Memory Accelerator | [10.23919/date58400.2024.10546612](https://doi.org/10.23919/date58400.2024.10546612) | digital/EDA | 待补 |
| 2024 | DATE | Subgraph Extraction-Based Feedback-Guided Iterative Scheduling for HLS | [10.23919/date58400.2024.10546877](https://doi.org/10.23919/date58400.2024.10546877) | digital/EDA | 待补 |
| 2024 | ICCAD | Differentiable Edge-based OPC | [10.1145/3676536.3676764](https://doi.org/10.1145/3676536.3676764) | digital/EDA | 待补 |
| 2024 | ICCAD | PulseRF: Physics Augmented ML Modeling and Synthesis for High-Frequency RFIC Design | [10.1145/3676536.3676768](https://doi.org/10.1145/3676536.3676768) | digital/EDA | 待补 |
| 2024 | ICCAD | Towards Floating Point-Based Attention-Free LLM: Hybrid PIM with Non-Uniform Data Format and Reduced Multiplications | [10.1145/3676536.3676776](https://doi.org/10.1145/3676536.3676776) | digital/EDA | 待补 |
| 2024 | IEDM | Enhancement-Mode Multichannel MoS2 Transistor with Spacer Engineering and Design-Technology Co-Optimization Based on the 8″ Platform | [10.1109/iedm50854.2024.10873441](https://doi.org/10.1109/iedm50854.2024.10873441) | device | 待补 |
| 2024 | IEDM | Performance Optimization of GaN Based Optically Triggered Transistors | [10.1109/iedm50854.2024.10873587](https://doi.org/10.1109/iedm50854.2024.10873587) | device | 待补 |
| 2024 | ISSCC | 12.5 A Packageless Anti-Tampering Tag Utilizing Unclonable Sub-THz Wave Scattering at the Chip-Item Interface | [10.1109/isscc49657.2024.10454498](https://doi.org/10.1109/isscc49657.2024.10454498) | sensor/reference | 待补 |
| 2024 | JSSC | A 1.54-mm2, 264-GHz Wake-Up Receiver With Integrated Cryptographic Authentication for Ultra-Miniaturized Platforms | [10.1109/jssc.2023.3332504](https://doi.org/10.1109/jssc.2023.3332504) | sensor/reference | 待补 |
| 2024 | JSSC | A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC With Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET | [10.1109/jssc.2023.3338686](https://doi.org/10.1109/jssc.2023.3338686) | ADC/DAC | 待补 |
| 2024 | JSSC | An Energy-Efficient Neural Network Accelerator With Improved Resilience Against Fault Attacks | [10.1109/jssc.2024.3374638](https://doi.org/10.1109/jssc.2024.3374638) | digital/EDA | 待补 |
| 2024 | TCAD | AutoAI2C: An Automated Hardware Generator for DNN Acceleration on Both FPGA and ASIC | [10.1109/tcad.2024.3393428](https://doi.org/10.1109/tcad.2024.3393428) | digital/EDA | 待补 |
| 2024 | TCAD | ISOP+: Machine Learning-Assisted Inverse Stack-Up Optimization for Advanced Package Design | [10.1109/tcad.2023.3305934](https://doi.org/10.1109/tcad.2023.3305934) | digital/EDA | 待补 |
| 2024 | TCAD | PiPSim: A Behavior-Level Modeling Tool for CNN Processing-in-Pixel Accelerators | [10.1109/tcad.2023.3305574](https://doi.org/10.1109/tcad.2023.3305574) | digital/EDA | 待补 |
| 2024 | TCAD | TDPP: 2-D Permutation-Based Protection of Memristive Deep Neural Networks | [10.1109/tcad.2023.3322351](https://doi.org/10.1109/tcad.2023.3322351) | digital/EDA | 待补 |
| 2024 | TCAD | Ultrafast Source Mask Optimization via Conditional Discrete Diffusion | [10.1109/tcad.2024.3361400](https://doi.org/10.1109/tcad.2024.3361400) | digital/EDA | 待补 |
| 2023 | ASP-DAC | APOSTLE | [10.1145/3566097.3567880](https://doi.org/10.1145/3566097.3567880) | digital/EDA | 待补 |
| 2023 | ASP-DAC | NTGAT | [10.1145/3566097.3567869](https://doi.org/10.1145/3566097.3567869) | digital/EDA | 待补 |
| 2023 | CICC | A 1.54mm2 Wake-Up Receiver Based on THz Carrier Wave and Integrated Cryptographic Authentication | [10.1109/cicc57935.2023.10121285](https://doi.org/10.1109/cicc57935.2023.10121285) | sensor/reference | 待补 |
| 2023 | CICC | Sniff-SAR: A 9.8fJ/c.-s 12b secure ADC with detectiondriven protection against power and EM side-channel attack | [10.1109/cicc57935.2023.10121323](https://doi.org/10.1109/cicc57935.2023.10121323) | ADC/DAC | 待补 |
| 2023 | DAC | AccShield: a New Trusted Execution Environment with Machine-Learning Accelerators | [10.1109/dac56929.2023.10247768](https://doi.org/10.1109/dac56929.2023.10247768) | digital/EDA | 待补 |
| 2023 | DAC | An Efficient Accelerator for Point-based and Voxel-based Point Cloud Neural Networks | [10.1109/dac56929.2023.10247806](https://doi.org/10.1109/dac56929.2023.10247806) | digital/EDA | 待补 |
| 2023 | DAC | Memory-Efficient and Real-Time SPAD-based dToF Depth Sensor with Spatial and Statistical Correlation | [10.1109/dac56929.2023.10247771](https://doi.org/10.1109/dac56929.2023.10247771) | sensor/reference | 待补 |
| 2023 | DAC | PIM-HLS: An Automatic Hardware Generation Tool for Heterogeneous Processing-In-Memory-based Neural Network Accelerators | [10.1109/dac56929.2023.10247755](https://doi.org/10.1109/dac56929.2023.10247755) | digital/EDA | 待补 |
| 2023 | DAC | Processing-In-Hierarchical-Memory Architecture for Billion-Scale Approximate Nearest Neighbor Search | [10.1109/dac56929.2023.10247946](https://doi.org/10.1109/dac56929.2023.10247946) | digital/EDA | 待补 |
| 2023 | DATE | CLAP: Locality Aware and Parallel Triangle Counting with Content Addressable Memory | [10.23919/date56975.2023.10136997](https://doi.org/10.23919/date56975.2023.10136997) | digital/EDA | 待补 |
| 2023 | DATE | ISOP: Machine Learning-Assisted Inverse Stack-Up Optimization for Advanced Package Design | [10.23919/date56975.2023.10137055](https://doi.org/10.23919/date56975.2023.10137055) | digital/EDA | 待补 |
| 2023 | DATE | Minimizing Communication Conflicts in Network-On-Chip Based Processing-In-Memory Architecture | [10.23919/date56975.2023.10137203](https://doi.org/10.23919/date56975.2023.10137203) | digital/EDA | 待补 |
| 2023 | ESSCIRC | An Energy-Efficient Neural Network Accelerator with Improved Protections Against Fault-Attacks | [10.1109/esscirc59616.2023.10268746](https://doi.org/10.1109/esscirc59616.2023.10268746) | digital/EDA | 待补 |
| 2023 | ICCAD | A Point Transformer Accelerator with Fine-Grained Pipelines and Distribution-Aware Dynamic FPS | [10.1109/iccad57390.2023.10323766](https://doi.org/10.1109/iccad57390.2023.10323766) | digital/EDA | 待补 |
| 2023 | ICCAD | Practical Layout-Aware Analog/Mixed-Signal Design Automation with Bayesian Neural Networks | [10.1109/iccad57390.2023.10323923](https://doi.org/10.1109/iccad57390.2023.10323923) | digital/EDA | 待补 |
| 2023 | ICCAD | SSDe: FPGA-Based SSD Express Emulation Framework | [10.1109/iccad57390.2023.10323737](https://doi.org/10.1109/iccad57390.2023.10323737) | digital/EDA | 待补 |
| 2023 | ICCAD | TSTC: Two-Level Sparsity Tensor Core Enabling both Algorithm Flexibility and Hardware Efficiency | [10.1109/iccad57390.2023.10323775](https://doi.org/10.1109/iccad57390.2023.10323775) | digital/EDA | 待补 |
| 2023 | ISCAS | A Three-Step Multi-Resolution Time-to-Digital Converter | [10.1109/iscas46773.2023.10181803](https://doi.org/10.1109/iscas46773.2023.10181803) | ADC/DAC | 待补 |
| 2023 | JSSC | A Bandwidth-Adaptive Pipelined SAR ADC With Three-Stage Cascoded Floating Inverter Amplifier | [10.1109/jssc.2023.3268719](https://doi.org/10.1109/jssc.2023.3268719) | ADC/DAC | 待补 |
| 2023 | JSSC | A Threshold Implementation-Based Neural Network Accelerator With Power and Electromagnetic Side-Channel Countermeasures | [10.1109/jssc.2022.3215670](https://doi.org/10.1109/jssc.2022.3215670) | digital/EDA | 待补 |
| 2023 | JSSC | A Threshold-Based Bioluminescence Detector With a CMOS-Integrated Photodiode Array in 65 nm for a Multi-Diagnostic Ingestible Capsule | [10.1109/jssc.2022.3197465](https://doi.org/10.1109/jssc.2022.3197465) | sensor/reference | 待补 |
| 2023 | JSSC | An In-Memory-Computing Charge-Domain Ternary CNN Classifier | [10.1109/jssc.2023.3238725](https://doi.org/10.1109/jssc.2023.3238725) | digital/EDA | 待补 |
| 2023 | TCAD | Adaptive Multidimensional Parallel Fault Simulation Framework on Heterogeneous System | [10.1109/tcad.2022.3213617](https://doi.org/10.1109/tcad.2022.3213617) | digital/EDA | 待补 |
| 2023 | TCAD | CoGNN: An Algorithm-Hardware Co-Design Approach to Accelerate GNN Inference With Minibatch Sampling | [10.1109/tcad.2023.3279302](https://doi.org/10.1109/tcad.2023.3279302) | digital/EDA | 待补 |
| 2023 | TCAD | ELight: Toward Efficient and Aging-Resilient Photonic In-Memory Neurocomputing | [10.1109/tcad.2022.3180969](https://doi.org/10.1109/tcad.2022.3180969) | wireline/optical | 待补 |
| 2023 | TCAD | Gibbon: An Efficient Co-Exploration Framework of NN Model and Processing-In-Memory Architecture | [10.1109/tcad.2023.3262201](https://doi.org/10.1109/tcad.2023.3262201) | digital/EDA | 待补 |
| 2023 | TCAD | Hierarchical Analog and Mixed-Signal Circuit Placement Considering System Signal Flow | [10.1109/tcad.2022.3230367](https://doi.org/10.1109/tcad.2022.3230367) | digital/EDA | 待补 |
| 2023 | TCAD | Interactive Analog Layout Editing With Instant Placement and Routing Legalization | [10.1109/tcad.2022.3190234](https://doi.org/10.1109/tcad.2022.3190234) | digital/EDA | 待补 |
| 2023 | TCAD | MNSIM 2.0: A Behavior-Level Modeling Tool for Processing-In-Memory Architectures | [10.1109/tcad.2023.3251696](https://doi.org/10.1109/tcad.2023.3251696) | digital/EDA | 待补 |
| 2023 | TCAD | SqueezeLight: A Multi-Operand Ring-Based Optical Neural Network With Cross-Layer Scalability | [10.1109/tcad.2022.3189567](https://doi.org/10.1109/tcad.2022.3189567) | wireline/optical | 待补 |
| 2023 | TCAS-I | FeFET-Based Logic-in-Memory Supporting SA-Free Write-Back and Fully Dynamic Access With Reduced Bitline Charging Activity and Recycled Bitline Charge | [10.1109/tcsi.2023.3251961](https://doi.org/10.1109/tcsi.2023.3251961) | digital/EDA | 待补 |
| 2023 | TED | AlGaN/GaN-Based Multimetal Gated High-Electron-Mobility Transistor With Improved Linearity | [10.1109/ted.2023.3311422](https://doi.org/10.1109/ted.2023.3311422) | device | 待补 |
| 2023 | TED | Highly Scaled GaN Complementary Technology on a Silicon Substrate | [10.1109/ted.2023.3247684](https://doi.org/10.1109/ted.2023.3247684) | device | 待补 |
| 2023 | VLSI | A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC with Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET | [10.23919/vlsitechnologyandcir57934.2023.10185279](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185279) | ADC/DAC | 待补 |
| 2023 | VLSI | Towards DTCO in High Temperature GaN-on-Si Technology: Arithmetic Logic Unit at 300 °C and CAD Framework up to 500 °C | [10.23919/vlsitechnologyandcir57934.2023.10185364](https://doi.org/10.23919/vlsitechnologyandcir57934.2023.10185364) | device | 待补 |
| 2022 | ASP-DAC | Automating Analog Constraint Extraction: From Heuristics to Learning: (Invited Paper) | [10.1109/asp-dac52403.2022.9712488](https://doi.org/10.1109/asp-dac52403.2022.9712488) | digital/EDA | 待补 |
| 2022 | ASP-DAC | DREAMPlaceFPGA: An Open-Source Analytical Placer for Large Scale Heterogeneous FPGAs using Deep-Learning Toolkit | [10.1109/asp-dac52403.2022.9712562](https://doi.org/10.1109/asp-dac52403.2022.9712562) | digital/EDA | 待补 |
| 2022 | ASP-DAC | ELight: Enabling Efficient Photonic In-Memory Neurocomputing with Life Enhancement | [10.1109/asp-dac52403.2022.9712497](https://doi.org/10.1109/asp-dac52403.2022.9712497) | wireline/optical | 待补 |
| 2022 | ASP-DAC | Generative-Adversarial-Network-Guided Well-Aware Placement for Analog Circuits | [10.1109/asp-dac52403.2022.9712592](https://doi.org/10.1109/asp-dac52403.2022.9712592) | digital/EDA | 待补 |
| 2022 | ASP-DAC | HiKonv: High Throughput Quantized Convolution With Novel Bit-wise Management and Computation | [10.1109/asp-dac52403.2022.9712553](https://doi.org/10.1109/asp-dac52403.2022.9712553) | digital/EDA | 待补 |
| 2022 | ASP-DAC | Reinforcement Learning for Electronic Design Automation: Case Studies and Perspectives: (Invited Paper) | [10.1109/asp-dac52403.2022.9712578](https://doi.org/10.1109/asp-dac52403.2022.9712578) | digital/EDA | 待补 |
| 2022 | CICC | Randomized Switching SAR (RS-SAR) ADC Protections for Power and Electromagnetic Side Channel Security | [10.1109/cicc53496.2022.9772837](https://doi.org/10.1109/cicc53496.2022.9772837) | ADC/DAC | 待补 |
| 2022 | DAC | A timing engine inspired graph neural network model for pre-routing slack prediction | [10.1145/3489517.3530597](https://doi.org/10.1145/3489517.3530597) | digital/EDA | 待补 |
| 2022 | DAC | ADEPT | [10.1145/3489517.3530562](https://doi.org/10.1145/3489517.3530562) | digital/EDA | 待补 |
| 2022 | DAC | Heuristic adaptability to input dynamics for SpMM on GPUs | [10.1145/3489517.3530508](https://doi.org/10.1145/3489517.3530508) | digital/EDA | 待补 |
| 2022 | DAC | QOC | [10.1145/3489517.3530495](https://doi.org/10.1145/3489517.3530495) | digital/EDA | 待补 |
| 2022 | DAC | QuantumNAT | [10.1145/3489517.3530400](https://doi.org/10.1145/3489517.3530400) | digital/EDA | 待补 |
| 2022 | DAC | ScaleHLS | [10.1145/3489517.3530631](https://doi.org/10.1145/3489517.3530631) | digital/EDA | 待补 |
| 2022 | DATE | Exploiting Parallelism with Vertex-Clustering in Processing-In-Memory-based GCN Accelerators | [10.23919/date54114.2022.9774537](https://doi.org/10.23919/date54114.2022.9774537) | digital/EDA | 待补 |
| 2022 | DATE | Gibbon: Efficient Co-Exploration of NN Model and Processing-In-Memory Architecture | [10.23919/date54114.2022.9774605](https://doi.org/10.23919/date54114.2022.9774605) | digital/EDA | 待补 |
| 2022 | DATE | Routability-Aware Placement for Advanced FinFET Mixed-Signal Circuits using Satisfiability Modulo Theories | [10.23919/date54114.2022.9774766](https://doi.org/10.23919/date54114.2022.9774766) | digital/EDA | 待补 |
| 2022 | ICCAD | Fuse and Mix | [10.1145/3508352.3549449](https://doi.org/10.1145/3508352.3549449) | digital/EDA | 待补 |
| 2022 | ICCAD | Qilin | [10.1145/3508352.3549431](https://doi.org/10.1145/3508352.3549431) | digital/EDA | 待补 |
| 2022 | ICCAD | TAG | [10.1145/3508352.3549384](https://doi.org/10.1145/3508352.3549384) | digital/EDA | 待补 |
| 2022 | ICCAD | TorchQuantum Case Study for Robust Quantum Circuits | [10.1145/3508352.3561118](https://doi.org/10.1145/3508352.3561118) | digital/EDA | 待补 |
| 2022 | IEDM | Highly-Scaled Self-Aligned GaN Complementary Technology on a GaN-on-Si Platform | [10.1109/iedm45625.2022.10019401](https://doi.org/10.1109/iedm45625.2022.10019401) | device | 待补 |
| 2022 | ISSCC | A ThreshoId-ImpIementation-Based Neural-Network Accelerator Securing Model Parameters and Inputs Against Power Side-Channel Attacks | [10.1109/isscc42614.2022.9731598](https://doi.org/10.1109/isscc42614.2022.9731598) | digital/EDA | 待补 |
| 2022 | JSSC | A 0.31-THz Orbital-Angular-Momentum (OAM) Wave Transceiver in CMOS With Bits-to-OAM Mode Mapping | [10.1109/jssc.2022.3141366](https://doi.org/10.1109/jssc.2022.3141366) | transceiver/RF | 待补 |
| 2022 | JSSC | A Broadband Spectrum Channelizer With PWM-LO-Based Sub-Band Gain Control | [10.1109/jssc.2021.3138444](https://doi.org/10.1109/jssc.2021.3138444) | transceiver/RF | 待补 |
| 2022 | RFIC | A Dual-Antenna, 263-GHz Energy Harvester in CMOS for Ultra-Miniaturized Platforms with 13.6% RF-to-DC Conversion Efficiency at −8 dBm Input Power | [10.1109/rfic54546.2022.9863171](https://doi.org/10.1109/rfic54546.2022.9863171) | power | 待补 |
| 2022 | RFIC | A Feedback-Based N-Path Receiver with Reduced Input-Node Harmonic Response | [10.1109/rfic54546.2022.9863091](https://doi.org/10.1109/rfic54546.2022.9863091) | transceiver/RF | 待补 |
| 2022 | TCAD | An Efficient Analog Circuit Sizing Method Based on Machine Learning Assisted Global Optimization | [10.1109/tcad.2021.3081405](https://doi.org/10.1109/tcad.2021.3081405) | digital/EDA | 待补 |
| 2022 | TCAD | elfPlace: Electrostatics-Based Placement for Large-Scale Heterogeneous FPGAs | [10.1109/tcad.2021.3053191](https://doi.org/10.1109/tcad.2021.3053191) | digital/EDA | 待补 |
| 2022 | TCAD | Exploring HW/SW Co-Design for Video Analysis on CPU-FPGA Heterogeneous Systems | [10.1109/tcad.2021.3093398](https://doi.org/10.1109/tcad.2021.3093398) | digital/EDA | 待补 |
| 2022 | TCAD | Exploring the Potential of Low-Bit Training of Convolutional Neural Networks | [10.1109/tcad.2022.3151820](https://doi.org/10.1109/tcad.2022.3151820) | digital/EDA | 待补 |
| 2022 | TCAD | INCAME: Interruptible CNN Accelerator for Multirobot Exploration | [10.1109/tcad.2021.3072340](https://doi.org/10.1109/tcad.2021.3072340) | digital/EDA | 待补 |
| 2022 | TCAS-II | Algorithm/Accelerator Co-Design and Co-Search for Edge AI | [10.1109/tcsii.2022.3179229](https://doi.org/10.1109/tcsii.2022.3179229) | digital/EDA | 待补 |
| 2022 | VLSI | RaM-SAR: A Low Energy and Area Overhead, 11.3fJ/conv.-step 12b 25MS/s Secure Random-Mapping SAR ADC with Power and EM Side-channel Attack Resilience | [10.1109/vlsitechnologyandcir46769.2022.9830365](https://doi.org/10.1109/vlsitechnologyandcir46769.2022.9830365) | ADC/DAC | 待补 |
| 2021 | ASP-DAC | Accelerate Non-unit Stride Convolutions with Winograd Algorithms | [10.1145/3394885.3431534](https://doi.org/10.1145/3394885.3431534) | digital/EDA | 待补 |
| 2021 | ASP-DAC | Efficient Computing Platform Design for Autonomous Driving Systems | [10.1145/3394885.3431620](https://doi.org/10.1145/3394885.3431620) | digital/EDA | 待补 |
| 2021 | ASP-DAC | Layout Symmetry Annotation for Analog Circuits with Graph Neural Networks | [10.1145/3394885.3431545](https://doi.org/10.1145/3394885.3431545) | digital/EDA | 待补 |
| 2021 | ASP-DAC | Mixed Precision Quantization for ReRAM-based DNN Inference Accelerators | [10.1145/3394885.3431554](https://doi.org/10.1145/3394885.3431554) | digital/EDA | 待补 |
| 2021 | ASP-DAC | Reliability-Aware Training and Performance Modeling for Processing-In-Memory Systems | [10.1145/3394885.3431633](https://doi.org/10.1145/3394885.3431633) | digital/EDA | 待补 |
| 2021 | CICC | A Low-Power Elliptic Curve Pairing Crypto-Processor for Secure Embedded Blockchain and Functional Encryption | [10.1109/cicc51472.2021.9431552](https://doi.org/10.1109/cicc51472.2021.9431552) | digital/EDA | 待补 |
| 2021 | CICC | MAGICAL 1.0: An Open-Source Fully-Automated AMS Layout Synthesis Framework Verified With a 40-nm 1GS/s Δ∑ ADC | [10.1109/cicc51472.2021.9431521](https://doi.org/10.1109/cicc51472.2021.9431521) | ADC/DAC | 待补 |
| 2021 | CICC | Zero-Crossing-Based Bio-Engineered Sensor | [10.1109/cicc51472.2021.9431409](https://doi.org/10.1109/cicc51472.2021.9431409) | sensor/reference | 待补 |
| 2021 | DAC | DNN-Opt: An RL Inspired Optimization for Analog Circuit Sizing using Deep Neural Networks | [10.1109/dac18074.2021.9586139](https://doi.org/10.1109/dac18074.2021.9586139) | digital/EDA | 待补 |
| 2021 | DAC | F-CAD: A Framework to Explore Hardware Accelerators for Codec Avatar Decoding | [10.1109/dac18074.2021.9586192](https://doi.org/10.1109/dac18074.2021.9586192) | digital/EDA | 待补 |
| 2021 | DAC | Interactive Analog Layout Editing with Instant Placement Legalization | [10.1109/dac18074.2021.9586234](https://doi.org/10.1109/dac18074.2021.9586234) | digital/EDA | 待补 |
| 2021 | DAC | Skew-Oblivious Data Routing for Data Intensive Applications on FPGAs with HLS | [10.1109/dac18074.2021.9586184](https://doi.org/10.1109/dac18074.2021.9586184) | digital/EDA | 待补 |
| 2021 | DAC | Universal Symmetry Constraint Extraction for Analog and Mixed-Signal Circuits with Graph Neural Networks | [10.1109/dac18074.2021.9586211](https://doi.org/10.1109/dac18074.2021.9586211) | digital/EDA | 待补 |
| 2021 | DATE | Logic Synthesis Meets Machine Learning: Trading Exactness for Generalization | [10.23919/date51398.2021.9473972](https://doi.org/10.23919/date51398.2021.9473972) | digital/EDA | 待补 |
| 2021 | DATE | O2NN: Optical Neural Networks with Differential Detection-Enabled Optical Operands | [10.23919/date51398.2021.9474203](https://doi.org/10.23919/date51398.2021.9474203) | wireline/optical | 待补 |
| 2021 | DATE | Parasitic-Aware Analog Circuit Sizing with Graph Neural Networks and Bayesian Optimization | [10.23919/date51398.2021.9474253](https://doi.org/10.23919/date51398.2021.9474253) | digital/EDA | 待补 |
| 2021 | DATE | SqueezeLight: Towards Scalable Optical Neural Networks with Multi-Operand Ring Resonators | [10.23919/date51398.2021.9474147](https://doi.org/10.23919/date51398.2021.9474147) | wireline/optical | 待补 |
| 2021 | ICCAD | OpenSAR: An Open Source Automated End-to-end SAR ADC Compiler | [10.1109/iccad51958.2021.9643494](https://doi.org/10.1109/iccad51958.2021.9643494) | ADC/DAC | 待补 |
| 2021 | ICCAD | Rerec: In-ReRAM Acceleration with Access-Aware Mapping for Personalized Recommendation | [10.1109/iccad51958.2021.9643573](https://doi.org/10.1109/iccad51958.2021.9643573) | digital/EDA | 待补 |
| 2021 | ISSCC | 27.4 A 0.4-to-40MS/s 75.7dB-SNDR Fully Dynamic Event-Driven Pipelined ADC with 3-Stage Cascoded Floating Inverter Amplifier | [10.1109/isscc42613.2021.9365753](https://doi.org/10.1109/isscc42613.2021.9365753) | ADC/DAC | 待补 |
| 2021 | ISSCC | 5.5 A 770 kS/s Duty-Cycled Integrated-Fluxgate Magnetometer for Contactless Current Sensing | [10.1109/isscc42613.2021.9365837](https://doi.org/10.1109/isscc42613.2021.9365837) | sensor/reference | 待补 |
| 2021 | JSSC | CMOS THz-ID: A 1.6-mm² Package-Less Identification Tag Using Asymmetric Cryptography and 260-GHz Far-Field Backscatter Communication | [10.1109/jssc.2020.3015717](https://doi.org/10.1109/jssc.2020.3015717) | sensor/reference | 待补 |
| 2021 | JSSC | S2ADC: A 12-bit, 1.25-MS/s Secure SAR ADC With Power Side-Channel Attack Resistance | [10.1109/jssc.2020.3027806](https://doi.org/10.1109/jssc.2020.3027806) | ADC/DAC | 待补 |
| 2021 | RFIC | A 0.31THz CMOS Uniform Circular Antenna Array Enabling Generation/Detection of Waves with Orbital-Angular Momentum | [10.1109/rfic51843.2021.9490402](https://doi.org/10.1109/rfic51843.2021.9490402) | transceiver/RF | 待补 |
| 2021 | TCAD | A Novel and Unified Full-Chip CMP Model Aware Dummy Fill Insertion Framework With SQP-Based Optimization Method | [10.1109/tcad.2020.3001380](https://doi.org/10.1109/tcad.2020.3001380) | digital/EDA | 待补 |
| 2021 | TCAD | DREAMPlace: Deep Learning Toolkit-Enabled GPU Acceleration for Modern VLSI Placement | [10.1109/tcad.2020.3003843](https://doi.org/10.1109/tcad.2020.3003843) | digital/EDA | 待补 |
| 2021 | TCAD | GAN-SRAF: Subresolution Assist Feature Generation Using Generative Adversarial Networks | [10.1109/tcad.2020.2995338](https://doi.org/10.1109/tcad.2020.2995338) | device | 待补 |
| 2021 | TCAD | OpenMPL: An Open-Source Layout Decomposer | [10.1109/tcad.2020.3042175](https://doi.org/10.1109/tcad.2020.3042175) | digital/EDA | 待补 |
| 2021 | TCAD | Toward Hardware-Efficient Optical Neural Networks: Beyond FFT Architecture via Joint Learnability | [10.1109/tcad.2020.3027649](https://doi.org/10.1109/tcad.2020.3027649) | wireline/optical | 待补 |

## 暂缓：待逐 DOI 复核

以下 119 篇因 Crossref 429 未完成逐 DOI 复核，合并前须补复核（标题/container/年份/作者顺序），不一致者剔除：

- 2024 DAC「DySpMM: From Fix to Dynamic for Sparse Matrix-Matrix Multiplication Accelerators」（10.1145/3649329.3657362）
- 2024 DAC「EPIM: Efficient Processing-In-Memory Accelerators based on Epitome」（10.1145/3649329.3657377）
- 2024 DAC「Invited: Automatic Hardware/Software Design for High-Speed Autonomous Unmanned Aerial Vehicles Guided by a Flight Model」（10.1145/3649329.3663516）
- 2024 DAC「Invited: New Solutions on LLM Acceleration, Optimization, and Application」（10.1145/3649329.3663517）
- 2024 DATE「A Data-Driven Analog Circuit Synthesizer with Automatic Topology Selection and Sizing」（10.23919/date58400.2024.10546840）
- 2024 DATE「Analog Transistor Placement Optimization Considering Nonlinear Spatial Variations」（10.23919/date58400.2024.10546584）
- 2024 DATE「DyPIM: Dynamic-Inference-Enabled Processing - In-Memory Accelerator」（10.23919/date58400.2024.10546612）
- 2024 DATE「Subgraph Extraction-Based Feedback-Guided Iterative Scheduling for HLS」（10.23919/date58400.2024.10546877）
- 2024 ICCAD「Differentiable Edge-based OPC」（10.1145/3676536.3676764）
- 2024 ICCAD「PulseRF: Physics Augmented ML Modeling and Synthesis for High-Frequency RFIC Design」（10.1145/3676536.3676768）
- 2024 ICCAD「Towards Floating Point-Based Attention-Free LLM: Hybrid PIM with Non-Uniform Data Format and Reduced Multiplications」（10.1145/3676536.3676776）
- 2024 IEDM「Enhancement-Mode Multichannel MoS2 Transistor with Spacer Engineering and Design-Technology Co-Optimization Based on the 8″ Platform」（10.1109/iedm50854.2024.10873441）
- 2024 IEDM「Performance Optimization of GaN Based Optically Triggered Transistors」（10.1109/iedm50854.2024.10873587）
- 2024 ISSCC「12.5 A Packageless Anti-Tampering Tag Utilizing Unclonable Sub-THz Wave Scattering at the Chip-Item Interface」（10.1109/isscc49657.2024.10454498）
- 2024 JSSC「A 1.54-mm2, 264-GHz Wake-Up Receiver With Integrated Cryptographic Authentication for Ultra-Miniaturized Platforms」（10.1109/jssc.2023.3332504）
- 2024 JSSC「A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC With Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET」（10.1109/jssc.2023.3338686）
- 2024 JSSC「An Energy-Efficient Neural Network Accelerator With Improved Resilience Against Fault Attacks」（10.1109/jssc.2024.3374638）
- 2024 TCAD「AutoAI2C: An Automated Hardware Generator for DNN Acceleration on Both FPGA and ASIC」（10.1109/tcad.2024.3393428）
- 2024 TCAD「ISOP+: Machine Learning-Assisted Inverse Stack-Up Optimization for Advanced Package Design」（10.1109/tcad.2023.3305934）
- 2024 TCAD「PiPSim: A Behavior-Level Modeling Tool for CNN Processing-in-Pixel Accelerators」（10.1109/tcad.2023.3305574）
- 2024 TCAD「TDPP: 2-D Permutation-Based Protection of Memristive Deep Neural Networks」（10.1109/tcad.2023.3322351）
- 2024 TCAD「Ultrafast Source Mask Optimization via Conditional Discrete Diffusion」（10.1109/tcad.2024.3361400）
- 2023 ASP-DAC「APOSTLE」（10.1145/3566097.3567880）
- 2023 ASP-DAC「NTGAT」（10.1145/3566097.3567869）
- 2023 CICC「A 1.54mm2 Wake-Up Receiver Based on THz Carrier Wave and Integrated Cryptographic Authentication」（10.1109/cicc57935.2023.10121285）
- 2023 CICC「Sniff-SAR: A 9.8fJ/c.-s 12b secure ADC with detectiondriven protection against power and EM side-channel attack」（10.1109/cicc57935.2023.10121323）
- 2023 DAC「AccShield: a New Trusted Execution Environment with Machine-Learning Accelerators」（10.1109/dac56929.2023.10247768）
- 2023 DAC「An Efficient Accelerator for Point-based and Voxel-based Point Cloud Neural Networks」（10.1109/dac56929.2023.10247806）
- 2023 DAC「Memory-Efficient and Real-Time SPAD-based dToF Depth Sensor with Spatial and Statistical Correlation」（10.1109/dac56929.2023.10247771）
- 2023 DAC「PIM-HLS: An Automatic Hardware Generation Tool for Heterogeneous Processing-In-Memory-based Neural Network Accelerators」（10.1109/dac56929.2023.10247755）
- 2023 DAC「Processing-In-Hierarchical-Memory Architecture for Billion-Scale Approximate Nearest Neighbor Search」（10.1109/dac56929.2023.10247946）
- 2023 DATE「CLAP: Locality Aware and Parallel Triangle Counting with Content Addressable Memory」（10.23919/date56975.2023.10136997）
- 2023 DATE「ISOP: Machine Learning-Assisted Inverse Stack-Up Optimization for Advanced Package Design」（10.23919/date56975.2023.10137055）
- 2023 DATE「Minimizing Communication Conflicts in Network-On-Chip Based Processing-In-Memory Architecture」（10.23919/date56975.2023.10137203）
- 2023 ESSCIRC「An Energy-Efficient Neural Network Accelerator with Improved Protections Against Fault-Attacks」（10.1109/esscirc59616.2023.10268746）
- 2023 ICCAD「A Point Transformer Accelerator with Fine-Grained Pipelines and Distribution-Aware Dynamic FPS」（10.1109/iccad57390.2023.10323766）
- 2023 ICCAD「Practical Layout-Aware Analog/Mixed-Signal Design Automation with Bayesian Neural Networks」（10.1109/iccad57390.2023.10323923）
- 2023 ICCAD「SSDe: FPGA-Based SSD Express Emulation Framework」（10.1109/iccad57390.2023.10323737）
- 2023 ICCAD「TSTC: Two-Level Sparsity Tensor Core Enabling both Algorithm Flexibility and Hardware Efficiency」（10.1109/iccad57390.2023.10323775）
- 2023 ISCAS「A Three-Step Multi-Resolution Time-to-Digital Converter」（10.1109/iscas46773.2023.10181803）
- 2023 JSSC「A Bandwidth-Adaptive Pipelined SAR ADC With Three-Stage Cascoded Floating Inverter Amplifier」（10.1109/jssc.2023.3268719）
- 2023 JSSC「A Threshold Implementation-Based Neural Network Accelerator With Power and Electromagnetic Side-Channel Countermeasures」（10.1109/jssc.2022.3215670）
- 2023 JSSC「A Threshold-Based Bioluminescence Detector With a CMOS-Integrated Photodiode Array in 65 nm for a Multi-Diagnostic Ingestible Capsule」（10.1109/jssc.2022.3197465）
- 2023 JSSC「An In-Memory-Computing Charge-Domain Ternary CNN Classifier」（10.1109/jssc.2023.3238725）
- 2023 TCAD「Adaptive Multidimensional Parallel Fault Simulation Framework on Heterogeneous System」（10.1109/tcad.2022.3213617）
- 2023 TCAD「CoGNN: An Algorithm-Hardware Co-Design Approach to Accelerate GNN Inference With Minibatch Sampling」（10.1109/tcad.2023.3279302）
- 2023 TCAD「ELight: Toward Efficient and Aging-Resilient Photonic In-Memory Neurocomputing」（10.1109/tcad.2022.3180969）
- 2023 TCAD「Gibbon: An Efficient Co-Exploration Framework of NN Model and Processing-In-Memory Architecture」（10.1109/tcad.2023.3262201）
- 2023 TCAD「Hierarchical Analog and Mixed-Signal Circuit Placement Considering System Signal Flow」（10.1109/tcad.2022.3230367）
- 2023 TCAD「Interactive Analog Layout Editing With Instant Placement and Routing Legalization」（10.1109/tcad.2022.3190234）
- 2023 TCAD「MNSIM 2.0: A Behavior-Level Modeling Tool for Processing-In-Memory Architectures」（10.1109/tcad.2023.3251696）
- 2023 TCAD「SqueezeLight: A Multi-Operand Ring-Based Optical Neural Network With Cross-Layer Scalability」（10.1109/tcad.2022.3189567）
- 2023 TCAS-I「FeFET-Based Logic-in-Memory Supporting SA-Free Write-Back and Fully Dynamic Access With Reduced Bitline Charging Activity and Recycled Bitline Charge」（10.1109/tcsi.2023.3251961）
- 2023 TED「AlGaN/GaN-Based Multimetal Gated High-Electron-Mobility Transistor With Improved Linearity」（10.1109/ted.2023.3311422）
- 2023 TED「Highly Scaled GaN Complementary Technology on a Silicon Substrate」（10.1109/ted.2023.3247684）
- 2023 VLSI「A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC with Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET」（10.23919/vlsitechnologyandcir57934.2023.10185279）
- 2023 VLSI「Towards DTCO in High Temperature GaN-on-Si Technology: Arithmetic Logic Unit at 300 °C and CAD Framework up to 500 °C」（10.23919/vlsitechnologyandcir57934.2023.10185364）
- 2022 ASP-DAC「Automating Analog Constraint Extraction: From Heuristics to Learning: (Invited Paper)」（10.1109/asp-dac52403.2022.9712488）
- 2022 ASP-DAC「DREAMPlaceFPGA: An Open-Source Analytical Placer for Large Scale Heterogeneous FPGAs using Deep-Learning Toolkit」（10.1109/asp-dac52403.2022.9712562）
- 2022 ASP-DAC「ELight: Enabling Efficient Photonic In-Memory Neurocomputing with Life Enhancement」（10.1109/asp-dac52403.2022.9712497）
- 2022 ASP-DAC「Generative-Adversarial-Network-Guided Well-Aware Placement for Analog Circuits」（10.1109/asp-dac52403.2022.9712592）
- 2022 ASP-DAC「HiKonv: High Throughput Quantized Convolution With Novel Bit-wise Management and Computation」（10.1109/asp-dac52403.2022.9712553）
- 2022 ASP-DAC「Reinforcement Learning for Electronic Design Automation: Case Studies and Perspectives: (Invited Paper)」（10.1109/asp-dac52403.2022.9712578）
- 2022 CICC「Randomized Switching SAR (RS-SAR) ADC Protections for Power and Electromagnetic Side Channel Security」（10.1109/cicc53496.2022.9772837）
- 2022 DAC「A timing engine inspired graph neural network model for pre-routing slack prediction」（10.1145/3489517.3530597）
- 2022 DAC「ADEPT」（10.1145/3489517.3530562）
- 2022 DAC「Heuristic adaptability to input dynamics for SpMM on GPUs」（10.1145/3489517.3530508）
- 2022 DAC「QOC」（10.1145/3489517.3530495）
- 2022 DAC「QuantumNAT」（10.1145/3489517.3530400）
- 2022 DAC「ScaleHLS」（10.1145/3489517.3530631）
- 2022 DATE「Exploiting Parallelism with Vertex-Clustering in Processing-In-Memory-based GCN Accelerators」（10.23919/date54114.2022.9774537）
- 2022 DATE「Gibbon: Efficient Co-Exploration of NN Model and Processing-In-Memory Architecture」（10.23919/date54114.2022.9774605）
- 2022 DATE「Routability-Aware Placement for Advanced FinFET Mixed-Signal Circuits using Satisfiability Modulo Theories」（10.23919/date54114.2022.9774766）
- 2022 ICCAD「Fuse and Mix」（10.1145/3508352.3549449）
- 2022 ICCAD「Qilin」（10.1145/3508352.3549431）
- 2022 ICCAD「TAG」（10.1145/3508352.3549384）
- 2022 ICCAD「TorchQuantum Case Study for Robust Quantum Circuits」（10.1145/3508352.3561118）
- 2022 IEDM「Highly-Scaled Self-Aligned GaN Complementary Technology on a GaN-on-Si Platform」（10.1109/iedm45625.2022.10019401）
- 2022 ISSCC「A ThreshoId-ImpIementation-Based Neural-Network Accelerator Securing Model Parameters and Inputs Against Power Side-Channel Attacks」（10.1109/isscc42614.2022.9731598）
- 2022 JSSC「A 0.31-THz Orbital-Angular-Momentum (OAM) Wave Transceiver in CMOS With Bits-to-OAM Mode Mapping」（10.1109/jssc.2022.3141366）
- 2022 JSSC「A Broadband Spectrum Channelizer With PWM-LO-Based Sub-Band Gain Control」（10.1109/jssc.2021.3138444）
- 2022 RFIC「A Dual-Antenna, 263-GHz Energy Harvester in CMOS for Ultra-Miniaturized Platforms with 13.6% RF-to-DC Conversion Efficiency at −8 dBm Input Power」（10.1109/rfic54546.2022.9863171）
- 2022 RFIC「A Feedback-Based N-Path Receiver with Reduced Input-Node Harmonic Response」（10.1109/rfic54546.2022.9863091）
- 2022 TCAD「An Efficient Analog Circuit Sizing Method Based on Machine Learning Assisted Global Optimization」（10.1109/tcad.2021.3081405）
- 2022 TCAD「elfPlace: Electrostatics-Based Placement for Large-Scale Heterogeneous FPGAs」（10.1109/tcad.2021.3053191）
- 2022 TCAD「Exploring HW/SW Co-Design for Video Analysis on CPU-FPGA Heterogeneous Systems」（10.1109/tcad.2021.3093398）
- 2022 TCAD「Exploring the Potential of Low-Bit Training of Convolutional Neural Networks」（10.1109/tcad.2022.3151820）
- 2022 TCAD「INCAME: Interruptible CNN Accelerator for Multirobot Exploration」（10.1109/tcad.2021.3072340）
- 2022 TCAS-II「Algorithm/Accelerator Co-Design and Co-Search for Edge AI」（10.1109/tcsii.2022.3179229）
- 2022 VLSI「RaM-SAR: A Low Energy and Area Overhead, 11.3fJ/conv.-step 12b 25MS/s Secure Random-Mapping SAR ADC with Power and EM Side-channel Attack Resilience」（10.1109/vlsitechnologyandcir46769.2022.9830365）
- 2021 ASP-DAC「Accelerate Non-unit Stride Convolutions with Winograd Algorithms」（10.1145/3394885.3431534）
- 2021 ASP-DAC「Efficient Computing Platform Design for Autonomous Driving Systems」（10.1145/3394885.3431620）
- 2021 ASP-DAC「Layout Symmetry Annotation for Analog Circuits with Graph Neural Networks」（10.1145/3394885.3431545）
- 2021 ASP-DAC「Mixed Precision Quantization for ReRAM-based DNN Inference Accelerators」（10.1145/3394885.3431554）
- 2021 ASP-DAC「Reliability-Aware Training and Performance Modeling for Processing-In-Memory Systems」（10.1145/3394885.3431633）
- 2021 CICC「A Low-Power Elliptic Curve Pairing Crypto-Processor for Secure Embedded Blockchain and Functional Encryption」（10.1109/cicc51472.2021.9431552）
- 2021 CICC「MAGICAL 1.0: An Open-Source Fully-Automated AMS Layout Synthesis Framework Verified With a 40-nm 1GS/s Δ∑ ADC」（10.1109/cicc51472.2021.9431521）
- 2021 CICC「Zero-Crossing-Based Bio-Engineered Sensor」（10.1109/cicc51472.2021.9431409）
- 2021 DAC「DNN-Opt: An RL Inspired Optimization for Analog Circuit Sizing using Deep Neural Networks」（10.1109/dac18074.2021.9586139）
- 2021 DAC「F-CAD: A Framework to Explore Hardware Accelerators for Codec Avatar Decoding」（10.1109/dac18074.2021.9586192）
- 2021 DAC「Interactive Analog Layout Editing with Instant Placement Legalization」（10.1109/dac18074.2021.9586234）
- 2021 DAC「Skew-Oblivious Data Routing for Data Intensive Applications on FPGAs with HLS」（10.1109/dac18074.2021.9586184）
- 2021 DAC「Universal Symmetry Constraint Extraction for Analog and Mixed-Signal Circuits with Graph Neural Networks」（10.1109/dac18074.2021.9586211）
- 2021 DATE「Logic Synthesis Meets Machine Learning: Trading Exactness for Generalization」（10.23919/date51398.2021.9473972）
- 2021 DATE「O2NN: Optical Neural Networks with Differential Detection-Enabled Optical Operands」（10.23919/date51398.2021.9474203）
- 2021 DATE「Parasitic-Aware Analog Circuit Sizing with Graph Neural Networks and Bayesian Optimization」（10.23919/date51398.2021.9474253）
- 2021 DATE「SqueezeLight: Towards Scalable Optical Neural Networks with Multi-Operand Ring Resonators」（10.23919/date51398.2021.9474147）
- 2021 ICCAD「OpenSAR: An Open Source Automated End-to-end SAR ADC Compiler」（10.1109/iccad51958.2021.9643494）
- 2021 ICCAD「Rerec: In-ReRAM Acceleration with Access-Aware Mapping for Personalized Recommendation」（10.1109/iccad51958.2021.9643573）
- 2021 ISSCC「27.4 A 0.4-to-40MS/s 75.7dB-SNDR Fully Dynamic Event-Driven Pipelined ADC with 3-Stage Cascoded Floating Inverter Amplifier」（10.1109/isscc42613.2021.9365753）
- 2021 ISSCC「5.5 A 770 kS/s Duty-Cycled Integrated-Fluxgate Magnetometer for Contactless Current Sensing」（10.1109/isscc42613.2021.9365837）
- 2021 JSSC「CMOS THz-ID: A 1.6-mm² Package-Less Identification Tag Using Asymmetric Cryptography and 260-GHz Far-Field Backscatter Communication」（10.1109/jssc.2020.3015717）
- 2021 JSSC「S2ADC: A 12-bit, 1.25-MS/s Secure SAR ADC With Power Side-Channel Attack Resistance」（10.1109/jssc.2020.3027806）
- 2021 RFIC「A 0.31THz CMOS Uniform Circular Antenna Array Enabling Generation/Detection of Waves with Orbital-Angular Momentum」（10.1109/rfic51843.2021.9490402）
- 2021 TCAD「A Novel and Unified Full-Chip CMP Model Aware Dummy Fill Insertion Framework With SQP-Based Optimization Method」（10.1109/tcad.2020.3001380）
- 2021 TCAD「DREAMPlace: Deep Learning Toolkit-Enabled GPU Acceleration for Modern VLSI Placement」（10.1109/tcad.2020.3003843）
- 2021 TCAD「GAN-SRAF: Subresolution Assist Feature Generation Using Generative Adversarial Networks」（10.1109/tcad.2020.2995338）
- 2021 TCAD「OpenMPL: An Open-Source Layout Decomposer」（10.1109/tcad.2020.3042175）
- 2021 TCAD「Toward Hardware-Efficient Optical Neural Networks: Beyond FFT Architecture via Joint Learnability」（10.1109/tcad.2020.3027649）
