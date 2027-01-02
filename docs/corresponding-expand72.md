# 通讯作者替代来源验证 Expand72

日期：2027-01-02。基线 HEAD `dca896b`（Expand71）。本批
两源 bioRxiv 与 medRxiv 均未过门（收录 0/40、标记
0/40、真值召回 0/2）；不写 corresponding 批次表、不改
主表/graph/site/README/STATE，未 build、未 commit、
未 push。判据不降，不以首位/末位作者、邮箱或
ContactPerson 类角色冒充通讯作者，只认显式
corresponding 标记字段或原文；不登录、不付费、不绕
付费墙/反爬挑战。403/429 硬停不绕：本批 ScienceOpen
与 SSRN 探针各触发 403 一次后硬停，正式两源未触发
403/429。

选源说明：已验未过门源不重复（OpenAlex、Crossref、
Semantic Scholar、Europe PMC、出版方落地页、PubMed、
DOAJ、CiNii、arXiv、CORE、TechRxiv、DataCite、INSPIRE、
HAL、fatcat、OpenAIRE、BASE、Scilit、Unpaywall 标记、
Wikidata、ORCID、OSF、engrXiv、OSTI、J-STAGE、NDL、
Internet Archive、OpenCitations、zbMATH、OA PDF 脚注、
KoreaScience、Zenodo、figshare，及私人库脚注已入图
152 篇；Unpaywall 标记 57.1% 不批量；Dimensions 申请
待提交未碰）。本轮先重试探针不可达未关闭的两源：
dblp 公开 API 1 次返回 HTTP 503（无可用服务器），
ScienceOpen 首页 1 次返回 403，按硬停规则不再请求
该站。两者仍不据此关闭。另探四个候选：Research
Square 站内搜索 1 次返回 404（与 Expand61 探针一致，
无可用公开检索入口）；ChemRxiv 与 Authorea 各 1 次
连接被远端断开、无 HTTP 响应；SSRN 检索 1 次返回
403，硬停未绕。四者均未进入正式跑批、不据此关闭。
随后选两个此前未正式样本验证的公开源正式跑批：
bioRxiv 与 medRxiv（Expand71 文末建议的显式带通讯
字段预印本源；两站同属 Cold Spring Harbor Laboratory
的公开 API 家族、收录范围分别为生命科学与健康科学，
为两个独立收录集；其 `pubs` 接口按已发表 DOI 回查
预印本—出版版映射，记录含显式字段
`preprint_author_corresponding` 与
`preprint_author_corresponding_institution`，是预印本
原文标注的通讯作者，非首/末位推断；预期本库
IEEE 主体收录低，仍按样本口径实测）。

