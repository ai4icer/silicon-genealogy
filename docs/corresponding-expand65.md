# 通讯作者替代来源验证 Expand65

日期：2027-01-02。基线 HEAD `98824f1`（Expand64）。本批两源均
未过门，不写 corresponding 批次表、不改主表/graph/site/README/
STATE，未 build、未 commit、未 push。判据不降，不以首位/末位
作者冒充通讯作者，不以邮箱推断通讯作者，不登录、不付费、
不绕反爬挑战；403/429 硬停不绕（本批未触发）。

选源说明：Wikidata SPARQL 与 ORCID Public API 为 Magpie main 组
建议的候选（模型线索、非证据），本批已实测核页/核字段后才下
结论。已验未过门源不重复（OpenAlex、Crossref、Semantic Scholar、
Europe PMC、出版社落地页、PubMed、DOAJ、CiNii、arXiv、CORE、
TechRxiv、DataCite、INSPIRE-HEP、HAL、fatcat、OpenAIRE、BASE、
Scilit、Unpaywall、私人库脚注；Lens/X-MOL/AMiner 已于 Expand61
探针判定不可用，DBLP 已于 Expand54/56 记录字段与机器人拦截，
本批均未重跑）。ORCID 此前仅有桌面字段判断（Expand54/63），
本批首次做正式样本验证。

样本（两源共用）：自 `data/graph.json` 论文 8,875 篇、DOI 唯一
8,772 篇中，排除脚注真值对照 2 篇后，对排序后的唯一 DOI 列表
以固定种子 `random.Random(65)` 抽 40 篇（DOI 前缀 10.1109 共
37 篇、10.23919 共 2 篇、10.1145 共 1 篇；年份 2015–2026；
JSSC/TMTT 各 5、ISSCC 4、TCAS-I 3，OJ-SSCS/DAC/VLSI/MWTL/
TVLSI/EDL/ISCAS/TCAD 各 2，其余 7 个 venue 各 1），另加脚注
真值阳性对照 2 篇（`data/corresponding_expand49.csv` 前 2 篇，
CICC 2026 与 IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis），合计 42 篇。样本 40 篇与脚注真值表
（154 行，其中 152 篇在 graph 内）重叠 0 篇，准确性靠 2 篇
阳性对照交叉核对。

## 主源：Wikidata SPARQL（P356 DOI），收录 0/40、标记 0/40，未过门

方法：一条 SPARQL 批量查询（WDQS 公开端点、诚实 User-Agent），
`VALUES ?doi` 同时放入样本+对照 42 篇 DOI 的大写与小写两种
形态（Wikidata 的 DOI 属性 P356 以大写存储为主），匹配
`?item wdt:P356 ?doi`；另同批放入 1 篇方法正对照 DOI
（先以 `?item wdt:P356 ?doi LIMIT 5` 取到的一条现存 P356
记录 `10.1093/ANB/9780198606697.ARTICLE.0401011`，条目
Q103883147），证明 VALUES+P356 检索路线本身可用。字段模式
另查两条 SPARQL：英文标签含 `correspond` 的全部属性，以及
英文标签/别名含 `corresponding author` 或 `contact author`
的属性。

结果：

- 方法正对照精确命中 **1/1**（Q103883147），检索路线有效；
  样本精确收录 **0/40（0%）**，阳性对照 **0/2**，显式通讯
  标记 **0/40**。即本库 IEEE/ACM/VDE 主体的论文在 Wikidata
  基本无条目，覆盖率构造性不足。
- 字段模式：英文标签含 `correspond` 的属性共 6 个，均为
  无关项（uncertainty corresponds to、corresponding template、
  Edvard Munch's correspondence person ID、corresponding HTML
  autocomplete attribute、Correspondence from the Early Romantic
  Period Work ID、Darwin Correspondence ID）；标签/别名含
  `corresponding author`/`contact author` 的属性 **0** 个。
  即现行 Wikidata 属性体系里没有通讯作者角色属性可取
  （此结论限英文标签/别名检索面；但样本收录 0/40 已独立
  否决该源对本库的可用性）。

准确性：阳性对照 2 篇均无条目，标记召回 **0/2**，无阳性
预测、精确率无定义。

