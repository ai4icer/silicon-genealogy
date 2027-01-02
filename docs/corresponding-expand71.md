# 通讯作者替代来源验证 Expand71

日期：2027-01-02。基线 HEAD `2fe499d`（Expand70）。本批
两源 Zenodo 与 figshare 均未过门（收录 0/40、标记 0/40、
真值召回 0/2）；不写 corresponding 批次表、不改主表/
graph/site/README/STATE，未 build、未 commit、未 push。
判据不降，不以首位/末位作者、邮箱或 ContactPerson 类
角色冒充通讯作者，只认显式 corresponding 标记字段或
原文；不登录、不付费、不绕付费墙/反爬挑战。403/429
硬停不绕：本批 ScienceOpen 探针触发 403 一次后硬停，
正式两源未触发 403/429。

选源说明：已验未过门源不重复（OpenAlex、Crossref、
Semantic Scholar、Europe PMC、出版方落地页、PubMed、
DOAJ、CiNii、arXiv、CORE、TechRxiv、DataCite、INSPIRE、
HAL、fatcat、OpenAIRE、BASE、Scilit、Unpaywall 标记、
Wikidata、ORCID、OSF、engrXiv、OSTI、J-STAGE、NDL、
Internet Archive、OpenCitations、zbMATH、OA PDF 脚注、
KoreaScience，及私人库脚注已入图 152 篇；Unpaywall
标记 57.1% 不批量；Dimensions 申请待提交未碰）。
本轮先重试探针不可达未关闭的两源：dblp 公开 API
1 次仍为连接被远端断开、无响应；ScienceOpen 首页
1 次返回 403，按硬停规则不再请求该站。两者仍不据此
关闭。随后选两个此前未正式样本验证的公开源正式跑批：
Zenodo（CERN 运营的开放仓储，收录数据集/预印本/期刊
文章存档版，公开 REST API 免 key，记录 metadata 含
creators/contributors，contributors 在 DataCite 模式下
带 contributorType 角色，理论上可能出现显式通讯角色；
注 ContactPerson 不等于通讯作者，本批不作证据）与
figshare（机构仓储平台，defined_type 含 journal
contribution/thesis 等，公开 API 免 key，记录含
authors 与机构自定义 custom_fields，理论上可能携带
通讯作者字段或作者角色）。

