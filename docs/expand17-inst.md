# expand17 机构归属扩围（2026-12-31）

口径沿用 expand7–16：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职，专利署名/旧论文简介不计。本轮只改 `scripts/build_institutions.py` 并写本说明，未改主表/graph/site 数据文件，未 build 线上数据，未 commit；覆盖变化为本地沙盒对照实测（改前备份 HEAD 版脚本 vs 新版脚本，同一 `data/graph.json`，学者 15,520 行，沙盒输出不入仓）。基线 HEAD a968b14，覆盖 1,586/15,520（10.2%）。

未覆盖结构（改前）：13,932 行未覆盖，其中 10,667 人无简介、2,690 人简介为「现职机构与头衔未核」合著聚类模板（bios_expand16 模板简介合并后新增部分均属此类）、575 人为非模板简介（较 expand16 的 570 人 +5，pool19 新增学者绝大多数无简介或模板简介，未带来新的现职措辞结构；affiliation_audit 已故/退休排除 11 人与简介逝世排除 1 人均在上述分项内）。非模板简介逐例复查：含广义角色词者 83 人，全部为过去任职/曾隶属、学位 cohort、已故/退休/荣休、无机构方向描述或双名主机构不明（Oren E. Eliezer 的 Xtendwave/EverSet，expand14/15 已判定存疑不并）；中文任职动词（隶属/任职/就职/加入/担任/出任/执教等）命中 45 人，全为「曾任职于/曾隶属/曾在」或已逝世/已退休；英文现职模式（professor/researcher at、joined、is with、member of 等）命中 10 人，全为 formerly/former、已故或上述双名一例。带现职措辞且此前未回收者仍为 0 人，简介现职措辞增量确已枯竭，未为凑数放宽口径。仅论文署名措辞 3 人（Zhizhan Yang 署名西南交通大学、Hao Chen 署名得克萨斯大学奥斯汀分校、Srujan Kumar Kaile 署名得克萨斯 A&M 大学）与 Yi-Cheng Wu（曾任职 Northrop Grumman，2011 年论文署名）按 expand12–15 既有判定（论文署名≠现职、简介署名措辞不计）仍未覆盖，故未新增西南交通大学 CANON 条目或得克萨斯 A&M 大学别名——加了也不回收任何人。模板简介中「图内论文署名机构包括 X」106 人全部已由 `institutions` 署名字段覆盖，无增量。

结构性上限与 expand16 相同：`institutions` 论文署名字段全库仅 786 人有值，未覆盖者中仅 4 人有值且均为存疑串（裸「Institute of Microelectronics」2 人、「Electrical Engineering Department, University of California」无分校 2 人），按存疑不并；`bios.csv` 仍有 108 行姓名变体与图内姓名不完全一致，绝大多数对应已覆盖的同一人或图内重复行，给重复行赋机构只会虚增覆盖人数，未做姓名映射回收。

## 改动（scripts/build_institutions.py，仅 CANON 别名补漏）

1. **台湾清华大学误染纠正**：National Tsing Hua University（清华大学（台湾））别名补「台湾清华大学」「清华大学（新竹）」「清华大学(新竹)」。此前中文简介「台湾清华大学特聘教授」「清华大学（新竹）电气工程系正教授」中的「清华大学」被当作北京清华大学别名、且中文提及位置早于英文 National Tsing Hua University 而胜出，三位台湾清华学者被误归北京清华。补长别名后，长别名 occurrence 按既有包含规则淘汰被包含的「清华大学」occurrence，归属纠正为台湾清华。
2. **阳明交通大学别名补漏**：National Yang Ming Chiao Tung University 别名补「台湾交通大学」「台湾阳明交通大学」（均为该校确切中文名）。当前图内 Chia-Jen Liang、Girish Pahwa 已由英文名/「阳明交通大学」子串正确归属，沙盒 diff 无变化，仅作归一健壮性补漏。

未新增 CANON 条目（475 条不变），未改任何守卫规则。

## 沙盒对照实测

- 覆盖 1,586/15,520（10.2%）→ **1,586/15,520（10.2%）**，净增 **0 人**（新增 0、移除 0）；机构数 276 → 276；来源拆分 bio 1,119、affiliation 422、audit 42、bio-generic 3 全部不变。
- 改归 3 人，逐例核对均为台湾清华误归北京清华的纠正：Meng-Fan Chang（台湾清华大学特聘教授）、Shi-Yu Huang（台湾清华大学电气工程教授）、Kea-Tiong Tang（清华大学（新竹）电气工程系正教授），三人英文简介均为 National Tsing Hua University，现统一改归 National Tsing Hua University。清华大学（北京）成员 86 → 83 人，清华大学（台湾）6 → 9 人；阳明交通大学 18 人不变。沙盒 diff 除此 3 例改归外无其他变化。
- 误染守卫复测：已覆盖者简介含逝世/去世/已故 0 人；学位导师陷阱样本——含「(supervisor …)」简介 10 人、含「supervised by」9 人全部未覆盖，含「advised by」8 人中仅 Oscar Castañeda（ETH Zürich 博士后，现职在前）合法覆盖；「与 X 相关」非模板简介真命中 24 人（中文正则 25 人含 Takashi Tokairin「与 VCO … 相关专利」误命中 1 人；英文 associated with 23 人，Bindi Wang 双校相关仅中文命中）仍全部未覆盖，未计为现职；含「曾任 X 院长/校长」等过去行政头衔的已覆盖者 14 人逐例核对，除 Richard Brown（犹他大学）、Lawrence E. Larson（布朗大学）靠既有「过去行政头衔单独不污染」设计规则归属外，其余均有现职角色或论文署名字段支撑，未改该规则；「隶属 X（论文署名单位）」18 人按既有口径计入（与论文署名归一同源，仅来源标签为 bio），本轮未改。存疑样本 Ruibing Dong（曾隶属 NICT）、Bindi Wang（双校相关）、Hao Chen / Srujan Kumar Kaile / Zhizhan Yang（仅论文署名）、Oren E. Eliezer（双名主机构不明）、Terri Fiez（已退休）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,760 人，现差 **6,174 人**（与改前相同；本轮为误归纠正，覆盖人数不变、归属更准）。量级缺口说明：无简介与模板简介合计 13,357 人，占未覆盖的 95.9%；即便 575 篇非模板未覆盖简介全部回收，覆盖也只到 2,161/15,520（13.9%），仍差 5,599 人。简介现职措辞增量已枯竭，量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并；「与 X 相关」24 人若要计入须先由维护者改口径，本轮未擅自放宽。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