结论：Wikidata 对本库样本收录 0%、且无通讯作者属性，
未过门，该源关闭（除非未来其新增通讯作者属性且对 IEEE
类论文的收录大幅提升再议）。

## 补验源：ORCID Public API，记录命中 31/40、标记 0/40，未过门

方法：逐篇顺序低频请求（间隔 1.5 秒）公开 API 检索
`pub.orcid.org/v3.0/search/?q=digital-object-ids:"<doi>"`
（免 key、免登录；`doi:` 字段不存在、返回 500，已改用官方
`digital-object-ids` 字段），样本 40 篇 + 对照 2 篇全跑。
对全部命中 DOI（样本 31 篇 + 对照 1 篇 = 32 篇），各取
检索返回的第一个 ORCID 记录，抓其 `/works` 列表定位 DOI
精确一致的 work，再抓 work 详情，扫描 contributors 的
`contributor-role`/`contributor-sequence` 与全文
`correspond` 字符串；`contributor-email` 仅作诊断计数，
不作判据。范围说明：每篇只深查 1 份 ORCID 副本的详情，
其余副本未逐份抓（字段模式相同，结论按此口径表述）。

结果：

- 记录命中（至少 1 个 ORCID 记录声明该 DOI）样本
  **31/40（77.5%）**，每篇命中记录数分布：0 个 9 篇、
  1 个 3 篇、2 个 9 篇、3 个 9 篇、4 个 5 篇、5 个 4 篇、
  7 个 1 篇，合计 95 条记录声明；阳性对照命中 1/2
  （CICC 2026 对照命中 2 条，IMS 2025 对照 0 条）。
  收录面不低，但检索响应只返回 ORCID iD 列表，本身
  不含任何作者角色信息。
- 深查 32 篇 work 详情（DOI 精确一致 32/32），共
  185 位 contributor：`contributor-role` 为 `author`
  174 位、为空 11 位，**无任何通讯类角色值**；
  `contributor-sequence` 为空 182 位、`additional` 2 位、
  `first` 1 位；全文 `correspond` 字符串 0/32；
  `contributor-email` 非空 0/185（邮箱路线亦无数据，
  且按判据本就不作证据）。显式通讯标记覆盖 **0/40**。

准确性：阳性对照 CICC 2026 一篇的详情中，真值通讯作者
Libo Qian 在 8 位 contributor 之列，角色仅 `author`，
与他人无任何区分标记；另一对照无 ORCID 记录。标记
召回 **0/2**，无阳性预测、精确率无定义。

结论：ORCID Public API 对本库记录命中 77.5%，但 work
详情的贡献者角色只有 `author`/空、无通讯作者指定，
未过门，不批量，该源关闭（除非 ORCID 未来在公开 API
新增通讯作者角色字段再议；其作者-ORCID 对应关系本身
不构成本任务的通讯证据）。

## 请求账目

- Wikidata：探针 3（属性标签查询、外部正对照 DOI 查询
  0 命中、现存 P356 记录取样）+ 正式批量查询 1 +
  属性别名查询 1，合计 5，全 HTTP 200。
- ORCID：探针 2（`doi:` 字段 500 一次、改
  `digital-object-ids` 后 200 一次）+ 正式检索 42 +
  works 列表 32 + work 详情 32，合计 108；除探针
  500 外全 HTTP 200，未触发 403/429。
- 原始响应与逐篇结果存私有工作目录（未入仓；公开文档
  不含 ORCID iD、邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/8,875（1.7%，出版方脚注提取，见
  STATE.md），80% 判据需 ≥7,100 篇，差约 78.3 个
  百分点、约 6,948 篇。
- 本轮 Wikidata（收录 0/40、无通讯属性）与 ORCID
  （命中 31/40、标记 0/40）均未补齐缺口，两源关闭。
  后续靠 CORE 配额恢复后查、Dimensions 获批后 200 DOI
  样本验证、逐篇脚注核实，不降判据、不拿首/末位或
  邮箱冒充。

## Magpie 说明

选源线索来自 Magpie main 组建议（Wikidata SPARQL 与
ORCID Public API 优先，模型线索、非证据）；抽样、字段
解析与计数为确定性对照，本分项未再派模型做判断，
结论由上述实测数字直接得出。Magpie 该次建议的实际
模型/token 由主聊账目记录，本分项不重复计。