样本（两源共用）：自基线 HEAD 的 `data/graph.json`
论文 9,261 篇、DOI 非空且唯一 9,158 篇中，排除脚注
真值对照 2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(71)` 抽 40 篇（DOI 前缀 10.1109 共 39
篇、10.1145 共 1 篇；年份 2007–2026；JSSC 7、ISSCC 5、
A-SSCC/TCAS-I 各 3、TAP/EDL/VLSI/DAC/TCAD/CICC 各 2，
其余 8 个 venue 各 1），另加脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026
与 IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis），合计 42 篇。样本 40 篇与脚注
真值表（154 行，其中 152 篇在 graph 内）重叠 0 篇，
真值已知共 2 篇（即阳性对照）。逐篇顺序低频请求
（间隔 ≥1.2 秒，诚实 User-Agent），403/429 硬停不绕。

## 主源：Zenodo 公开 API，收录 0/40、标记 0/40，未过门

方法：先以 DOI 精确检索
（`zenodo.org/api/records?q=doi:"<DOI>"&size=5`，免
key、免登录），返回记录 DOI 归一后与样本 DOI 精确
一致才认命中；无命中再以清洗后完整标题短语检索
（`q="<标题>"`，去 LaTeX/HTML 标记），返回标题 token
重合 ≥90% 才认命中（仓储存档版 DOI 与出版版不同，
故标题路线为收录的必要补充）。命中者核 metadata 的
creators/contributors 角色与 correspond 字样。方法
正对照：关键词检索返回 total 602，证明检索路线可用；
以探针记录的已知 Zenodo DOI 回查，total 1 且 DOI
精确一致。字段模式探针：该记录 metadata 键为
access_right/creators/description/doi/journal/keywords/
license/publication_date/relations/resource_type/title，
creators 仅 name/affiliation/orcid、无角色字段，
contributors 为空，无 corresponding 键。

结果：样本 DOI 检索 total 全为 0（40/40），标题短语
检索 total 亦全为 0（40/40），精确收录 **0/40（0%，
Wilson 95% 区间上限约 8.8%）**；阳性对照 DOI 与标题
检索亦均 total 0，收录 **0/2**。无记录可核，显式
通讯标记 **0/40**，全 HTTP 200。即本库 IEEE/ACM
主体论文未以出版版 DOI 或同题存档版进入 Zenodo
收录，覆盖上限构造性不足。

准确性：真值已知 2 篇均无记录，标记召回 **0/2**，
无阳性预测、精确率无定义。

结论：Zenodo 对本库样本收录 0%、无通讯标记可取，
未过门，不批量，该源关闭（除非未来其 metadata 新增
显式通讯作者字段且收录范围大幅扩展至 IEEE/ACM
主体再议）。

## 补验源：figshare 公开 API，收录 0/40、标记 0/40，未过门

方法：先以 DOI 作 `search_for` 检索
（`api.figshare.com/v2/articles/search`，POST JSON，
免 key、免登录，page_size 5），返回记录 doi/
resource_doi 精确一致或标题 token 重合 ≥90% 才认
命中；无命中再以清洗后完整标题检索，同判据。命中
者抓 `api.figshare.com/v2/articles/<id>` 详情核
authors/custom_fields 与 correspond 字样。方法正
对照：关键词检索返回记录；以探针记录的完整标题
检索精确返回该记录 1 条。字段模式探针：该记录详情
含 authors/categories/citation/custom_fields/
defined_type/resource_doi 等键，authors 对象仅
id/full_name/first_name/last_name/is_active/url_name/
orcid_id、无角色字段，整条记录 JSON 无 correspond
字样。

结果：样本 DOI 检索 0 命中 40/40；标题检索 32 篇
0 命中、8 篇返回各 5 条候选（共 40 条），候选标题
token 重合最高仅 0.308，均为无关记录，无一达 90%
判据，精确收录 **0/40（0%，Wilson 95% 区间上限约
8.8%）**；阳性对照同法收录 **0/2**。无命中记录可抓
详情，显式通讯标记 **0/40**，全 HTTP 200。即本库
IEEE/ACM 主体论文未进入 figshare 机构仓收录范围。

准确性：真值已知 2 篇均无记录，标记召回 **0/2**，
无阳性预测、精确率无定义。

结论：figshare 对本库样本收录 0%、作者字段模式无
通讯角色，未过门，不批量，该源关闭（除非未来其
API 新增显式通讯作者字段且收录大幅扩展再议）。

## 请求账目

- 探针重试：dblp 公开 API 1 次连接被断开无响应；
  ScienceOpen 首页 1 次 403 硬停、未重试未绕行。
- Zenodo：探针 2 次（关键词检索、已知 DOI 回查，
  全 200）+ 正式跑批 84 次（42 篇 × DOI/标题两查，
  全 200），合计 86 次。
- figshare：探针 3 次（关键词检索、已知标题检索、
  记录详情，全 200）+ 正式跑批 84 次（42 篇 ×
  DOI/标题两查，全 200），合计 87 次。
- 总计 175 次尝试、174 次有 HTTP 响应（dblp 1 次
  无响应；403 一次为 ScienceOpen 探针，429 未触发）。
  原始逐篇响应与样本存私有工作目录（未入仓；公开
  文档不含 ORCID iD、邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,261（1.6%，出版方脚注提取，
  基线 HEAD 口径），80% 判据需 ≥7,409 篇，差约
  78.4 个百分点、约 7,257 篇。
- 本轮 Zenodo 与 figshare（均收录 0/40）未补齐
  缺口，两源关闭。后续靠 CORE 配额恢复后查、
  Dimensions 获批后 200 DOI 样本验证、逐篇脚注
  核实，以及 dblp/ScienceOpen 等探针不可达候选在
  可达时再验；另可评估官方 API 路线（如 IEEE
  Xplore API 需注册 key，须维护者决定）与显式带
  通讯字段的预印本源（如 Research Square、SSRN、
  bioRxiv API 的 corresponding_author 字段，均未
  验、预期收录低）。不降判据、不拿首/末位或邮箱
  冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于未验公开源范围，
抽样、API 查询、标题重合判定与计数均为确定性
对照，无模型判断空间，派模型只会增加往返成本。
结论由上述实测数字直接得出。
