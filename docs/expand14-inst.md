# expand14 机构归属扩围（2026-12-31）

口径沿用 expand7–13：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。本轮改 `scripts/build_institutions.py`（确定性规则/CANON 小扩围），未改主表/graph/site，未 build 线上数据，未 commit/push；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一 `data/graph.json`，学者 14,896 行，沙盒输出不入仓）。

未覆盖结构（改前）：13,319 人未覆盖，其中 10,679 人无简介、2,055 人简介为「现职机构与头衔未核」合著聚类模板、497 人简介含 CANON 机构名但为过去任职/学位/相关/典藏提及而被守卫正确拦截；带现职措辞的非模板简介仅约 135 人，本轮逐例核查后回收下述 14 人。

## 改动（scripts/build_institutions.py）

1. **CANON 补 8 条**（460 → 468）：National Kaohsiung Normal University（国立高雄师范大学）、National Kaohsiung University of Science and Technology（高雄科技大学，含已合并的国立高雄第一科技大学旧名别名，比照东京科学大学合并口径）、Air Force Research Laboratory（美国空军研究实验室，AFRL）、MoSys、Sana Semiconductors、AnokiWave、National Semiconductor、Kawasaki Microelectronics America。对应现职明示者 9 人：Yu-Lung Lo（高雄师范大学电子工程系研究者）、Kang-Chun Peng（高雄第一科技大学研究人员）、Aji Mattamana 与 Pompei L. Orlando（空军研究实验室研究者）、Alvin Wang（MoSys 研究人员）、Alan W. L. Ng（Sana Semiconductors 研究者，2012 年起）、Chandrakanth Reddy Chapiddi（后加入 AnokiWave）、Mounir Bohsali（National Semiconductor 研究人员）、Srikanth Gondi（后 Kawasaki Microelectronics America，见第 4 条）。
2. **别名补 3 处**：Unisoc 加 Spreadtrum/展讯（展讯为紫光展锐前身，回收 Guobi Zhao「硕士毕业后加入 Spreadtrum」）；Texas Instruments 加 TI（大小写敏感词界，回收 Anant S. Kamath「TI 系统与应用经理」）；Texas A&M University 加 Texas A&M。
3. **中文冠名讲席守卫**：TI 别名引入后首测发现 Jose Silva-Martinez 被「Texas A&M 大学 ECE 系 TI 模拟工程讲席教授」误染为 TI，已加守卫——非 explicit、机构名紧邻「讲席教授/杰出教授」且同分句此前已有大学/学院/系、机构名本身非大学者，判为冠名赞助方不计（同类 National Semiconductor 杰出教授 Borivoje Nikolic、Robert G. Meyer 仍归 UC Berkeley）。复测该误染消失。
4. **「（后 X）」与「单位为 X」**：explicit 增加「（后 X）」（后至 X，裸「后」不计，防毕业后/博士后误染）；「列其单位为 X」计为现职，但带年份的过期列示不计（Kwang-Jin Koh 的 IMS 2020 单位 Lockheed Martin 已被 2026 年 Boeing 取代，仍归 Boeing）。回收 Srikanth Gondi、Inhwa Jung（校友页列其单位为 SK hynix）。
5. **学位守卫不再误杀「博士研究」**：`DEGREE_AFTER` 的硕士/博士增加负向前瞻，排除「博士研究/博士论文/博士期间」等学位论文主题表述（此前「后任职 Syntiant，博士研究聚焦…」中「博士」命中学位守卫整条被拦）。回收 Eythan Familier（后任职 Syntiant）；同型 Amr I. Eissa 改归正确（见下）。
6. **协调人 + 泛型小扩**：ROLE_AFTER 增加「协调人」（回收 Marco Crepaldi，意大利技术研究院实验室协调人）；ZH_ROLE 增加研究者/研究人员；EN_GENERIC 机构后缀增加 Laboratory/Semiconductor(s)。

## 沙盒对照实测

- 覆盖 1,576/14,896（10.6%）→ **1,590/14,896（10.7%）**，净增 **+14 人**；机构数 267 → 276；来源拆分 bio 1,101→1,117、affiliation 423→422、bio-generic 10→9、audit 42 不变。
- 新增 14 人即上述 9+2（Guobi Zhao、Anant S. Kamath）+1（Inhwa Jung）+1（Eythan Familier）+1（Marco Crepaldi），逐例核对简介均为现职明示；移除 0 人。
- 改归 2 人，均正确：Amr I. Eissa 由 UC San Diego（学位机构/署名）改归 Broadcom（简介明示后任职 Broadcom）；Chethan Rao 由泛型提取的「MoSys Inc」归一为 CANON 的 MoSys（同一机构，来源 bio-generic→bio）。
- 存疑不并复核通过：Ruibing Dong（曾隶属 NICT）、Yi-Hung Yang（机构典藏提及）、Moo-young Kim（研究成果库收录）、Yuanfeng Sun（实验室论文记录）、Takayoshi Obara（研究所作者署名）、Bindi Wang（双 affiliated）、Lei Li (HIT)（共著 affiliated、身份未确证）、Hao Chen（仅论文署名措辞）、Oren E. Eliezer（Xtendwave/EverSet 双名主机构不明）、Leonardo Airoldi（TI ADC 为时间交织缩写非德州仪器）、Edgar Sánchez-Sinencio（曾任 TI 讲席）、Juergen Hasch（至 2024 年 11 月为 Bosch 高级专家）、Sven Mattisson（兼职至 2023 年/已退休）、Terri Fiez（已退休）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖；Kwang-Jin Koh 仍归 Boeing 未被过期单位列示拉回。「与 X 相关/associated with X」非模板简介 26 人（如 Woo-Rham Bae、Yongjo Kim、Davide Tasca）仍按存疑不并，未计为现职。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,448 人，现差 **5,858 人**（改前差 5,872 人）。简介现职措辞的确定性增量已基本回收完毕（本轮 +14，带现职措辞的非模板未覆盖简介仅约 135 人且绝大多数为过去任职/学位/已故退休）；量级缺口仍靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
