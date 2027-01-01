# 通讯作者替代来源验证 Expand54

日期：2027-01-02。基线 HEAD 6749cb0。本批只写本文，不写
`data/corresponding_expand54.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0、
Crossref TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文
pmcid 1/40、Semantic Scholar 无字段、OpenCitations 0、
OpenAIRE 元数据 0/40 与全文实例上限 4/40、CORE 探针未作主源、
出版方脚注已入图 152 篇）。Dimensions 申请待提交，本批未碰。

## 选源与字段核查

候选评估：BASE Search API 的 Dublin Core 字段无通讯标记，
仅有仓储全文链接路线，但实测探针 1 个请求即返回
「Access denied」（API 需 IP 注册），按硬停处理、未绕过；
NASA ADS 与 AMiner 需 token/key，ORCID 公开 works 的
contributor-role 只有 author/CRediT 等、无通讯角色且按 DOI
反查需先有作者 ORCID，Lens 无公开 API，dblp 作者只有
姓名/pid 与 ee 链接、INSPIRE-HEP 以高能物理为收录范围，
均不如本批主源有希望。

本批主源：**Internet Archive Scholar / fatcat**
（`scholar.archive.org` 的 fatcat v2 API）。理由：fatcat
数据模型中 release 的 `contribs[].extra` 明确可记录
「this is the corresponding author」一类附加上下文，且有
`files` 全文存档端点，理论上「元数据标记」与「存档全文
脚注」两条路线都可走；按 DOI 直查
（`GET /api/fatcat/v2/release/lookup?id_type=doi&id_value=<doi>`）
免 key。旧域名 `api.fatcat.wiki` 探针连接被远端关闭，
改用 scholar.archive.org 上的 v2 API（同一 fatcat 目录，
其 release 页的 API JSON 链接即指向该端点）。

字段核查（先于抽样）：以 1 篇脚注真值论文探针，`contribs[]`
键集为 `creator_id/extra/given_name/position/raw_affiliation/
raw_name/release_id/role/surname`，`role` 恒为 `author`，
`extra` 仅见 `{"seq": "first"}`（Crossref 作者顺序标记，
非通讯标记）；`files` 端点可用。故样本逐篇同时查元数据
标记与存档全文两个口径。

## 方法

- 样本：`data/papers_extra.csv` 中 DOI 非空的 7,230 篇里以
  固定种子 `random.Random(54)` 随机抽 40 篇。样本年份字段
  2021–2026 年（2021 年 6 篇、2022 年 4 篇、2023 年 7 篇、
  2024 年 9 篇、2025 年 5 篇、2026 年 9 篇），23 个 venue，
  以 JSSC（6）/ISSCC（3）/TCAS-II（3）/ISCAS（3）为主。
- 逐篇顺序低频请求（间隔约 0.7 秒）：先 DOI lookup JSON，
  只认返回记录 `extids` 中 DOI 与样本精确一致者；命中者
  再查 `files` 端点计存档全文。逐篇记录 contribs 键集、
  role、extra、全记录递归扫描含 correspond/email 的键与
  字符串、files 数量。403/429 硬停不绕（本批未触发）。
- 请求数：样本 70 个（lookup 40 + files 30）；选源探针
  9 个（BASE 1、旧 fatcat 域名 1、scholar release 页 1、
  v2 release/contribs/files 探针 3、lookup 参数探针 3）。
  原始记录在私有工作目录 `expand54-corresponding/`（未入仓）。

## 结果：收录 30/40，通讯标记 0/40，存档全文 0/40，未过门

- 收录覆盖：lookup 命中 30/40（75%），命中者 DOI 全部
  精确对应；未收录 10/40 返回 404（以 2025–2026 年新论文
  与 CICC/ISSCC/A-SSCC 等会议论文为主，fatcat 导入滞后）。
  命中记录来源以 `legacy_import`（24/30）为主。
- 通讯字段：30 篇共 174 位作者，contribs 键集恒定、
  `role` 全部为 `author`；`extra` 非空仅
  `{"seq": "first"}` 一种（29 篇各 1 处，即首位作者的
  Crossref 顺序标记，不是通讯标记，未据此推断）；
  全记录递归扫描含 correspond/email 的键或字符串为
  **0**。即元数据层通讯作者覆盖 **0/40（0%）**——
  数据模型允许记录通讯上下文，但实际导入从未填充。
- 全文路线：30 篇命中记录的 `files` 全部为空，
  存档全文 **0/40（0%）**，无可取 PDF 查脚注，
  该路线上限即 0%。
- 准确性：样本与 `data/corresponding*.csv` 脚注真值
  （154 篇）重叠 2 篇（JSSC 2024 与 TCAS-II 2021 各 1 篇，
  真值通讯作者分别为 Heejin Yang 与 Lianxi Liu），
  两篇均被收录但 fatcat 既无通讯标记也无存档全文，
  可比对 0 篇，**准确性未验**。覆盖 0% 未过门，
  不写 `data/corresponding_expand54.csv`。

## 距 80% 判据的差距

- 当前带标记 152/8,455（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,764 篇，差约 78.2 个百分点、约 6,612 篇。
- fatcat 元数据从未填充通讯上下文、存档全文对本库样本
  为 0，且收录本身只有 75%，不能补齐缺口；后续只能靠
  逐篇脚注核实、Dimensions 等新数据源获批后样本验证，
  或等上游存入规范变化，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
