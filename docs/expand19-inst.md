# expand19 机构归属扩围（2027-01-01）

口径沿用 expand7–18：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并，「与 X 相关」不计现职，专利署名/旧论文简介不计。本轮只改 `scripts/build_institutions.py` 并写本说明，未改主表/graph/site 数据文件，未 build 线上数据，未 commit；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一冻结 `data/graph.json` 副本，沙盒输出不入仓）。基线 HEAD d3b331e，学者 15,926 行（唯一 id 15,924，2 组重复 stub id），覆盖 1,586 个 id（10.0%，覆盖行数 1,587、未覆盖 14,339 行）。

未覆盖结构（改前）：14,339 行未覆盖，其中 10,643 人无简介、3,121 人简介为「现职机构与头衔未核」合著聚类模板、575 人为非模板简介。相对 expand18（学者 15,736 行）：pool21 与 bios_expand18 合并后学者 +190 行、模板简介 +213 人（bios_expand18 的 220 条全部为模板简介）、无简介 −23 人、非模板简介 575 人不变——新增学者未带来任何新的现职措辞或新机构名，覆盖人数与 expand18 相同（1,586）。模板简介带覆盖者 129 人全部有 `institutions` 署名字段（逐例核对 129/129，模板中合著者机构括注未被误当本人现职；定点样本：模板括注 Pohang University of Science and Technology 5 人、Massachusetts Institute of Technology 3 人均正确未覆盖），无增量。非模板简介逐例复查：含广义角色词者 90 人，全部为过去任职/曾隶属、学位 cohort、已故/退休/荣休、无机构方向描述或双名主机构不明（Oren E. Eliezer 的 Xtendwave/EverSet，expand14/15 已判定存疑不并）；中文任职动词（隶属/任职/就职/加入/担任/出任/执教/任教/供职/现任/现为）命中 37 人，全为「曾任职于/曾隶属/曾在」或已逝世/已退休；英文现职模式（professor/researcher/scientist/engineer at、joined、is with、member of、faculty/director at、currently）命中 13 人，全为 formerly/former、已故/退休或上述双名一例。带现职措辞且此前未回收者仍为 0 人，简介现职措辞增量连续 expand16–19 四轮枯竭，未为凑数放宽口径。仅论文署名措辞 3 人（Zhizhan Yang 署名西南交通大学、Hao Chen 署名得克萨斯大学奥斯汀分校、Srujan Kumar Kaile 署名得克萨斯 A&M 大学）与 Yi-Cheng Wu（曾任职 Northrop Grumman，2011 年论文署名）按 expand12–18 既有判定（论文署名≠现职、简介署名措辞不计）仍未覆盖。

误归扫描（expand17 台湾清华类）：全库简介中文「…大学/学院/研究所/研究院」词元与英文 `University of …`/`… University/Institute/College` 短语全量扫描，并定点查同名陷阱（台湾中山大学、香港中文大学（深圳）/港中深、法语鲁汶/UCLouvain、ULB/Université libre、University of Maryland, Baltimore/Baltimore County、Texas A&M University- 分校、University of Michigan-Dearborn/Flint、University of Houston- 分校、University of Minnesota 分校、Purdue Northwest/Global、UC Merced、UMass、UConn、Technical University of Berlin/Dresden/Braunschweig 等）。结果：台湾中山大学 2 人（Jian-Ming Huang、Chua-Chin Wang）仍正确归 National Sun Yat-sen University，未误染广州中山大学；台湾清华大学 4 人中 2 人正确归 National Tsing Hua University、2 人（Chao-Wen Tzeng、Pei-Ying Chao）为「与…相关/associated with」按口径未覆盖；新增陷阱命中 1 例且处置正确——Chris Mi 简介「此前任教于密歇根大学迪尔伯恩分校 / previously at University of Michigan-Dearborn」，现职 San Diego State University，Dearborn 未被并入 University of Michigan；哈尔滨工业大学（深圳）10 人中带覆盖者归 Harbin Institute of Technology（同一大学深圳校区，既有口径）、过期学生记录（Xuesen Qian / Ziming Wang）仍未覆盖；清华大学深圳 1 人归 Tsinghua University（同一大学深圳研究生院，既有口径）；香港中文大学（深圳）、港中深、法语鲁汶、UCLouvain、ULB、Université libre 在简介中 0 命中（裸「鲁汶大学/布鲁塞尔自由大学」未来可能指法语侧 UCLouvain/ULB，本轮补荷语侧确切别名防误染，见下）；其余陷阱串 0 命中。本轮未发现新的误归。

