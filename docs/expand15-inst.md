# expand15 机构归属扩围（2026-12-31）

口径沿用 expand7–14：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。本轮改 `scripts/build_institutions.py`（确定性规则/CANON 小扩围），未改主表/graph/site，未 build 线上数据，未 commit/push；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一 `data/graph.json`，学者 15,055 行，沙盒输出不入仓）。并行批次（pool18/bios/advisor/name_zh 等）尚未合并，本轮基于当前 graph 实测，合并后人数以合并时复核为准。

未覆盖结构（改前）：13,465 行未覆盖，其中 10,623 人无简介、2,270 人简介为「现职机构与头衔未核」合著聚类模板、560 人为非模板简介、11 人为 affiliation_audit 已故/退休排除（分项合计与未覆盖行数差 1，系 graph 内 2 个重复 id，脚本按 id 计数）。非模板简介逐例核查：含角色词者 36 人，绝大多数为过去任职/学位/已故退休；「与 X 相关/associated with X」25 人仍按存疑不并；其余为学位 cohort（国立台湾大学硕士/博士等）、论文署名、机构典藏/成果库收录、专利申请人等被守卫正确拦截者。带现职措辞且此前未回收者仅下述 1 人，另有 2 例近失（见存疑复核）未收。

## 改动（scripts/build_institutions.py）

1. **顾问角色**：`ROLE_AFTER` 与 `ZH_ROLE` 增加「顾问」，`EMPLOY_ROLE` 同步增加（「曾任 X 顾问」仍 taint 为过去任职）；英文 `advisor` 只加入 `role … at X` 形式（"scientific advisor for the Silicon Component Division at CEA-Leti"），不加入 `ROLE_AFTER`——裸 advisor 出现在机构名之后是学位导师陷阱（"University of Michigan, 2022 (advisor Michael Flynn)"），加入会把学位机构误染为现职。回收 Gaël Pillonnet（CEA-Leti 硅器件部科学顾问，简介证据为 HAL CV，2013 年起在 CEA-Leti）。
2. **CANON 补 2 条**（468 → 470）：King Abdullah University of Science and Technology（阿卜杜拉国王科技大学，KAUST）、Boston University（波士顿大学）。二者此前靠泛型提取以中文名入表，本轮归一为 CANON 英文名（同一机构，来源 bio-generic→bio）。

## 沙盒对照实测

- 覆盖 1,590/15,055（10.6%）→ **1,591/15,055（10.6%）**，净增 **+1 人**；机构数 276 → 276（CEA-Leti 已在榜，KAUST/波士顿大学为改名归一）；来源拆分 bio 1,117→1,120、bio-generic 9→7、affiliation 422 与 audit 42 不变。
- 新增 1 人即 Gaël Pillonnet，逐例核对简介为现职明示；移除 0 人。
- 改归 2 人，均正确：Abdulrahman A. Alhamed 由泛型提取的「阿卜杜拉国王科技大学」归一为 King Abdullah University of Science and Technology；Rabia Tugce Yazicigil 由「波士顿大学」归一为 Boston University（同一机构）。
- 存疑不并复核通过：Patrice Garcia（意法半导体射频电路发明人，证据仅专利申请人署名，与论文署名同类，不计现职）、Giovanni Marzin（曾在米兰理工大学、后到 Blue Danube Labs，证据为旧 JSSC 论文作者简介，「后到」非现职确证，未加 CANON）、Sangdon Jung（三星电子时期，过去时）、Juergen Hasch（至 2024 年 11 月为 Bosch 高级专家，已过期）、Takayoshi Obara（研究所作者署名）、Hao Chen / Srujan Kumar Kaile / Zhizhan Yang（仅论文署名措辞）、Yi-Hung Yang（机构典藏提及）、Moo-young Kim（研究成果库收录）、Bindi Wang（双 affiliated）、Lei Li (HIT)（共著 affiliated、身份未确证）、Oren E. Eliezer（Xtendwave/EverSet 双名主机构不明）、Edgar Sánchez-Sinencio（曾任 TI 讲席）、Sven Mattisson（兼职至 2023 年/已退休）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖；「与 X 相关/associated with X」25 人（如 Woo-Rham Bae、Yongjo Kim、Davide Tasca）仍按存疑不并，未计为现职。顾问规则误染复测：全库含「顾问」简介仅 2 人（Gaël Pillonnet 与已归佐治亚理工学院的 Jimmy G. D. Hester），学位导师 advisor 样本（Rundao Lu 等）未被误染，沙盒 diff 除上述新增/改归外无其他变化。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,528 人，现差 **5,937 人**（改前差 5,938 人）。本轮净增 +1，未达 ≥10 目标：非模板简介的现职措辞增量已枯竭（expand13 +19、expand14 +14 后，本轮逐例核查 560 篇非模板简介仅回收 1 人，近失 2 例因证据为专利署名/旧论文简介按零误染原则未收）。量级缺口仍靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并；「与 X 相关」25 人若要计入须先由维护者改口径，本轮未擅自放宽。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