样本（两源共用）：自基线 HEAD 的 `data/graph.json`
论文 9,323 篇、DOI 非空且唯一 9,220 篇中，排除脚注
真值对照 2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(72)` 抽 40 篇（DOI 前缀 10.1109 共 39
篇、10.23919 共 1 篇；年份 2009–2026；JSSC 7、
TCAD/TCAS-I 各 4、RFIC 3、ESSCIRC/ISSCC/TMTT/
A-SSCC/TVLSI/TCAS-II 各 2，其余 10 个 venue 各 1），
另加脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026
与 IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis），合计 42 篇。样本 40 篇与脚注
真值表（154 行，其中 152 篇在 graph 内）重叠 0 篇，
真值已知共 2 篇（即阳性对照）。逐篇顺序低频请求
（间隔 ≥1.3 秒，诚实 User-Agent），403/429 硬停不绕。

## 主源：bioRxiv 公开 API，收录 0/40、标记 0/40，未过门

方法：以已发表 DOI 精确回查
（`api.biorxiv.org/pubs/biorxiv/<DOI>`，免 key、免
登录），返回 collection 非空且 `published_doi` 归一后
与样本 DOI 精确一致才认命中；命中者核
`preprint_author_corresponding` 显式字段。该 API 无
标题检索接口，DOI 回查是其为已发表论文设计的
映射路线；未与出版版 DOI 建立映射的预印本即便
存在也无法据此挂到本库论文，不计收录。方法正
对照：日期区间检索（2024-01-01 至 2024-01-03）
返回 total 125、首条记录字段含
`preprint_author_corresponding` 非空；以该记录的
已发表 DOI 回查，返回 1 条且 DOI 精确一致、
通讯字段非空，证明检索路线与字段可用。

结果：样本 40 篇 collection 全为空，精确收录
**0/40（0%，Wilson 95% 区间上限约 8.8%）**；阳性
对照 2 篇同法收录 **0/2**。无记录可核，显式通讯
标记 **0/40**，全 HTTP 200。即本库 IEEE/VDE 主体
论文无一以已发表 DOI 映射到 bioRxiv 预印本，
覆盖上限构造性不足。

准确性：真值已知 2 篇均无记录，标记召回 **0/2**，
无阳性预测、精确率无定义。

结论：bioRxiv 对本库样本收录 0%、无通讯标记可取，
未过门，不批量，该源关闭（除非未来其收录范围
大幅扩展至 IEEE 主体再议；字段本身显式合格，
问题只在收录）。

## 补验源：medRxiv 公开 API，收录 0/40、标记 0/40，未过门

方法：同主源，以已发表 DOI 精确回查
（`api.biorxiv.org/pubs/medrxiv/<DOI>`），判据相同。
方法正对照：日期区间检索（2024-01-01 至
2024-01-03）返回 total 29、首条记录
`preprint_author_corresponding` 非空；以其已发表
DOI 回查返回 1 条且 DOI 精确一致、通讯字段非空。

结果：样本 40 篇 collection 全为空，精确收录
**0/40（0%，Wilson 95% 区间上限约 8.8%）**；阳性
对照收录 **0/2**，显式通讯标记 **0/40**，全
HTTP 200。即本库论文（含样本中 TBME 等生物医学
工程篇目）亦未映射到 medRxiv 预印本。

准确性：真值已知 2 篇均无记录，标记召回 **0/2**，
无阳性预测、精确率无定义。

结论：medRxiv 对本库样本收录 0%，未过门，不批量，
该源关闭（同 bioRxiv，字段显式合格、收录构造性
不足）。

## 请求账目

- 探针重试：dblp 公开 API 1 次 503；ScienceOpen
  首页 1 次 403 硬停、未重试未绕行。
- 候选探针：Research Square 搜索 1 次 404；
  ChemRxiv、Authorea 各 1 次连接被断开无响应；
  SSRN 检索 1 次 403 硬停、未重试未绕行。
- bioRxiv：探针 2 次（区间检索、已知 DOI 回查，
  全 200）+ 正式跑批 42 次（全 200），合计 44 次。
- medRxiv：探针 2 次（区间检索、已知 DOI 回查，
  全 200）+ 正式跑批 42 次（全 200），合计 44 次。
- 总计 94 次尝试、92 次有 HTTP 响应（ChemRxiv 与
  Authorea 各 1 次无响应；403 共两次为 ScienceOpen
  与 SSRN 探针，429 未触发）。原始逐篇响应与样本
  存私有工作目录（未入仓；公开文档不含 ORCID iD、
  邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,323（1.6%，出版方脚注提取，
  基线 HEAD 口径），80% 判据需 ≥7,459 篇，差约
  78.4 个百分点、约 7,307 篇。
- 本轮 bioRxiv 与 medRxiv（均收录 0/40）未补齐
  缺口，两源关闭；Expand71 建议的显式通讯字段
  预印本源至此只剩 Research Square/SSRN 探针层
  不可达未关闭。后续靠 CORE 配额恢复后查、
  Dimensions 获批后 200 DOI 样本验证、逐篇脚注
  核实，以及 dblp/ScienceOpen/Research Square/
  SSRN/ChemRxiv/Authorea 等探针不可达候选在可达
  时再验；另可评估官方 API 路线（如 IEEE Xplore
  API 需注册 key，须维护者决定）。不降判据、不拿
  首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于未验公开源范围，
抽样、API 查询与计数均为确定性对照，无模型判断
空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
