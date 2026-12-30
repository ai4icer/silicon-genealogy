# 扩批 E 日志 — 复旦闵昊近几年学生（只收发过顶刊/顶会者）

日期：2026-12-30。只写批次文件，未合并、未改主表、未 commit。

## 口径与结论

- 近几年 = 2020–2026 活跃/毕业；顶会顶刊按本库口径：ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC/JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI。
- 学生须为该论文作者（优先一作），逐人列 venue + 年份 + 题名/DOI 或公开页。
- 师承须公开明文（学位论文导师字段/课题组页/本人主页明文写导师为闵昊）。合著、AUTO-ID/RFICAE 实验室归属、Student Member 身份均不作师承证据；闫娜/许灏等团队教师的学生不自动归闵昊。
- 中文名须公开证据，不按拼音猜；学位类型/年份查无不填。
- **结论：新增边 0 条。** 2020–2026 闵昊署名顶刊/顶会论文的近几年作者共筛出候选 14 人，均未查得「导师：闵昊」类公开明文，故全部只记本日志候选、不入边。相应 `advisor_edges/bios/name_zh/field_tags` 四个批次 CSV 均只有表头（0 数据行）：未入边者不写简介/中文名/领域标签，避免把候选当已确认节点扩散。

## 主表已有闵昊边（查重基线，不重复）

主表 `data/advisor_edges.csv`（2,573 条）中 advisor = Hao Min 共 6 条：Lei Lu（co-advised）、Ronghua Ni（MS 2008）、Qiang Li (Fudan)（PhD，年份空）、Fenglin Yang（PhD，年份空）、Jun Tan（MS 2006）、Zhenyu Yang（co-advised 2007）。另有 Jianfei Xu -> Na Yan 为上一闵昊组批次边，导师非闵昊，本批不扩。

查重：下述 14 名候选与主表及 expand batch A–D 的边/简介/中文名/领域标签逐名比对；除 Shujiang Ji、Yizhuo Wang 已有主表简介外，其余候选均不在主表边中；14 人均无 (student, Hao Min) 已有边。因本批 0 入边，无新增重复风险。

## 候选未入边（14 人）：顶刊/顶会出处齐、师承明文缺

学位/年份一列统一说明：14 人学位类型与毕业年份均未查得公开明文，不填、不推断；学生身份线索（Student/Graduate Student Member、AUTO-ID 归属）只证明在读/在组，不证明学位导师。

