# expand18 机构归属扩围（2026-12-31）

口径沿用 expand7–17：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职，专利署名/旧论文简介不计。本轮只改 `scripts/build_institutions.py` 并写本说明，未改主表/graph/site 数据文件，未 build 线上数据，未 commit；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一冻结 `data/graph.json` 副本，沙盒输出不入仓）。基线 HEAD 9588bbd（并行批次未合并，基线以当前 graph.json 为准），学者 15,736 行，覆盖 1,586 个 id（10.1%，含 1 组重复 stub id 两行同归 Stanford University，故覆盖行数 1,587、未覆盖 14,149 行）。

未覆盖结构（改前）：14,149 行未覆盖，其中 10,666 人无简介、2,908 人简介为「现职机构与头衔未核」合著聚类模板、575 人为非模板简介。相对 expand17（学者 15,520 行）：pool20 与 bios_expand17 合并后学者 +216 行、模板简介 +218 人（bios_expand17 的 220 条全部为模板简介）、无简介 −1 人、非模板简介 575 人不变——新增学者未带来任何新的现职措辞或新机构名，覆盖人数与 expand17 相同（1,586）。非模板简介逐例复查：含广义角色词者 99 人，全部为过去任职/曾隶属、学位 cohort、已故/退休/荣休、无机构方向描述或双名主机构不明（Oren E. Eliezer 的 Xtendwave/EverSet，expand14/15 已判定存疑不并）；中文任职动词（隶属/任职/就职/加入/担任/出任/执教/任教/供职/现任/现为）命中 37 人，全为「曾任职于/曾隶属/曾在」或已逝世/已退休；英文现职模式（professor/researcher/scientist/engineer at、joined、is with、member of、faculty/director at、currently）命中 13 人，全为 formerly/former、已故/退休或上述双名一例。带现职措辞且此前未回收者仍为 0 人，简介现职措辞增量确已枯竭，未为凑数放宽口径。仅论文署名措辞 3 人（Zhizhan Yang 署名西南交通大学、Hao Chen 署名得克萨斯大学奥斯汀分校、Srujan Kumar Kaile 署名得克萨斯 A&M 大学）与 Yi-Cheng Wu（曾任职 Northrop Grumman，2011 年论文署名）按 expand12–17 既有判定（论文署名≠现职、简介署名措辞不计）仍未覆盖。模板简介带覆盖者 122 人全部由 `institutions` 署名字段覆盖（逐例核对归属与署名字段一致，模板中合著者机构括注未被误当本人现职），无增量。

误归扫描（expand17 台湾清华类）：全库简介中文「…大学」词元与英文 `University of …` 短语全量扫描，并定点查同名陷阱（台湾中山大学、University of Maryland, Baltimore/Baltimore County、Texas A&M University- 分校、University of Michigan-Dearborn/Flint、University of Houston- 分校、University of Minnesota 分校、Purdue Northwest/Global、UC Merced、UMass、UConn、Technical University of Berlin/Dresden/Braunschweig 等）。结果：台湾中山大学 2 人（Jian-Ming Huang、Chua-Chin Wang）已由 CANON 中文名「台湾中山大学」长别名正确归 National Sun Yat-sen University，未误染广州中山大学；其余陷阱串在简介中 0 命中；expand17 纠正的台湾清华 3 人仍正确归 National Tsing Hua University。本轮未发现新的误归。

结构性上限与 expand17 相同：`institutions` 论文署名字段全库仅 786 人有值，未覆盖者中仅 4 人有值且均为存疑串（裸「Institute of Microelectronics」2 人、「Electrical Engineering Department, University of California」无分校 2 人），按存疑不并；`bios.csv` 仍有 108 行姓名变体与图内姓名不完全一致，绝大多数对应已覆盖的同一人或图内重复行，给重复行赋机构只会虚增覆盖人数，未做姓名映射回收。

## 改动（scripts/build_institutions.py，仅 CANON 别名补漏）

均为确切别名/合并旧名补漏，防未来简介把同一机构泛型提取成碎片名或误染同名机构；当前图内除注明者外 0 命中，沙盒 diff 为零（见下）。

