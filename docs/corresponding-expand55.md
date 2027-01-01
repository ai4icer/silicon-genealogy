# 通讯作者替代来源验证 Expand55

日期：2027-01-02。基线 HEAD 848d981。本批只写本文，不写
`data/corresponding_expand55.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0、
Crossref TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文
pmcid 1/40、Semantic Scholar 无字段、OpenCitations 0、
OpenAIRE 元数据 0/40 与全文实例上限 4/40、CORE 探针未作主源、
fatcat 元数据 0/40 与存档全文 0/40、BASE API 需 IP 注册被拒、
出版方脚注已入图 152 篇）。Dimensions 申请待提交，本批未碰。

## 选源与字段核查

候选评估：DataCite 是另一 DOI 注册机构，本库 IEEE DOI 由
Crossref 注册、不会在其目录中；DOAJ 只收录 OA 期刊，本库
以 IEEE 期刊/会议为主；arXiv 元数据只有作者姓名与自由文本
comment、无通讯标记，且本库顶会顶刊预印本存入率低；
OpenAlex `locations` 的 OA 全文路线与已验的 Unpaywall OA、
OpenAIRE 实例路线高度重叠，探针 1 篇脚注真值论文为 closed、
`locations` 1 条且 `pdf_url` 为空、作者 `contributor_roles`
全为空，未选为主源；出版社 DOI 落地页结构化元数据此前
Crossref TDM/link 与 IEEE 直链探针已显示可达性差。

本批主源：**HAL（法国开放存档，`api.archives-ouvertes.fr`）**。
理由：HAL 是独立于已验来源的机构存档，免 key、支持按
`doiId_s` 精确查 DOI，且存入记录带 `fileMain_s` 全文 PDF
直链，理论上可走「存档全文首页脚注提取通讯作者」路线
（与 Expand49 出版方脚注同口径，只记姓名事实）。

字段核查（先于抽样）：主题探针取到带全文的记录后以 `fl=*`
拉全字段，共 236 个键，无 correspond/contact 类字段，
唯一与邮箱相关的是 `authEmailDomain_s`（只有域名、无作者级
对应关系，不能据此认定通讯作者，未作推断）；全文字段为
`fileMain_s`/`files_s`（PDF 直链）。故样本逐篇查 DOI 收录
与全文可达性两个口径，命中且有全文者再查首页脚注。

## 方法

- 样本：`data/papers_extra.csv` 中 DOI 非空的 7,241 篇里以
  固定种子 `random.Random(55)` 随机抽 40 篇。样本年份字段
  2021–2026 年（2021 年 3 篇、2022 年 9 篇、2023 年 8 篇、
  2024 年 5 篇、2025 年 7 篇、2026 年 8 篇），20 个 venue，
  以 JSSC（7）/TMTT（5）/VLSI（4）/TCAS-II（4）为主。
- 逐篇顺序低频请求（间隔约 0.7 秒）：HAL Search API
  `q=doiId_s:"<doi>"`，只认返回记录 `doiId_s` 与样本 DOI
  精确一致（大小写不敏感）者；命中者再取 `fileMain_s` PDF
  查前两页 corresponding 声明。403/429 硬停不绕（本批未触发）。
- 阳性对照：样本全未命中后，以探针中已知 HAL 存入论文的
  DOI 用同一查询语法复查，`numFound=1` 且 DOI 精确对应
  （大小写两种写法均命中），证明查询语法有效、0 命中不是
  查询写错。另对 2 篇脚注真值重叠论文做标题检索，亦为 0，
  排除「已存入但未登记 DOI」的情形（仅此 2 篇核过）。
- 请求数：样本 40 个（HAL DOI 查询 40，无命中故无 PDF
  请求）；探针 7 个（HAL 主题 1、全字段 1、阳性对照 2、
  标题检索 2，OpenAlex locations 1）。原始记录在私有工作
  目录 `expand55-corresponding/`（未入仓）。

## 结果：收录 0/40，通讯标记 0/40，全文 0/40，未过门

- 收录覆盖：40 篇 `numFound` 全部为 0，DOI 精确命中
  **0/40（0%）**。HAL 存入以法国机构作者自存档为主，
  本库样本无一存入（或未在 HAL 登记 DOI）。
- 通讯字段：元数据层本无通讯标记字段（见字段核查），
  样本又无收录，通讯作者覆盖 **0/40（0%）**。
- 全文路线：无命中即无 `fileMain_s`，可达全文 **0/40
  （0%）**，无 PDF 可查脚注，该路线对本库样本上限即 0%。
- 准确性：样本与 `data/corresponding*.csv` 脚注真值
  （154 篇）重叠 2 篇（均为 JSSC 2024，真值通讯作者
  分别为 Jonah Van Assche 与 Zhikuang Cai; Pui-In Mak），
  两篇 HAL 按 DOI 与标题均未收录，可比对 0 篇，
  **准确性未验**。覆盖 0% 未过门，
  不写 `data/corresponding_expand55.csv`。

## 距 80% 判据的差距

- 当前带标记 152/8,466（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,773 篇，差约 78.2 个百分点、约 6,621 篇。
- HAL 对本库样本收录为 0，不能补齐缺口；后续只能靠
  逐篇脚注核实、Dimensions 等新数据源获批后样本验证，
  或其他尚未验证的公开来源，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