| 学生 | 学位/年份 | 顶刊/顶会出处（venue+年份+题名/DOI） | 师承证据核查 |
|---|---|---|---|
| Haoyu Jiang | 未查得 | TCAS-I 2025 一作《A -31 dBm Sensitivity High-Efficiency RF Energy Harvesting System With Burst Charging Mode for IoT Applications》，DOI 10.1109/TCSI.2025.3528374；另 TCAS-II 2024（在线 2023）一作《Co-Design of an Auxiliary Self-Bias Module and a CMOS Rectifier for RF Energy Harvesting》，DOI 10.1109/TCSII.2023.3318410；作者链 Haoyu Jiang, Zihan Wu, Hao Min | 只有与闵昊合著；中文名、主页、学位论文导师字段均未查得，不入边 |
| Yuxiao Zhao | 未查得（Graduate Student Member 线索） | A-SSCC 2023 一作《MSN: Battery-Less Multiple Subcarrier Multiple Access Sensor Node with Full-Duplex Backscatter Concurrent Data Streaming》，DOI 10.1109/A-SSCC58667.2023.10347996；ISCAS 2025 一作《Carrier-Auxiliary IF Feedback Crystal-Less LO Generator and Approximate Low-If Receiver Architecture for Energy-Efficient Radio》，DOI 10.1109/ISCAS56072.2025.11043534 | AUTO-ID Laboratory 归属 + Graduate Student Member + 与闵昊合著；无导师明文，不入边 |
| Jing Feng | 未查得（Student Member 线索） | ISCAS 2025 一作《A 0.8V 8b-ENOB 80kS/s-20MS/s Passive Noise-Shaping SAR ADC For Ultra Low-Power Receivers》，DOI 10.1109/ISCAS56072.2025.11044068 | AUTO-ID 归属 + Student Member + 合著；无导师明文，不入边 |
| Taotao Wu | 未查得 | ISCAS 2024 一作《Backscatter Sensing with Single-tag Path Variation Cancelling》，DOI 10.1109/ISCAS58744.2024.10558528（IEEE RFID 2025 一作不在本库顶会名单，不计） | 只有合著链；无导师明文，不入边 |
| Shaoting Guan | 未查得 | ISCAS 2024 一作《Integrated Cold-Start of a Boost Converter at 54mV Using a Two-Stage Capacitive Voltage Multiplier》，DOI 10.1109/ISCAS58744.2024.10558696 | 只有合著链；无导师明文，不入边 |
| Yu Lu | 未查得 | TVLSI 2026 一作《A Crosstalk Suppressed Reconfigurable Fully Passive Multichannel Noise-Shaping SAR ADC》，DOI 10.1109/TVLSI.2025.3627560；ISCAS 2024 一作《A 91 dB SNDR Calibration-Free Fully-Passive Noise-Shaping SAR ADC with Mismatch Error Shaping》，DOI 10.1109/ISCAS58744.2024.10557948 | AUTO-ID/微电子学院归属 + 合著；学生/教师身份与导师均未查得明文，不入边 |
| Wentao Liu | 未查得（博士生线索未消歧到导师） | ISCAS 2026 一作《A Charge-Recovery Half-Bridge Gate Driver With Discrete Feedback Timing Control Achieving Over 70% Power Reduction》，公开页 https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=202602252781565297（DOI 未查得） | 只有合著链；无导师明文，不入边 |
| Zihan Wu | 未查得 | ISCAS 2021 一作《A Self-Bias Rectifier with 27.6% PCE at -30dBm for RF Energy Harvesting》（与闵昊、闫娜合著）；另 TCAS-II 2024/TCAS-I 2025 为 Haoyu Jiang 论文第二作者（DOI 见 Haoyu Jiang 行） | 同名 ORCID 履历未消歧；无导师明文，不入边 |
| Shujiang Ji | 未查得 | ISCAS 2020 一作《A Novel Charge Pump with Ultra-Low Current Mismatch and Variation for PLL》，DOI 10.1109/ISCAS45731.2020.9180830；另 JSSC 2023、TCAS-I 2024 合著 | 作者链含闫娜/许灏，疑团队内其他导师方向；无闵昊导师明文，不入边（主表已有其简介，本批不重复写） |
| Yizhuo Wang | 未查得 | JSSC 2023 一作《Analysis and Design of a Dual-Mode VCO With Inherent Mode Compensation Enabling a 7.9-14.3-GHz 85-fs-rms Jitter PLL》，DOI 10.1109/JSSC.2023.3242617 | 作者链含许灏/闫娜且末位闫娜；无闵昊导师明文，不入边（主表已有其简介，本批不重复写） |
| Xianhong Xiu | 未查得 | ISCAS 2025 一作《An Ultra-Low Power 915 MHz LO with Adaptive Frequency Calibration for IoT Wake-Up Receivers》，DOI 10.1109/ISCAS56072.2025.11043340 | 作者链含倪熔华等，指导归属不明；无导师明文，不入边 |
| Meng Liu | 未查得 | ISCAS 2024 合著《Backscatter Sensing with Single-tag Path Variation Cancelling》，DOI 10.1109/ISCAS58744.2024.10558528 | 非一作且只有合著；无导师明文，不入边 |
| Hanyang Wang | 未查得 | A-SSCC 2023 合著《MSN: Battery-Less Multiple Subcarrier Multiple Access Sensor Node with Full-Duplex Backscatter Concurrent Data Streaming》，DOI 10.1109/A-SSCC58667.2023.10347996；ISCAS 2024 合著（DOI 同上行） | 非一作且只有合著；无导师明文，不入边 |
| Kuanfeng Tang | 未查得 | ISCAS 2024 合著《Backscatter Sensing with Single-tag Path Variation Cancelling》，DOI 10.1109/ISCAS58744.2024.10558528（其 IEEE Internet of Things Journal 2022 一作不在本库顶刊名单，不计） | 非一作且只有合著；无导师明文，不入边 |

