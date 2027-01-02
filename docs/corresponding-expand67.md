# 通讯作者替代来源验证 Expand67

日期：2027-01-02。基线 HEAD `36bc33a`。本批两源均未过门，
不写 corresponding 批次表、不改主表/graph/site/README/STATE，
未 build、未 commit、未 push。判据不降，不以首位/末位作者
冒充通讯作者，不以邮箱或账号权限推断通讯作者，不登录、
不付费、不绕反爬挑战；403/429 硬停不绕（本批未触发）。

选源说明：已验未过门源不重复（OpenAlex、Crossref、Semantic
Scholar、Europe PMC、出版方落地页、PubMed、DOAJ、CiNii、
arXiv、CORE、TechRxiv、DataCite、INSPIRE-HEP、HAL、fatcat、
OpenAIRE、BASE、Scilit、Unpaywall、Wikidata、ORCID、OSF
Preprints、engrXiv、私人库脚注；Lens/Scopus/Web of
Science/X-MOL/AMiner/OUCI/CiteSeerX、DBLP、OpenCitations、
zbMATH、Preprints.org、ResearchGate、Mendeley、Engineering
Village、NASA ADS 已于既往轮次探针判定不可用或记录，本批
均未重跑）。本批选两个此前未正式样本验证的公开源：
OSTI.GOV（美国能源部研究成果仓，汇聚 DOE 资助的期刊论文
与报告，含工程类记录，公开 API 免 key、支持按 DOI 精确
查询）与 J-STAGE（日本科学技术振兴机构 JST 的学会期刊
平台，含 IEICE 等电子工程刊，Expand61 仅记录其为 CiNii
上游、未对 J-STAGE 本身做样本验证；其 WebAPI 免 key、
文章页模板含 Corresponding author 弹窗组件）。

样本（两源共用）：自 `data/graph.json` 论文 8,962 篇、DOI
非空且唯一 8,859 篇中，排除脚注真值对照 2 篇后，对排序后
的唯一 DOI 列表以固定种子 `random.Random(67)` 抽 40 篇
（DOI 前缀 10.1109 共 38 篇、10.23919 与 10.1145 各 1 篇；
年份 2013–2026；ISSCC/JSSC/TCAS-II 各 4、CICC/A-SSCC/
TMTT 各 3、ISCAS/TED/TVLSI/TCAS-I 各 2，其余 11 个 venue
各 1），另加脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026 与
IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis），合计 42 篇。样本 40 篇与脚注真值表
（154 行，其中 152 篇在 graph 内）重叠 0 篇，准确性靠
2 篇阳性对照交叉核对。样本中 1 篇标题含 LaTeX/HTML
标记，检索前已清洗（去标记、展开数学段），清洗口径对
样本与返回标题一致。逐篇顺序低频请求（间隔 1.5 秒，
诚实 User-Agent），403/429 硬停不绕。

## 主源：OSTI.GOV API v1，收录 0/40、标记 0/40，未过门

方法：`www.osti.gov/api/v1/records?doi=<DOI>&rows=5`
（免 key、免登录，官方文档列明 `doi` 查询参数），样本
40 篇 + 对照 2 篇全跑，返回记录 DOI 归一后与样本 DOI
精确一致才认命中，命中者再抓 `www.osti.gov/biblio/<id>`
页核 corresponding author 标记。字段模式另以探针核查：
记录列表 2 条的键集为 authors/contract_number/
country_publication/description/doi/entry_date/identifier/
language/links/osti_id/product_type/publication_date/
research_orgs/sponsor_orgs/subjects/title 等，`authors`
为字符串列表（姓名 + 单位 + ORCID 拼接），无 correspond
类键；已知 DOI 回查探针精确返回 1 条（方法正对照，证明
DOI 查询路线可用）；1 条记录的 biblio 页无 corresponding
字样。

结果：样本返回记录 **0/40**、精确命中 **0/40（0%）**，
阳性对照 **0/2**，显式通讯标记 **0/40**，全 HTTP 200。
即本库 IEEE/VDE/ACM 主体的论文未被 DOE 成果仓收录
（样本无 DOE 资助记录），覆盖率构造性不足；且即便命中，
其记录字段模式也没有通讯作者角色可取（此结论限探针
2 条记录的字段模式核查面与官方文档字段表，但样本收录
0/40 已独立否决该源对本库的可用性）。

