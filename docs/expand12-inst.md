# expand12 机构归属扩围（2026-12-31）

口径沿用 expand7–11：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。本轮改 `scripts/build_institutions.py`（确定性规则扩围），未改主表/graph/site，未 build 线上数据，未 commit/push；覆盖变化为本地沙盒对照实测（HEAD 版脚本 vs 新版脚本，同一 data/graph.json，学者 14,542 行）。

## 改动（scripts/build_institutions.py）

1. **在读学生现职机构**：简介明示在读（博士生/博士研究生/研究生/博士候选人、PhD/doctoral/graduate student|candidate、student/doctoral researcher … at X）计为现任机构，不再被学位守卫一律拦截。防误扩：毕业/学位措辞、过期记录（20XX级、20XX年入学、20XX-entry、class of 20XX、20XX年简介、学生词后带（20XX））一律排除；formerly/was a student 由既有过去时守卫排除。
2. **affiliated / member / now-with 措辞**：ROLE_BEFORE 增加 `affiliated with`、`member of`、`now with/at`、`currently at/with`；ROLE_AFTER 增加课题组成员/组成员/实验室成员、架构师。双机构并列「affiliated with X and Y」同句出现两个不同机构时整句跳过（主机构存疑不并，如 Bindi Wang）。
3. **role … at X（中间隔院系）**：如 director of the Institute … at FAU Erlangen、Researcher in the Department … at Burapha University、professor of … at Universiti Malaya；中间含 PhD/degree/graduated/earned/received/formerly 等学位/过去词则不计。
4. **现隶属/现任职显式现职标记**：加入 EXPLICIT_BEFORE 与 taint 救援（如「曾任职于 NEC，现隶属东京科学大学」不再被同句过去时守卫误杀）。
5. **CANON 补 4 条 + 1 别名**：IIT Kanpur（印度理工学院坎普尔分校）、Universiti Malaya（马来亚大学）、Burapha University（泰国东方大学）、Vango Technologies（杭州万高科技）；FAU Erlangen-Nürnberg 增加别名 FAU Erlangen。CANON 449 → 453 条。
   注：中文「署名」未加入现职措辞（论文署名≠现职）；Sunghwan Park、Jill Mayeda、Xiaoling Yi 靠英文 affiliated with 收录，Hao Chen 仅中文署名措辞仍未覆盖，符合口径。

## 沙盒对照实测

- 覆盖 1,518/14,542（10.4%）→ **1,557/14,542（10.7%）**，净增 **+39 人**；机构数 255 → 259；来源拆分 bio 1,016→1,081、affiliation 446→423、bio-generic 14→11、audit 42 不变（部分人由署名/泛型提取升级为简介现职，故来源间有迁移）。
- **expand9/11 的 29 人安全扩围清单 29/29 全部回收**（Yogesh Singh Chauhan、Kazuaki Kunihiro、Zhong Tang、Kunnong Zeng、Tzu-Yuan Huang、Marvin Joshi、Naga Sasikanth Mannem、Charles A. Lynch、Emir Ali Karahan、Basem Abdelaziz Abdelmagid、Mohamed Eleraky、Edward Liu、Mingyang Gu、Xiyu He、Yihang Cheng、Shuhan Liu、Harikrishnan Ramiah、Sunghwan Park、Jill Mayeda、Xiaoling Yi、Samyadip Sarkar、Gourab Barik、Niels Fakkel、Samir Nooshabadi、Atefeh Sohrabizadeh、Yan Zhao、Young-Ho Kwak、Pruek Vanna-Iampikul、Robert Weigel）。
- 清单外同规则新增 10 人：Chuxiong Lin、Jieyu Li（上海交通大学博士生）、Durand Jarrett-Amor（多伦多大学博士候选人）、Lorenzo Piotto（帕维亚大学博士生）、Matteo Perotti（ETH 苏黎世博士研究生）、Nandor G. Toth（代尔夫特理工大学博士生）、Mostafa Ayesh（南加州大学）、Nathaniel Safron（台积电，affiliated）、Nick Nianxiong Tan（Vango Technologies，affiliated）、Yuxiao Zhao（复旦大学研究生）。
- 移除 0 人；改归 1 人：Cicero S. Vaucher 由代尔夫特理工大学（兼职教授）改归 NXP（雷达产品架构师，主职优先于兼职，符合既有 part-time last resort 口径）。
- 存疑不并复核通过：Bindi Wang（双 affiliated）、Yue Chao（Formerly a student）、Xuesen Qian / Ziming Wang（20XX级硕士在读过期记录）、Tingting Shi（2014级博士研究生）、Jacob Breiholz（2019年简介博士生）均仍未覆盖。

## 距判据与后续

距「机构归属 ≥50%」需覆盖 ≥7,271 人，现差 **5,714 人**（改前差 5,753 人）。简介现职措辞的确定性增量已基本回收完毕（本轮 +39）；量级缺口仍靠外部署名采集（OpenAlex `authorships.institutions` 与通讯作者补采同源，见 expand11-corresponding-inst.md），署名机构为发文时机构、入表须排在简介现任之后并披露口径，存疑不并。未用 Magpie：均为确定性规则与沙盒对照统计，模型线索不作证据。
