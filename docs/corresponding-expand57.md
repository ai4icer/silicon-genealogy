# 通讯作者替代来源验证 Expand57

日期：2027-01-02。基线 HEAD b2dc7f6。本批只写本文，不写
`data/corresponding_expand57.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与
TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
Semantic Scholar 无字段、OpenCitations 0、OpenAIRE 元数据 0/40
与全文实例上限 4/40、fatcat 元数据 0/40 与存档全文 0/40、
HAL 0/40、BASE API 需 IP 注册被拒、INSPIRE-HEP 收录 2/40
标记 0/40、出版方脚注已入图 152 篇）。Dimensions 申请待提交，
本批未碰。

## CORE 续查：同一样本从第 3 篇续，第 6 篇再遇 429 硬停

样本沿用 Expand56 固定种子 `random.Random(56)` 抽的 40 篇、
同顺序（年份/venue 分布与 Expand56 文档一致，复现核对通过）。
本轮从第 3 篇起顺序低频续查 CORE
（`api.core.ac.uk/v3/search/works?q=doi:"<doi>"`，间隔 10 秒）：

- 第 3 篇 `10.1109/isscc49663.2026.11409041`：200，
  `totalHits=0` 未收录。
- 第 4 篇 `10.1109/tcsi.2022.3204655`：200，
  `totalHits=0` 未收录。
- 第 5 篇 `10.1109/tcsii.2022.3181691`：200，精确命中 1 条。
  作者对象只有 `name`（且姓名以「姓, 名」与「名 姓」两种
  形式重复出现，共 8 条），全记录无 correspond/email/contact
  键，`contributors` 为空，`fullText` 仅 35 字符（非正文）；
  有 `downloadUrl` 与 1 条 `sourceFulltextUrls`，但实际下载
  返回 **403**（机器人防护），按口径硬停不绕、未重试，
  全文脚注路线本轮不可达。
- 第 6 篇 `10.1109/tnano.2024.3361718`：**429**
  （`x-ratelimit-limit: 10`、剩余 0、无 retry-after），
  按口径硬停不绕、未重试。响应头剩余量在 7→7→10→0 间
  跳动，配额为共享出口、非本任务独占。

CORE 累计完成 5/40（Expand56 第 1 篇命中无标记无全文、
第 2 篇未收录；本轮第 3、4 篇未收录、第 5 篇命中无元数据
标记），收录命中 2/5、通讯标记 0/5。样本未补完，不据此
报 CORE 覆盖率；续查点为第 6 篇，待配额窗口恢复后同顺序
续跑。已完成 5 篇里 2 篇命中均无元数据通讯标记，CORE 即便
补完，标记也只能靠全文下载路线，而该路线本轮实测 403。

## 替代源：DataCite 样本 40 篇，收录 0/40，未过门

CORE 再遇 429 后另选未验过的公开聚合源。先核字段可能性：
DOAJ 作者对象只有 `name/affiliation/orcid`，无通讯标记
可能性，排除（未发请求）；Lens 需申请 token、非免费无 key，
排除。选 **DataCite**（`api.datacite.org/dois/<doi>`，
免费无 key）：其元数据 schema 的 `contributorType` 受控词表
含 `ContactPerson`（定义为「了解如何访问/排查该资源问题的人，
也可为控制访问的机构联系点」），是结构化联系人标记的
可能性字段；即便命中，其语义与「通讯作者」不完全等同，
入图前还须与脚注真值比准确性。

方法：同一样本 40 篇、同顺序，逐 DOI 顺序低频请求
（间隔 1 秒，共 40 个），只认返回记录与样本 DOI 精确一致者；
403/429 硬停不绕（本批未触发）。

结果：40/40 全部 **404**，收录覆盖 **0/40（0%）**，
通讯标记 0/40。本库 DOI 主体为 Crossref 注册（IEEE/ACM 等），
不在 DataCite 注册表内，`ContactPerson` 字段无从填充。
未过门，不写 `data/corresponding_expand57.csv`，不批量。

## 准确性与请求账目

- 样本与脚注真值（`data/corresponding_expand49.csv` 154 篇，
  主表 `publisher_footnote` 同为 154 行）重叠 0 篇，
  CORE 与 DataCite 均无可比对篇目，**准确性未验**。
- 请求数合计：CORE 样本 4（3 次 200、1 次 429）+
  CORE 全文下载 1（403）+ DataCite 样本 40（全 404）。
  DOAJ/Lens 仅字段/条款核查，未发 API 请求。
  原始记录在私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,514（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,812 篇，差约 78.2 个百分点、约 6,660 篇。
- 本轮两个源均未补齐缺口：CORE 样本仍未验完（5/40，
  命中篇无元数据标记、全文下载 403），DataCite 收录 0/40。
  后续靠 CORE 配额恢复后从第 6 篇续查、Dimensions 获批后
  样本验证、逐篇脚注核实，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