1. **台湾中央大学**：National Central University 别名补「台湾中央大学」（该校确切中文名之一；裸「中央大学」仍存疑不并，未加）。
2. **台湾高雄师范大学**：National Kaohsiung Normal University 别名补「台湾高雄师范大学」。
3. **东京医科齿科大学**：Institute of Science Tokyo 别名补「东京医科齿科大学」「Tokyo Medical and Dental University」（2024 年与东京工业大学合并为东京科学大学，比照既有东京工业大学合并口径）。
4. **国立阳明大学**：National Yang Ming Chiao Tung University 别名补「国立阳明大学」「National Yang-Ming University」（2021 年与国立交通大学合并为阳明交通大学，比照既有国立交通大学合并口径；署名子串同步补）。
5. **赫尔辛基理工大学**：Aalto University 别名补「赫尔辛基理工大学」「Helsinki University of Technology」（2010 年并入阿尔托大学；图内 Lindfors, Saska 为「曾隶属」过去任职，沙盒确认仍未覆盖，未误回收）。
6. **德语区工业大学英文名**：TU Berlin 补「Technical University of Berlin」、TU Dresden 补「Technical University of Dresden」「Dresden University of Technology」（后者原仅署名子串）、TU Braunschweig 补「Technical University of Braunschweig」。泛型提取无法捕获此形（裸「Technical University」在存疑名单内被拦截），此前英文简介若用此名将漏归。
7. **慕尼黑联邦国防军大学德文名**：University of the Bundeswehr Munich 别名补「Universität der Bundeswehr München」（图内 2 人命中：Linus Maurer 已由中文名正确归属不变，Gregoìre Le Grand de Mercey 为博士论文学位机构，沙盒确认仍未覆盖）。

未新增 CANON 条目（475 条不变），未改任何守卫规则。

## 沙盒对照实测

- 覆盖 1,586/15,736 行（10.1%）→ **1,586/15,736 行（10.1%）**，净增 **0 人**（新增 0、移除 0、改归 **0** 人）；机构数 276 → 276；来源拆分 bio 1,119、affiliation 422、audit 42、bio-generic 3 全部不变。本轮为别名健壮性补漏，无覆盖变化、无改归。
- 误染守卫复测：已覆盖者简介含逝世/去世/已故 0 人；学位导师陷阱样本——含「(supervisor …)」简介 10 人、含「supervised by」9 人全部未覆盖，含「advised by」8 人中仅 Oscar Castañeda（ETH Zürich 博士后，现职在前）合法覆盖；「与 X 相关」/associated with 非模板简介命中 28 人（中文正则 27 人、英文 associated with 23 人，并集 28 人）仍全部未覆盖，未计为现职；含「曾任 X 院长/校长」过去行政头衔的已覆盖者 7 人（正则口径）按既有「过去行政头衔单独不污染」设计规则归属，未改该规则；「隶属 X（论文署名单位）」16 人按既有口径计入（与论文署名归一同源，仅来源标签为 bio），本轮未改。存疑样本 Ruibing Dong（曾隶属 NICT）、Bindi Wang（双校相关）、Hao Chen / Srujan Kumar Kaile / Zhizhan Yang（仅论文署名）、Oren E. Eliezer（双名主机构不明）、Terri Fiez（已退休）、Ali H. Nayfeh（已逝世）、Edgar Sánchez-Sinencio（曾任讲席）、Lei Li (HIT)（仅共著署名措辞）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,868 人，现差 **6,282 人**（expand17 差 6,174 人，差额随学者总数 +216 行扩大，覆盖人数不变）。量级缺口说明：无简介与模板简介合计 13,574 人，占未覆盖的 95.9%；即便 575 篇非模板未覆盖简介全部回收，覆盖也只到 2,161/15,736（13.7%），仍差 5,707 人。简介现职措辞增量已枯竭（连续 expand16–18 三轮非模板未覆盖简介 570→575→575 人、现职措辞可回收者均为 0），量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并；「与 X 相关」28 人若要计入须先由维护者改口径，本轮未擅自放宽。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
