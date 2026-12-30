# 数据模型 / Data model

## Person
| 字段 | 说明 |
|---|---|
| id | OpenAlex author id / `orcid:<id>` / `name:<归一化姓名>`（消歧 v1，见下） |
| name | 英文显示名 |
| name_zh | 中文名，可空；仅在有公开证据（见 `data/name_zh.csv` 的 evidence_url）时填写，绝不按拼音猜汉字/自创音译；中文界面优先显示中文名（英文括注），搜索支持中文名 |
| name_zh_type | `native` 本名（大学中文主页/机构中文页/中文署名，拼音与机构/方向核对一致）/ `transliteration` 通行译名（中文教材译本/出版社页/中文百科已通行的译法，站点标「译」与本名区分） |
| orcid | 可空 |
| institutions | 论文署名机构 Top 3（Crossref affiliation / OpenAlex） |
| fields | 领域标签：`pll`（种子圈默认）/ `analog` / `rf` / `adc` / `power` / `serdes`（二期批次）/ `digital` / `eda` / `device`（三期批次）/ `rfic`（射频集成电路，`rf` 的显式子集，与 `rf` 并存不更名，搜索 rf/rfic 互通）/ `rfid`（RFID/无源感知/反向散射）/ `trx`（收发机：无线/BLE/Wi-Fi/蜂窝/毫米波/有线 SerDes 收发，搜索 TRX/transceiver/收发机命中；主力产出为完整收发/接收/发射系统才标，纯 PLL/VCO/PA/LNA 单模块不标）（见 `data/field_tags.csv`），一人可多标签；判定看主力研究产出：数据转换架构归 `adc` 非 `analog`，设计芯片归 `digital`、设计工具归 `eda`，器件物理/工艺归 `device`、用器件做收发电路归 `rf`，时钟/抖动归 `pll`、完整有线链路归 `serdes` |
| bio_zh / bio_en | 学者简介，中英各 1–2 句（机构/职位 + 研究领域 + 代表性方向），见 `data/bios.csv`；每个事实须有公开证据（大学主页/实验室页/百科/出版社），`bio_evidence_url` 为证据页；查不到公开页者仅写图内可证信息（学位机构/领域/学生数）并在 bios.csv 标注 graph-only、证据留空；不编造头衔/奖项/年份。站点人物卡与搜索结果显示简介+领域标签，文本树显示中文短版 |
| venue_tier | 顶会顶刊库内计数（中性指标，非排名/总分）：顶会 ISSCC/VLSI/IEDM/CICC/ESSCIRC/A-SSCC/RFIC/ISCAS/DAC/ICCAD/DATE/ASP-DAC，顶刊 JSSC/TCAS-I/TCAS-II/TMTT/TCAD/TED/TVLSI；分 venue 计数+顶会/顶刊拆分+一作/末位拆分+年份范围。仅覆盖图内入图论文（种子库匹配 1,275 篇 + `data/papers_extra.csv` 补充入图论文，后者以 Google Scholar 等检索为线索、逐篇以 DOI/venue 公开出处核实后录入），非全生涯发表记录；同名归属以消歧 v1 节点为准，存疑不另计 |
| topics | 方向标签（种子库 arch_technique）Top 4 |
| venues | venue 计数 |
| paper_count / first_year / last_year | 入图论文统计（仅种子圈内，非全部产出） |
| degree_institution / degree_year | 学位机构与年份，可空，师承核查后填充 |
| career_path | 职业路径列表，可空（如 PhD → postdoc → faculty/industry） |
| industry_destination | 工业界去向，可空（IC 毕业即进工业界是常态，必须收） |
| papers | 代表作（标题/venue/年份/DOI，至多 8） |

## Edge
- **合作边 coauthor**：合著自动生成，weight=合著篇数，附论文清单。图中蓝色。
- **师承边 advisor**：人工审核后入 `data/advisor_edges.csv`。图中橙色。
  - relation_type 枚举：`phd` / `ms` / `co-advised` / `postdoc`，显式标注不混为一谈；
  - confidence：`L1_verified`（学位论文导师栏/致谢、导师主页毕业生名单、本人 CV）
    / `L2_inferred`（强推断，UI 明确标推断）；
  - evidence_url 必填，无证据不入图。
- **候选队列** `data/advisor_candidates.csv`：固定末位合著启发式生成，
  status=`inferred_candidate`，仅供人工核查，**不进公开图、不作事实展示**。

## 消歧 v1 与已知局限
- 优先 OpenAlex author id，其次 ORCID，否则归一化姓名（去重音、小写）。
- 局限：同组同名两人可能合并；跨校升学同人可能拆分；Crossref 无作者 ID，
  姓名归一化是当前主路径。敏感记录展示前必须人工核验。
- 二期：机构轨迹 + 二度合著者重合聚类；Wikidata P184（doctoral advisor）作师承种子源。

## 数据源
种子：PLL/VCO 调研库 1,295 篇。补全：Crossref（当前默认）/ OpenAlex
（`--source openalex`，共享 IP 预算受限时自动硬停不重试）。
只用开放元数据与公开页面，不爬封闭数据库。

## 排名板块口径（site/rankings.html）
多榜单而非单一总分：顶会+顶刊总计数、顶会、顶刊、近五年活跃
（2021–2026 顶会顶刊计数，venue_tier.recent_*）、学生数（带证据
师承边计数）、一作、末位；每榜 Top 100，可按十二领域
（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）筛选。
全部为库内覆盖计数（图内入图论文 + 已核师承边），非全生涯发表
记录、非学术质量排名；同名存疑不另计。纯前端静态，数据随
build_graph.py 构建生成（site/graph-data.js）。
