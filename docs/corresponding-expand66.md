# 通讯作者替代来源验证 Expand66

日期：2027-01-02。基线 HEAD `73d6ee2`。本批两源均未过门，
不写 corresponding 批次表、不改主表/graph/site/README/STATE，
未 build、未 commit、未 push。判据不降，不以首位/末位作者
冒充通讯作者，不以邮箱或账号权限推断通讯作者，不登录、
不付费、不绕反爬挑战；403/429 硬停不绕。

选源说明：已验未过门源不重复（OpenAlex、Crossref、Semantic
Scholar、Europe PMC、出版方落地页、PubMed、DOAJ、CiNii、
arXiv、CORE、TechRxiv、DataCite、INSPIRE-HEP、HAL、fatcat、
OpenAIRE、BASE、Scilit、Unpaywall、Wikidata、ORCID、私人库
脚注；Lens/Scopus/Web of Science/X-MOL/AMiner/OUCI/CiteSeerX
已于 Expand61 探针判定不可用，DBLP 已于 Expand54/56 记录，
OpenCitations 已于 Expand48 实测 0/20 带标记，本批均未重跑）。
本批选两个此前未正式样本验证、且字段面理论上可能带通讯
标记的公开源：OSF Preprints 公开 API（汇聚多家预印本服务，
含 engrXiv 迁出前的存量；Expand61 仅探过 1 篇标题过滤、
未选作主源）与 engrXiv 现行站（Engineering Archive，工程
预印本，2022 年 1 月自 OSF 迁至 engrxiv.org，现为 Open
Preprint Systems 3.3 站点，文章页公开列作者与单位）。
另做 5 个候选探针（zbMATH、Preprints.org、ResearchGate、
Mendeley、Engineering Village），均在探针层判定不可用即停，
见文末。

样本（两源共用）：自 `data/graph.json` 论文 8,926 篇、DOI
非空且唯一 8,823 篇中，排除脚注真值对照 2 篇后，对排序后
的唯一 DOI 列表以固定种子 `random.Random(66)` 抽 40 篇
（DOI 前缀 10.1109 共 38 篇、10.23919 共 2 篇；年份
2010–2026；JSSC 6、ESSCIRC/RFIC/TMTT/VLSI/TCAS-I/TCAS-II
各 3、TPEL/ISCAS/TBioCAS 各 2，其余 10 个 venue 各 1），
另加脚注真值阳性对照 2 篇（`data/corresponding_expand49.csv`
前 2 篇，CICC 2026 与 IMS 2025，真值通讯作者分别为
Libo Qian 与 Theodore W. Callis），合计 42 篇。样本 40 篇
与脚注真值表（154 行，其中 152 篇在 graph 内）重叠 0 篇，
准确性靠 2 篇阳性对照交叉核对。样本中 3 篇标题含 LaTeX/
HTML 标记，检索前已清洗（去标记、展开数学段），清洗口径
对样本与返回标题一致。

方法共性：两源均无按出版方 DOI 精确检索的公开入口
（预印本 DOI 与出版方 DOI 不同），故以清洗后完整标题
检索、返回标题 token 序列精确一致（或集合重合 ≥90%）
才认命中。局限如实标注：改过标题的预印本版本会被漏检，
结论口径为「同题预印本版本覆盖率」；但两源正对照均证明
检索路线本身可用，0 命中不是检索失效。逐篇顺序低频
请求（间隔 1.5 秒，诚实 User-Agent），403/429 硬停不绕
（正式跑批未触发）。

## 主源：OSF Preprints 公开 API，收录 0/40、标记 0/40，未过门

方法：`api.osf.io/v2/preprints/?filter[title]=<清洗后标题>`
（免 key、免登录；探针证实该过滤为子串匹配），样本 40 篇
+ 对照 2 篇全跑。字段模式另以 1 篇已知存量预印本核查：
其标题过滤精确命中 1/1（方法正对照），contributors 端点
返回的贡献者属性键集为 `index`/`bibliographic`/
`permission`/`unregistered_contributor`，无 correspond 类
字段；`permission` 是 OSF 账号权限（如 admin），不是
通讯作者指定，按判据不作证据。

结果：样本返回记录 **0/40**、精确命中 **0/40（0%）**，
阳性对照 **0/2**，显式通讯标记 **0/40**，全 HTTP 200。
即本库 IEEE/VDE 主体的论文在 OSF Preprints 汇聚的预印本
服务中无同题版本，覆盖率构造性不足；且即便命中，其
contributors 字段模式也没有通讯作者角色可取（此结论限
正对照 1 篇的字段模式核查面，但样本收录 0/40 已独立
否决该源对本库的可用性）。

