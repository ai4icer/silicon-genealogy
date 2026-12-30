# 学者简介批次（导师端点全量，2026-12-30）

目标：人物带简介、看得出是哪个领域。覆盖优先级第一档：师承边导师端点
（按学生数排序），共 240 人，六批（A–F，每批 40 人）并行核查，
原始表 `data/bios_batchA.csv` … `data/bios_batchF.csv`，
合并为 `data/bios.csv`（240 条）。

## 规范
- `bio_zh` / `bio_en` 各 1–2 句：机构/职位 + 研究领域 + 代表性方向
  （中文中位 72 字，英文中位 29 词）。
- 每条事实来自亲自打开核对的公开页（大学主页/实验室页/百科/出版社/IEEE），
  `evidence_url` + `evidence_note` 逐条对应；搜索摘要与模型说法不算证据。
- 查不到可靠公开页或无法消歧者仅写图内可证信息并标注 graph-only，
  证据留空：本批 2 人（John Charles Wright、Bin Xia，同名无法消歧）。
- 不编造头衔/奖项/年份；历史职位用曾任/过去时。
- `field_suggest` 为按证据页核定的九线领域标签权威集
  （pll/analog/rf/adc/power/serdes/digital/eda/device）：
  新增标签 288 个、修正移除 13 个（其中 field_tags.csv 删除 10 行，
  种子默认 pll 误标 3 处由 bios 权威集覆盖）；
  原无标签的 21 位导师全部补齐（Clark Nguyen、Chi Hang Chan、
  Rikky Muller、John Long、Ehsan Afshari、Amir Mortazawi、Euisik Yoon、
  Robert W. Brodersen、Asad M. Madni、Ben Seng-Pan U、Ioannis Kymissis、
  James Kerr Roberge、Man-Kay Law、Mina Rais-Zadeh、Mingoo Seok、
  Mona Jarrahi、Richard Brown、Ronald Dreslinski、Shadi Dayeh、
  Xiaofan Jiang、Xiaofang Zhou）。
- 领域判定边界：数据转换架构归 adc 非 analog；设计芯片归 digital、
  设计工具归 eda；器件物理/工艺归 device、用器件做收发电路归 rf；
  时钟/抖动归 pll、完整有线链路归 serdes。

## 结果
- 导师端点简介覆盖 240/240（100%），其中带公开证据 238 条、
  graph-only 2 条；应用到 257 个人物节点（含 17 个同名重复节点）。
- 站点人物卡显示简介+领域标签+来源链接，搜索结果带领域与简介片段，
  文本树显示中文简介短版。
- 协调者抽查 3 条证据页原文一致（Razavi UCLA 页、Clark Nguyen
  Berkeley 页、Kinget Columbia 页）。

## 剩余批次
- 高频端点（学生端高频/合作高频）与 ≥2 篇学者（1,110 人）简介分批续；
- graph-only 2 人待消歧证据；同名重复节点（17 人）待消歧 v2 合并。
