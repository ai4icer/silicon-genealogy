# 通讯作者替代来源验证 Expand52

日期：2027-01-02。基线 HEAD b84807e。本批只写本文，不写
`data/corresponding_expand52.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色累计
0/142、Crossref TDM/link 可用上限 5/48 且实测可达 0/1、
Europe PMC 元数据 0/20、OpenCitations 0/20、Semantic Scholar
无字段、出版方脚注已入图 152 篇）。本批并行批次在用
Crossref，本批未用 Crossref。

本批新源：**Europe PMC 全文 JATS XML 的 `contrib` `corresp`
属性**，即对有 PMC 全文的论文取 `fullTextXML`，以带
`corresp` 标记的作者为通讯作者。Expand48 验的是 Europe PMC
元数据层（0/20 查到），本批验的是全文层标记，未重复。

## 方法

- 样本：`data/papers_extra.csv` 中 DOI 非空的 7,226 篇里以
  固定种子 `random.Random(52)` 随机抽 40 篇。样本 2021–2026
  年（2021 年 10 篇、2022 年 5 篇、2023 年 3 篇、2024 年
  5 篇、2025 年 8 篇、2026 年 9 篇），19 个 venue，以
  JSSC/ISCAS/TCAS-II/TMTT 为主。
- 逐篇查 Europe PMC REST `search?query=DOI:"..."&format=json`
  （`resultType=core`），只认返回 DOI 与样本 DOI 精确一致的
  记录，取其 `pmcid`/`isOpenAccess`/`inPMC`/`inEPMC`；有
  `pmcid` 者再取 `{pmcid}/fullTextXML`，解析 JATS 中
  `contrib` 元素的 `corresp` 属性（附带记录 `xref
  ref-type="corresp"` 与 `corresp` 元素，但不计入主指标）。
- 低频顺序请求，间隔 ≥2.2 秒，403/429 硬停不绕；本批共
  42 个请求（search 40 + fullTextXML 1 + alternate 形式
  核查 1），未触发 403/429。原始记录在私有工作目录
  `expand52_corresponding_europepmc.json`（未入仓）。

## 结果：pmcid 覆盖 1/40（2.5%），全文可取 0/1，未过门

- search 40/40 返回 200，但 39/40 `hitCount=0`，即 Europe PMC
  根本未收录；精确 DOI 命中仅 **1/40（2.5%）**，该篇带
  `pmcid`（JSSC 2024 年 1 篇，`inPMC=Y`、`inEPMC=Y`），但
  `isOpenAccess=N`。样本带 pmcid 比例 1/40（2.5%），
  `isOpenAccess=Y` 为 0/40。本库以 IEEE 电路论文为主，
  Europe PMC 是生物医学仓储，只有少数受资助稿件以作者稿
  形式进 PMC，覆盖上限即被卡在个位数百分比。
- 全文可取性：对唯一带 pmcid 的论文取 `fullTextXML` 返回
  **500**（JSON 错误体）；为排除端点形式问题补测
  `articles/{pmcid}?fullTextXML` 形式，返回 404（该路径
  不存在），确认主端点形式无误、是该篇全文不可取。全文
  可取 **0/1**，样本口径 0/40。
- `corresp` 属性：无一篇取得 XML，带标记论文 0/40；已取
  全文口径分母为 0，属性存在比例无从计算。即使假设唯一
  pmcid 论文全文可取且 `corresp` 标记完整准确，该源覆盖
  上限也只有 2.5%，远低于 80% 判据，明显不可行，不换源
  凑数、不批量写数据。
- 准确性：样本与 `data/corresponding*.csv` 脚注真值
  （154 篇）重叠 1 篇（即上述 JSSC 2024 年论文，真值通讯
  作者 Jungho Lee），但其全文不可取，可比对 0 篇，
  **准确性未验**，只能报覆盖上限 2.5%。覆盖与准确均未
  过门，不写 `data/corresponding_expand52.csv`。

## 距 80% 判据的差距

- 当前带标记 152/8,451（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,761 篇，差约 78.2 个百分点、约 6,609 篇。
- Europe PMC 全文 JATS 路线覆盖上限约 2.5% 且实测全文
  可取 0，不能补齐缺口；后续只能靠逐篇脚注核实、Dimensions
  等新数据源获批后样本验证，或等上游存入规范变化，不降
  判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
