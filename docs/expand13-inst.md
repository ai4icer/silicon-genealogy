# expand13 机构归属扩围（2026-12-31）

口径沿用 expand7–12：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。本轮改 `scripts/build_institutions.py`（确定性规则/CANON 小扩围），未改主表/graph/site，未 build 线上数据，未 commit/push；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一 `data/graph.json`，学者 14,758 行，沙盒输出不入仓）。

## 改动（scripts/build_institutions.py）

1. **导师职称不再被学位守卫误杀**：`DEGREE_AFTER` 的「硕士/博士」增加负向前瞻，排除「硕士生导师/博士生导师」（此前「哈尔滨工业大学（威海）博士生导师」中「博士」命中学位守卫、且与职称词同位，整条被拦）。回收哈工大（威海）博士生导师 7 人：Ming Jin、Fenggang Yan、Shuai Liu (HIT-Weihai)、Zhanfeng Zhao、Tao Jin、Libao Deng、Qinghua Luo。
2. **postdoc / later-at / 后在·后到**：`role … at X` 增加 postdoc/postdoctoral，另加中文「博士后在X」；EXPLICIT_BEFORE 增加「后在/后到」，ROLE_BEFORE 增加 `later at`。回收 Jonah Van Assche（斯图加特大学博士后）、Christian Venerus（后在 Apple）、Hyunsoo Chae（后在 Cadence）。
3. **机构旧名括注不再误染**：「affiliated with Institute of Science Tokyo (formerly Tokyo Institute of Technology)」中 formerly 指机构旧名而非本人过去任职，`_tainted_institutions` 对「(formerly <旧名>)」括注不再 taint 同一机构。回收 Xiaolin Wang（东京科学大学）。
4. **在X研究（收紧版）**：仅当「研究」紧随机构名（或实验室/研究所/研究院/中心/基金会后缀）时计为现职；「收录于X机构典藏，研究方向…」类典藏提及不计（Yi-Hung Yang 实测仍未覆盖）。
5. **CANON 补 7 条**：pSemi、National Institute of Information and Communications Technology（日本信息通信研究机构，NICT）、Rhonexum、Axiro、IT'IS Foundation（IT'IS基金会）、Gwangju Institute of Science and Technology（光州科学技术院，GIST）、National ASIC System Engineering Research Center（国家专用集成电路系统工程技术研究中心）。CANON 453 → 460 条。对应现职明示者 8 人：Chetan Kumar Dabhi（pSemi 高级工程师）、Akifumi Kasamatsu（NICT 研究者）、Hung-Chi Han（Rhonexum 联合创始人兼 CTO）、Samet Zihir（Axiro 部门总经理）、Yijian Gong 与 Marie-Christine Gosselin（在 IT'IS 基金会研究）、Minjae Lee（光州科学技术院从事 PLL 研究）、Shengli Lu（国家专用集成电路系统工程技术研究中心副主任）。

## 沙盒对照实测

- 覆盖 1,557/14,758（10.6%）→ **1,576/14,758（10.7%）**，净增 **+19 人**；机构数 259 → 267；来源拆分 bio 1,081→1,101、bio-generic 11→10、affiliation 423 与 audit 42 不变。
- 新增 19 人即上述 7+3+1+8；移除 0 人；改归 1 人：Il-Min Yi 由泛型提取的截断名「Gwangju Institute」归一为 CANON 全名 Gwangju Institute of Science and Technology（同一机构，来源 bio-generic→bio）。
- 存疑不并复核通过：Ruibing Dong（曾隶属 NICT，过去时守卫仍拦截）、Yi-Hung Yang（机构典藏提及）、Bindi Wang（双 affiliated）、Lei Li (HIT)（共著 affiliated、身份未确证）、Hao Chen（仅论文署名措辞）、过期学生记录（Xuesen Qian / Ziming Wang / Tingting Shi / Jacob Breiholz）均仍未覆盖。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,379 人，现差 **5,803 人**（改前差 5,822 人）。未覆盖者简介绝大多数为「现职机构与头衔未核」的合著聚类模板、学位机构或过去任职，简介现职措辞的确定性增量已基本回收完毕（本轮 +19）；量级缺口仍靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