结构性上限与 expand18 相同：`institutions` 论文署名字段全库仅 786 人有值，未覆盖者中仅 4 人有值且均为存疑串（裸「Institute of Microelectronics」2 人、「Electrical Engineering Department, University of California」无分校 2 人），按存疑不并；`bios.csv` 仍有 108 行姓名变体与图内姓名不完全一致，绝大多数对应已覆盖的同一人或图内重复行，给重复行赋机构只会虚增覆盖人数，未做姓名映射回收。

## 改动（scripts/build_institutions.py，CANON 475 → 477 条）

均为确切别名/合并旧名补漏，防未来简介把同一机构泛型提取成碎片名或误染同名机构；沙盒 diff 为零（见下）。

1. **中国科学院大学（新条目）**：University of Chinese Academy of Sciences / 中国科学院大学，别名 UCAS。图内 2 人现职双名命中（Nan Qi、Junjie Chen 均为中科院半导体所研究员 + 中国科学院大学岗位教授/研究者），沙盒确认主机构仍为半导体所（tier-1 最早提及优先），未翻转。裸「国科大」未加：国防科技大学亦用此简称，存疑不并。
2. **西南交通大学（新条目）**：Southwest Jiaotong University / 西南交通大学。图内 1 人命中（Zhizhan Yang，仅论文署名措辞），沙盒确认仍未覆盖，未把论文署名升级为现职；未来现职简介可归一而非泛型提取成中文碎片名。
3. **大陆合并旧名**：华中理工大学 → 华中科技大学（2000 年合并）、武汉测绘科技大学 → 武汉大学（2000 年合并）、吉林工业大学 → 吉林大学（2000 年合并），比照 expand18 东京医科齿科大学/国立阳明大学合并口径；当前图内 0 命中。
4. **浦项工科大学**：POSTECH 别名补「浦项工科大学」（该校确切中文异名）；当前图内 0 命中。
5. **荷语侧确切名**：KU Leuven 别名补「荷语鲁汶大学」、Vrije Universiteit Brussel 别名补「荷语布鲁塞尔自由大学」。裸「鲁汶大学/布鲁塞尔自由大学」在中文里也可指法语侧 UCLouvain/ULB（当前图内 0 命中），限定形式无歧义；既有裸名 zh 未动，以免打断现有覆盖。

未改任何守卫规则。

## 沙盒对照实测

- 覆盖 1,586/15,926 行（10.0%）→ **1,586/15,926 行（10.0%）**，净增 **0 人**（新增 0、移除 0、改归 **0** 人，逐 id 对照）；机构数 276 → 276；来源拆分 bio 1,119、affiliation 422、audit 42、bio-generic 3 全部不变。本轮为别名健壮性补漏，无覆盖变化、无改归。
- 误染守卫复测：已覆盖者简介含逝世/去世/已故 0 人；学位导师陷阱样本——含「(supervisor …)」简介 10 人、含「supervised by」9 人全部未覆盖，含「advised by」8 人中仅 Oscar Castañeda（ETH Zürich 博士后，现职在前）合法覆盖；「与 X 相关」/associated with 非模板简介命中 30 人（本轮正则 `与[^。；]*相关` 30 人、英文 associated with 23 人，并集 30 人）仍全部未覆盖，未计为现职；含「曾任 X 院长/校长」过去行政头衔的已覆盖者 7 人按既有「过去行政头衔单独不污染」设计规则归属，未改该规则；「隶属 X（论文署名单位）」16 人按既有口径计入（与论文署名归一同源，仅来源标签为 bio），本轮未改。存疑样本 Ruibing Dong（曾隶属 NICT）、Bindi Wang（双校相关）、Hao Chen / Srujan Kumar Kaile / Zhizhan Yang（仅论文署名）、Oren E. Eliezer（双名主机构不明）、Terri Fiez（已退休）、Ali H. Nayfeh（已逝世）、Edgar Sánchez-Sinencio（曾任讲席）、Lei Li (HIT)（仅共著署名措辞）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,963 人，现差 **6,377 人**（expand18 差 6,282 人，差额随学者总数 +190 行扩大，覆盖人数不变）。量级缺口说明：无简介与模板简介合计 13,764 人，占未覆盖的 96.0%；即便 575 篇非模板未覆盖简介全部回收，覆盖也只到 2,161/15,926（13.6%），仍差 5,802 人。简介现职措辞增量已枯竭（连续 expand16–19 四轮非模板未覆盖简介 570→575→575→575 人、现职措辞可回收者均为 0），量级缺口只能靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并；「与 X 相关」30 人若要计入须先由维护者改口径，本轮未擅自放宽。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