## 师承有据但不合本批口径（单列，不入边）

- **Ronghua Ni / 倪熔华**：已在主表（MS 2008，导师闵昊，学位论文题名页证据）；ISCAS 2025 仍有合著、近几年活跃，但非新增边，不重复。
- **Xiao Wang / 王肖（复旦）**：复旦研究生院 2011-05-24《第三批重点学科优秀博士生科研资助计划》名单明文「王肖，微电子学与固体电子学，导师：闵昊」，师承有据（https://gs.fudan.edu.cn/65/64/c2889a25956/page.htm）；但未查得其 2020–2026 顶刊/顶会论文，不合本批「近几年 + 顶刊顶会」口径，不入本批。注意主表已有同名 Xiao Wang -> Mau-Chung Frank Chang（UCLA PhD 2018）边与王肖中文名记录，疑同名不同人/记录混杂，合并前须先消歧，本批不擅自加边。
- **Jie He / 何捷**：检索见复旦博士论文（2005）导师含洪志良、闵昊的镜像线索；毕业年份远早于 2020 且未查得 2020–2026 顶刊/顶会出处，不入本批；如后续做历史补边应回原始论文题名页核实。
- **Yun Yin / 殷韵**：JSSC 2020 一作《A Broadband Switched-Transformer Digital Power Amplifier for Deep Back-Off Efficiency Enhancement》，DOI 10.1109/JSSC.2020.3005798；但复旦新闻称其为青年教师，非近几年学生，且无闵昊学位导师明文，不入边。

## 检索途径与阴性结果

- 复旦微电子学院闵昊教师页、RFICAE 团队教师/在读硕博/往届硕博/期刊与会议论文页：在读/往届页抓取文本不暴露学生姓名与个人导师分配，不能据此入边；近几年 RFICAE 顶刊/顶会多为闫娜/许灏方向，闵昊署名稀疏。
- 精确短语检索「导师：闵昊」「师从闵昊」「指导教师：闵昊」「闵昊教授指导」「supervised by Hao Min」等：命中均为已入主表的李强/杨丰林/倪熔华/杨振宇、张龙祥竞赛指导、王肖 2011 名单、何捷 2005 论文镜像及闵昊本人简介/招聘页，无近几年候选的导师明文。
- 学位论文/答辩/奖学金/优秀毕业生名单、AUTO-ID 校友页、候选个人主页/ORCID 教育条目、按主题（射频能量收集、环境物联网、反向散射、冷启动、噪声整形 SAR ADC）反查中文学位论文：均未得到可公开引用的导师字段；万方/知网仅见公开检索结果，无可打开的题名页导师字段。
- 因此本批按 fail-closed 处理：宁可 0 边 + 14 候选留痕，不以合著/实验室归属推师承。后续若拿到学位论文题名页、答辩公告（含导师列）或本人主页明文，可从上表候选逐人升级入边。

## 产出与校验

- `data/advisor_edges_expand_batchE.csv`：表头 + 0 行。
- `data/bios_expand_batchE.csv`：表头 + 0 行。
- `data/name_zh_expand_batchE.csv`：表头 + 0 行（候选中文名均无公开证据，不猜）。
- `data/field_tags_expand_batchE.csv`：表头 + 0 行。
- `docs/expand-batchE.md`：本日志。
- 未改主表、未合并、未 commit。