准确性：阳性对照 2 篇均无记录，标记召回 **0/2**，无阳性
预测、精确率无定义。

结论：OSTI.GOV 对本库样本收录 0%、且记录字段无通讯
角色，未过门，该源关闭（除非未来 OSTI 在公开 API 新增
通讯作者字段且收录范围大幅扩展再议）。

## 补验源：J-STAGE WebAPI（service=3），收录 0/40、标记 0/40，未过门

方法：J-STAGE WebAPI 无按出版方 DOI 精确检索参数，故以
清洗后完整标题作 `article` 参数检索
（`api.jstage.jst.go.jp/searchapi/do?service=3&article=
<标题>&count=5&lang=en`，免 key、免登录），返回条目
DOI 精确一致或标题 token 序列精确一致（或集合重合
≥90%）才认命中，命中者再抓文章页核 corresponding
author 指定。方法正对照：已知 J-STAGE 文章完整标题
检索 status 0、totalResults 1、精确命中；13 词长标题
精确检索同样 status 0、totalResults 1，证明长标题查询
本身可用；无意义标题返回 status `ERR_001` + 空条目，
与样本零结果响应同形，确认 `ERR_001` 为无命中而非
查询失效。字段模式另以探针核查：关键词检索返回的
XML 条目含 article_title/author/cdjournal/material_title/
ISSN/卷期页/pubyear/prism:doi 等，无 correspond 字段；
3 篇已知文章页（IEICE Trans. Fundamentals 2008、
IEICE Trans. Electronics 2023、IEEJ 期刊 2026）均含
Corresponding author 弹窗模板，但逐作者的
`corrAuthPopupClick(...)` 调用在 HTML 中只有函数定义、
无带实参的指定调用，即这 3 篇页面未给出通讯作者指定
（弹窗为通用模板组件，不作标记证据）。

结果：样本命中 **0/40（0%）**（全 `ERR_001` 空条目），
阳性对照 **0/2**，显式通讯标记 **0/40**，全 HTTP 200。
与 CiNii 收录 4/40、标记 0/40（Expand61）的既往结论
方向一致：日本学会期刊平台对本库 IEEE 主体论文无同题
版本，且 J-STAGE 的 API 元数据与所查文章页亦无可取的
通讯作者指定。

准确性：阳性对照 2 篇均无记录，标记召回 **0/2**，无阳性
预测、精确率无定义。

结论：J-STAGE 对本库样本收录 0%、API 与文章页无通讯
标记可取，未过门，不批量，该源关闭（除非未来其 API
新增通讯作者字段且收录大幅扩展再议）。

## 请求账目

- OSTI.GOV：探针 3（记录列表、已知 DOI 回查、biblio 页，
  全 200）+ 正式跑批 42（全 200），合计 45。
- J-STAGE：探针 11（关键词检索 1、已知文章页 3 篇共
  5 次抓取、2023 年后检索 1、样本标题复核 1、长标题
  精确检索验证 3，全 200；另正式跑批首跑 1 次连接被
  远端关闭、无响应，修复重试后重跑）+ 正式跑批 43
  （方法正对照 1 + 样本/对照 42，全 200），合计 54
  次有响应请求。
- 总计 99 次有响应请求。原始逐篇结果与样本存私有工作
  目录（未入仓；公开文档不含 ORCID iD、邮箱等个人
  标识）。

## 距 80% 判据的差距

- 当前带标记 152/8,962（1.7%，出版方脚注提取，graph
  抽样时点口径），80% 判据需 ≥7,170 篇，差约 78.3 个
  百分点、约 7,018 篇。
- 本轮 OSTI.GOV（收录 0/40、无通讯字段）与 J-STAGE
  （收录 0/40、无通讯标记）均未补齐缺口，两源关闭。
  后续靠 CORE 配额恢复后查、Dimensions 获批后 200 DOI
  样本验证、逐篇脚注核实，不降判据、不拿首/末位或邮箱
  冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于任务给定的未验公开源
范围，抽样、字段解析与计数为确定性 API/页面对照，无
模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
