# 通讯作者替代来源验证 Expand68

日期：2027-01-02。基线 HEAD `6704f4a`。本批两源均未过门，
不写 corresponding 批次表、不改主表/graph/site/README/STATE，
未 build、未 commit、未 push。判据不降，不以首位/末位作者
冒充通讯作者，不以邮箱或账号权限推断通讯作者，不登录、
不付费、不绕反爬挑战；429 硬停不绕（本批 NDL 触发，见下）。

选源说明：已验未过门源不重复（OpenAlex、Crossref、Semantic
Scholar、Europe PMC、出版方落地页、PubMed、DOAJ、CiNii、
arXiv、CORE、TechRxiv、DataCite、INSPIRE-HEP、HAL、fatcat、
OpenAIRE、BASE、Scilit、Unpaywall、Wikidata、ORCID、OSF
Preprints、engrXiv、OSTI.GOV、J-STAGE、私人库脚注）。
本批选两个此前未正式样本验证的公开源：NDL Search
（日本国立国会图书馆检索，汇聚日本国内出版物与机构仓储
记录，SRU 接口免 key）与 Internet Archive AdvancedSearch
（archive.org 本体条目检索，与 Expand54 已验的
scholar.archive.org/fatcat 学术目录为不同索引，公开 API
免 key）。探针阶段另试 AMiner（公开 API 路径 301 重定向
至前端 SPA 页面、无免 key JSON 接口返回）、KoreaScience
与 ScienceOpen（连接无响应）、SciELO ArticleMeta（所试
路径 404），均不可达或无可用公开接口，按探针先行原则
换源，未长时间重试，未对这四者做正式样本。

