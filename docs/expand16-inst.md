# expand16 机构归属扩围（2026-12-31）

口径沿用 expand7–15：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职，专利署名/旧论文简介不计。本轮改 `scripts/build_institutions.py`（确定性规则/CANON 小扩围），未改主表/graph/site，未 build 线上数据，未 commit/push；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一 `data/graph.json`，学者 15,204 行，沙盒输出不入仓）。并行批次（pool/bios/advisor/name_zh 等）尚未合并，本轮基于当前 graph 实测，合并后人数以合并时复核为准。

未覆盖结构（改前）：13,612 行未覆盖，其中 10,558 人无简介、2,484 人简介为「现职机构与头衔未核」合著聚类模板、570 人为非模板简介（affiliation_audit 已故/退休排除 11 人与简介逝世排除 1 人均在上述分项内）。非模板简介按优先级互斥分桶：现时「与 X 相关/associated with X」25 人（仍按存疑不并）、过去任职/曾隶属 90 人、学位 cohort（硕士/博士/校友/导师标注）281 人、图内记录-only 100 人、专利/典藏/成果库 7 人、已故/退休/荣休 5 人、其余 62 人为方向-only 简介、论文署名（如 Zhizhan Yang 署名西南交通大学、Hao Chen 署名 UT Austin）、合作团队提及（如 Jun Sakamaki 与东京科学大学团队合作）或过去作者身份。含角色词的非模板简介 47 人逐例核查，均为过去任职/学位/已故退休/无机构方向描述；「任职于/加入/隶属」等任职措辞命中 13 人，全为「曾任职于」或已退休（Terri Fiez）；「担任/出任/执教/is with/member of/fellow at」等其他现职措辞模式命中 15 人，全为过去时或已故。带现职措辞且此前未回收者为 0 人，现职措辞增量确已枯竭（expand13 +19、expand14 +14、expand15 +1 后，本轮 570 篇非模板简介无一可回收），未为凑数放宽口径。

结构性上限另有两处：`institutions` 论文署名字段全库仅 786 人有值，未覆盖者中仅 4 人有值且均为存疑串（裸「Institute of Microelectronics」2 人、「Electrical Engineering Department, University of California」无分校 2 人），按存疑不并；`bios.csv` 有 108 行姓名变体与图内姓名不完全一致，逐例核查绝大多数对应已覆盖的同一人（如 Howard Cam Luong→Howard C. Luong、Seng-Pan U 变体），其余为图内重复行（如 David D Wentzloff 无点变体、Rui Martins/R.P. Martins、Christian Enz 均与已覆盖行同人），给重复行赋机构只会虚增覆盖人数，未做姓名映射回收。

## 改动（scripts/build_institutions.py）

1. **学位导师括号陷阱守卫**：机构名后 36 字内出现「（chair/advisor/advised by/导师…）」括号标注、且括号前无角色词、非在读学生者，该次提及不计现职。此前英文简介「Cornell ECE, 2018 (chair Alyssa Apsel)」中的 chair 被 `ROLE_AFTER` 当作角色词，把学位机构误染为现职（expand15 已防裸 advisor，本轮补 chair/advisor 括号形）。在读学生（「X 大学博士生（导师 Y）」）与括号前已有角色词（「X 大学博士后（博士导师 Y）」「X 大学助理教授…（导师 Y）」指学位导师）仍正常计入。
2. **CANON 补 5 条**（470 → 475，均为已覆盖者的泛型提取名归一，不净增）：Ferric Inc、Digital Analog Integration Inc、Radarchip Technology Company、Racyics GmbH、Sigchip（夏芯微电子，英文名据其英文简介 "founded Sigchip in 2019"）。未把「创立/创办」加入现职角色词：如 Hao Min「联合创立上海坤锐电子并任董事长」而主机构为复旦大学教授，创立关系不等于主机构，泛型提取的创立模式已足够覆盖 Fenglin Yang 一例。

## 沙盒对照实测

- 覆盖 1,591/15,204（10.5%）→ **1,586/15,204（10.4%）**，净增 **−5 人**（新增 0 人、移除 5 人，均为学位机构误染纠正）；机构数 276 → 276；来源拆分 bio 1,120→1,119（CANON 归一 +4、误染移除 −5）、bio-generic 7→3、affiliation 422 与 audit 42 不变。
- 移除 5 人逐例核对均为仅有学位信息、无现职证据：Nicholas Collins（Michigan 2017 年博士）、Rui Tang（UCSD 2022 年博士）、Emory T. Enroth（Cornell 2018 年硕士）、Anthony Kopa（Cornell 2011 年博士）、Mustansir Mukadam（Cornell 2012 年博士），简介均为「学位机构 + 年份 +（导师/chair …）」。
- 改归 1 人：Fenglin Yang 由泛型提取的「夏芯微电子」归一为 Sigchip（中文显示名仍为夏芯微电子，同一机构，来源仍 bio-generic，因其简介为创立措辞）。来源重分类 4 人（机构不变）：Chengjie Zhu（Ferric Inc，后加入）、Yanjie Wang（Digital Analog Integration Inc. 研究者）、Wei Zheng（Radarchip Technology Company 研究者）、Holger Eisenreich（Racyics GmbH 研究者），由 bio-generic 转 bio。
- 误染复测：全库含「（advisor/（导师/advised by」等导师标注简介 57 人，守卫后合法保留者逐例无误——在读博士生 Jieyu Li / Chuxiong Lin（上海交通大学）、博士后 Oscar Castañeda（ETH Zürich）、现职在前学位导师在后 Aravind Nagulu（Northeastern University）、Taiyun Chi（Speedlink Technology）、Qinghai Song（哈尔滨工业大学）、Faxin Yu（浙江大学）均保留原归属；顾问规则样本 Gaël Pillonnet（CEA-Leti）与 Jimmy G. D. Hester（Georgia Tech）不变；「与 X 相关/associated with X」25 人仍未覆盖，未计为现职；沙盒 diff 除上述移除/改归/重分类外无其他变化。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,602 人，现差 **6,016 人**（改前差 6,011 人；本轮纠正 5 例学位误染使差距表面扩大 5 人，口径更严）。简介现职措辞增量已枯竭、无简介与模板简介合计 13,042 人占未覆盖的 95.8%，量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并；「与 X 相关」25 人若要计入须先由维护者改口径，本轮未擅自放宽。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