准确性：阳性对照 2 篇均无记录，标记召回 **0/2**，无阳性
预测、精确率无定义。

结论：OSF Preprints 对本库样本收录 0%、且贡献者字段无
通讯角色，未过门，该源关闭（除非未来 OSF 在公开 API
新增通讯作者字段且工程类预印本收录大幅提升再议）。

## 补验源：engrXiv 现行站（engrxiv.org），收录 0/40、标记 0/40，未过门

方法：站内公开检索 `engrxiv.org/index.php/engrxiv/search/
search?query="<清洗后标题>"`（加引号的完整标题短语；
探针证实不加引号的长标题因停用词返回 No Results、加引号
或关键词可命中，DOI 本身不被站内检索索引），样本 40 篇
+ 对照 2 篇全跑，以结果页 Found/No Results 与
`preprint/view/<id>` 链接判定命中，命中者再抓文章页核
标题与 corresponding author 标记。字段模式另以站内 1 篇
已知预印本核查（DOI `10.31224/8137`）：引号标题检索
Found one item（方法正对照），文章页列作者、单位与
ORCID，`correspond` 字样仅出现在摘要正文（corresponding
storage and loss stiffnesses），无 corresponding author
标记、无通讯作者指定。

结果：样本命中 **0/40（0%）**，阳性对照 **0/2**，显式
通讯标记 **0/40**，全 HTTP 200。与 TechRxiv 精确命中
0/40（Expand61 清单）、arXiv 精确命中 2/40 通讯声明
1/40 的既往结论一致：工程预印本路线对本库论文的同题
版本覆盖接近于零，且 engrXiv 文章页字段面亦无通讯
标记可取。

准确性：阳性对照 2 篇均无记录，标记召回 **0/2**，无阳性
预测、精确率无定义。

结论：engrXiv 现行站对本库样本收录 0%、文章页无通讯
标记，未过门，不批量，该源关闭（除非未来其文章页新增
通讯作者指定且收录大幅提升再议）。至此预印本路线
（arXiv/TechRxiv/HAL/OSF/engrXiv）整体关闭，不再逐家
重复验证同类预印本服务。

## 候选探针（各 1–2 请求，判定不可用即停、未绕过）

- **zbMATH Open API**：API 根路径重定向至条款同意页，
  条款页本身返回 HTTP 403，按硬停口径未继续、未盲目
  POST 同意条款。可用覆盖不可测，不报成收录 0%。
- **Preprints.org**（MDPI 旗下，落地页本有通讯标记）：
  首页 200，站内检索返回约 2.9KB 机器人防护中间页
  （Powered and protected by Privacy），无检索结果，
  未绕过，余下篇目未请求。
- **ResearchGate**：以样本 DOI 公开检索返回 HTTP 403，
  硬停未绕。
- **Mendeley Catalogue**：公开目录检索路径返回 HTTP 404，
  现行公开面无此检索入口，未登录尝试。
- **Engineering Village**（Ei Compendex，记录本有
  Correspondence address 字段）：公开检索重定向至
  OAuth 登录页，无免登录记录路线，未登录。

## 请求账目

- OSF Preprints：探针 6（provider 查询、样本标题探针、
  provider 过滤、正对照标题过滤、正对照 contributors、
  子串过滤语义核查，全 200）+ 正式跑批 42（全 200），
  合计 48。
- engrXiv：探针 8（首页、检索变体 5、文章页 2，全 200）
  + 正式跑批 42（全 200），合计 50。
- 候选探针：zbMATH 2（根路径重定向 + 条款页 403）、
  Preprints.org 2、ResearchGate 1（403）、Mendeley 1
  （404）、Engineering Village 1（登录重定向），合计 7。
- 总计 105 请求。原始响应与逐篇结果存私有工作目录
  （未入仓；公开文档不含 ORCID iD、邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/8,926（1.7%，出版方脚注提取，见
  STATE.md），80% 判据需 ≥7,141 篇，差约 78.3 个
  百分点、约 6,989 篇。
- 本轮 OSF Preprints（收录 0/40、无通讯字段）与
  engrXiv（收录 0/40、无通讯标记）均未补齐缺口，两源
  关闭，预印本路线整体关闭；zbMATH/Preprints.org/
  ResearchGate/Mendeley/Engineering Village 公开面亦
  不可用。后续靠 CORE 配额恢复后查、Dimensions 获批后
  200 DOI 样本验证、逐篇脚注核实，不降判据、不拿
  首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于任务给定的未验公开源
范围，抽样、字段解析与计数为确定性 API/页面对照，无
模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