样本（两源共用）：自基线 HEAD 的 `data/graph.json` 论文
9,006 篇、DOI 非空且唯一 8,903 篇中，排除脚注真值对照
2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(68)` 抽 40 篇（DOI 前缀 10.1109 共 37 篇、
10.23919 共 3 篇；年份 2006–2026；ISCAS 5、JSSC/TCAS-I
各 4、ISSCC 3、VLSI/TED/TPEL/CICC/A-SSCC/DATE 各 2，
其余 11 个 venue 各 1），另加脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026 与
IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis，与 Expand67 同组对照以便跨源比较），
合计 42 篇。样本 40 篇与脚注真值表（154 行，其中 152 篇
在 graph 内）重叠 0 篇，准确性靠 2 篇阳性对照交叉核对。
检索前清洗标题（去 HTML/LaTeX 标记），清洗口径对样本与
返回标题一致；返回标题 token 序列精确一致或集合重合
≥90% 才认命中。逐篇顺序低频请求（间隔 1.2 秒，诚实
User-Agent），403/429 硬停不绕。抽样时仓库有并行合并
改动，故样本取自 HEAD 快照而非工作区文件。

## 主源：NDL Search SRU，收录 2/27（有效样本）、标记 0，未过门

方法：NDL 无按 DOI 精确检索的 CQL 索引（探针
`doi="..."` 返回 illegal query syntax 诊断），故以清洗后
完整标题作 `title="..."` 检索
（`ndlsearch.ndl.go.jp/api/sru?operation=searchRetrieve&
version=1.2&query=...&maximumRecords=5`，免 key、免登录）。
方法正对照：`title="phase-locked loop"` 检索返回
numberOfRecords 1044，证明标题检索路线可用；其
`recordSchema=dcndl` 返回的完整记录字段为
title/creator（foaf:name 姓名列表）/publisher/seriesTitle/
subject/刊名卷期页等，无 correspond 类字段，即作者只有
姓名罗列、无通讯角色可取。正式跑批用默认 schema，返回
记录仅含 dc:title；无命中时返回 SRU 诊断
`Record does not exist`（HTTP 200），与有命中响应同形
可辨，计为有效零结果而非查询失效。

结果：正式跑批在第 29 篇样本（索引 28）触发 HTTP 429，
按硬停规则立即停该源、不重试不绕，剩余 11 篇样本与
2 篇阳性对照未跑；另 1 篇读超时无响应。故有效样本
27 篇（HTTP 200），其中精确命中 **2/27（7.4%）**
（TPEL 2022 与 ESSCIRC 2006 各 1 篇，后者返回 2 条
标题变体记录），其余 25 篇为零结果诊断。命中记录
（默认 schema）只有标题、无作者字段，更无通讯标记；
结合探针完整记录的字段模式（creator 仅姓名），显式
通讯标记 **0/27**。阳性对照因 429 硬停未跑（0/2 已跑，
召回无定义），此为本批 NDL 的覆盖缺口，如实记录、
不以重试补齐。

准确性：无阳性预测，精确率无定义；对照未跑，召回
无定义。收录率 7.4%（有效样本口径）本身已远低于批量
补采所需，且记录模式无通讯角色。

结论：NDL Search 对本库有效样本收录 7.4%、记录无通讯
作者字段，未过门，不批量，该源关闭（除非未来其 SRU
新增通讯作者字段且收录范围大幅扩展再议；429 亦表明其
接口不适合逐篇批量节奏）。

## 补验源：Internet Archive AdvancedSearch，收录 0/40、标记 0/40，未过门

方法：以清洗后完整标题作精确短语检索
（`archive.org/advancedsearch.php?q=title:("...")&
fl[]=identifier,title,creator,date&rows=5&output=json`，
免 key、免登录）。方法正对照：已知 IA 条目标题短语
检索 numFound 4 且精确命中，证明标题短语路线可用；
已知条目 `/metadata/<id>` 字段键集为
creator/title/date/subject/collection/language 等，
无 correspond 类键（creator 为姓名/机构字符串）；
DOI 短语检索探针返回后端错误，故不以 DOI 作查询键，
改用标题短语（与 NDL 同口径）。

结果：样本命中 **0/40（0%）**（全 HTTP 200、numFound
全 0），阳性对照 **0/2**，显式通讯标记 **0/40**。
即本库 IEEE/VDE 主体论文未以同题条目进入 archive.org
本体索引（其学术论文覆盖在 fatcat 目录一侧，
Expand54 已验未过门）；且即便命中，条目元数据模式
也没有通讯作者角色可取。

准确性：阳性对照 2 篇均无记录，标记召回 **0/2**，
无阳性预测、精确率无定义。

结论：Internet Archive AdvancedSearch 对本库样本收录
0%、元数据无通讯标记，未过门，不批量，该源关闭
（除非未来其条目元数据新增通讯作者字段且收录大幅
扩展再议）。

## 请求账目

- 探针：选源探针 7 次尝试（NDL OpenSearch 503、AMiner
  301 后重定向至 SPA 200、NDL SRU 标题 200、IA 标题
  200、SciELO 404、KoreaScience 与 ScienceOpen 无响应）
  + NDL 方法探针 2（标题完整记录、DOI 索引诊断，全
  200）+ IA 方法探针 3（已知标题、DOI 短语后端错误、
  条目元数据，全 200），有响应 12 次（含 AMiner 重定向
  两跳）。
- NDL 正式跑批：29 次尝试（27 次 200、1 次读超时无
  响应、1 次 429 后硬停），剩余 13 篇未跑。
- IA 正式跑批：42 次（全 200）。
- 总计 82 次有响应请求、3 次无响应尝试。原始逐篇
  响应与样本存私有工作目录（未入仓；公开文档不含
  ORCID iD、邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,006（1.7%，出版方脚注提取，基线
  HEAD 口径），80% 判据需 ≥7,205 篇，差约 78.3 个
  百分点、约 7,053 篇。
- 本轮 NDL Search（有效样本收录 2/27、无通讯字段、
  429 硬停）与 Internet Archive AdvancedSearch
  （收录 0/40、无通讯标记）均未补齐缺口，两源关闭。
  后续靠 CORE 配额恢复后查、Dimensions 获批后 200 DOI
  样本验证、逐篇脚注核实，不降判据、不拿首/末位或邮箱
  冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于任务给定的未验公开源
范围，抽样、字段解析与计数为确定性 API 对照，无模型
判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
