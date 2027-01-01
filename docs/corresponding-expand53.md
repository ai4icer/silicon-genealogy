# 通讯作者替代来源验证 Expand53

日期：2027-01-02。基线 HEAD f7b9164。本批只写本文，不写
`data/corresponding_expand53.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0、
Crossref TDM/link 可用上限 5/48 且实测可达 0/1、Europe PMC
元数据 0/20 与全文 pmcid 1/40、Semantic Scholar 无字段、
OpenCitations 0、出版方脚注已入图 152 篇）。

本批新源：**OpenAIRE Graph API v4**
（`api.openaire.eu/graph/v4/research-products`）。选它的理由：
数据模型里作者对象之外还有 `contactPeople`/`contactGroups`
字段，且 `instances[].urls` 给出各仓储实例链接，理论上可走
「元数据联系人字段」或「仓储实例全文脚注」两条路线；API 支持
`pids.value` 一次批量查至多 50 个 DOI，低频即可完成样本。
候选筛选时也探了 CORE.ac.uk API v3：免 key 搜索可用但
`authors` 只有姓名、`fullText` 需注册 key 才给，探针 1 篇
脚注真值论文 `totalHits=0` 且响应头限额仅 10、剩余 2，
故未作本批主源（仅 1 个探针请求，不据此报 CORE 覆盖率）。

字段核查（先于抽样）：OpenAIRE 官方数据模型中 `authors[]`
只有 `fullName`/`rank`/`name`/`surname`/`pid`，无通讯标记；
`contactPeople` 定义在「Other research product」子类型下
（「负责提供该资源进一步信息的人」），并非 Publication
子类型字段。本批样本实测与此一致，见下。

## 方法

- 样本：`data/papers_extra.csv` 中 DOI 非空的 7,226 篇里以
  固定种子 `random.Random(53)` 随机抽 40 篇。样本年份字段
  2021–2026 年（2021 年 3 篇、2022 年 4 篇、2023 年 11 篇、
  2024 年 8 篇、2025 年 7 篇、2026 年 7 篇），16 个 venue，
  以 JSSC（9）/TCAS-I（7）/ISCAS（4）/IEDM（3）为主。
- 40 个 DOI 以 `filter=pids.value:<doi1>|...|<doi40>` 一次
  批量查询（`page_size=100`），只认返回记录 `pids` 中
  scheme=doi 与样本 DOI 精确一致者；逐篇记录作者对象键集、
  全记录中含 correspond/email 的键、`contactPeople`/
  `contactGroups`、`bestAccessRight` 与 `instances[].urls`。
- 全文路线抽查：对带仓储实例链接且与脚注真值重叠的论文，
  跟进其仓储落地页/API 核 PDF 可得性；另取 1 篇 arXiv 实例
  PDF 查前两页有无显式通讯作者声明（只认显式声明，
  通用邮箱格式不算）。
- 低频顺序请求共 6 个（CORE 探针 1、OpenAIRE 真值探针 1、
  OpenAIRE 批量 1、HAL 落地页与 API 各 1、arXiv PDF 1），
  未触发 403/429。原始记录在私有工作目录
  `expand53_corresponding_openaire/`（未入仓）。

## 结果：元数据通讯标记 0/40，全文实例上限 4/40（10%），未过门

- 收录覆盖：40/40 全部命中且 DOI 精确对应，OpenAIRE 对
  本库论文的收录本身无问题（来源以 Crossref 为主，
  40/40 记录含 Crossref 实例，另有 DBLP 等）。
- 通讯字段：40 篇共 262 位作者，作者对象键集恒为
  `id/fullName/name/surname/rank/pid`，无通讯标记；
  全记录递归扫描含 correspond/email 的键为 **0**；
  `contactPeople`/`contactGroups` 非空 **0/40**。即元数据层
  通讯作者覆盖 **0/40（0%）**，与字段定义在 Other 子类型
  下一致，Publication 记录不填。
- 全文实例路线：`bestAccessRight` 为 OPEN 仅 5/40
  （12.5%）、CLOSED 35/40；84 个实例的 urls 中 PDF 直链
  **0/40**，绝大多数是 doi.org（76 条）与 dblp.org
  （28 条）落地页；带非 DOI/DBLP 仓储落地页的论文仅
  **4/40（10%）**（HAL、Lirias、arXiv+机构仓储、DOAJ
  各 1 篇）。即使假设这 4 篇全部能取到 PDF 且脚注都有
  显式通讯声明，该路线覆盖上限也只有 10%，远低于 80%。
- 全文抽查 2 篇均无可提取声明：与脚注真值重叠的 TCAS-I
  论文（真值通讯作者 Eugene Koskin）的 HAL 实例经 HAL
  API 核实无 `fileMain_s`，只有元数据、无 PDF 寄存；
  DATE 论文的 arXiv PDF 前两页无 corresponding 字样，
  只有通用格式邮箱。已查提取 0/2。
- 准确性：样本与 `data/corresponding*.csv` 脚注真值
  （154 篇）重叠 1 篇（上述 TCAS-I 论文），但 OpenAIRE
  对该篇既无通讯标记也无可取全文，可比对 0 篇，
  **准确性未验**。覆盖 0%（元数据）/上限 10%（全文实例）
  均未过门，不写 `data/corresponding_expand53.csv`。

## 距 80% 判据的差距

- 当前带标记 152/8,451（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,761 篇，差约 78.2 个百分点、约 6,609 篇。
- OpenAIRE 元数据无通讯字段、仓储全文实例上限约 10% 且
  抽查无可提取声明，不能补齐缺口；后续只能靠逐篇脚注核实、
  Dimensions 等新数据源获批后样本验证，或等上游存入规范
  变化，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
