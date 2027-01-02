# 通讯作者替代来源验证 Expand69

日期：2027-01-02。基线 HEAD `c527d06`（Expand68）。本批两源
均未过门，不写 corresponding 批次表、不改主表/graph/site/
README/STATE，未 build、未 commit、未 push。判据不降，不以
首位/末位作者冒充通讯作者，不以邮箱或账号权限推断通讯
作者，不登录、不付费、不绕反爬挑战；429 硬停不绕（本批
未触发）。

选源说明：先扫 `docs/corresponding-expand49.md` 至
`expand68.md` 确认已验清单，已验未过门源不重复（OpenAlex、
Crossref、Semantic Scholar、Europe PMC、出版方落地页、
PubMed、DOAJ、CiNii、arXiv、CORE、TechRxiv、DataCite、
INSPIRE-HEP、HAL、fatcat/scholar.archive.org、OpenAIRE、
BASE、Scilit、Unpaywall、Wikidata、ORCID、OSF Preprints、
engrXiv、OSTI.GOV、J-STAGE、NDL Search、Internet Archive
AdvancedSearch、私人库脚注）。本批选两个此前未正式样本
验证的公开源：OpenCitations Meta（开放引文元数据，按 DOI
精确检索、免 key）与 zbMATH Open（数学文献书目库，公开
REST API 免 key，EDA/算法类论文存在跨界收录可能）。
探针阶段另试任务候选中的 dblp（公开 API 两次均空回复
无响应，未绕行）与 X-MOL（DOI 检索路径返回 404 页），
均不可达或无可用公开接口，按探针先行原则换源，未对这
两者做正式样本，也不据探针关闭这两源。

样本（两源共用）：自基线 HEAD 的 `data/graph.json` 论文
9,162 篇、DOI 非空且唯一 9,059 篇中，排除脚注真值对照
2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(69)` 抽 40 篇（DOI 前缀 10.1109 共 37 篇、
10.23919 共 2 篇、10.1145 共 1 篇；年份 2011–2026；
ISSCC/TCAS-II 各 5、ESSCIRC/JSSC 各 4、CICC 3、IMS/VLSI/
TED/ISCAS 各 2，其余 11 个 venue 各 1），另加脚注真值
阳性对照 2 篇（`data/corresponding_expand49.csv` 前 2 篇，
CICC 2026 与 IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis，与 Expand67/68 同组对照以便跨源比较），
合计 42 篇。样本 40 篇与脚注真值表（154 行，其中 152 篇
在 graph 内）另有 1 篇重叠（JSSC 2023，真值通讯作者
Jiang Gong），故本批真值已知共 3 篇，准确性靠这 3 篇
交叉核对。检索前清洗标题（去 HTML/LaTeX 标记），清洗
口径对样本与返回标题一致；zbMATH 返回标题 token 序列
精确一致或集合重合 ≥90% 才认命中。逐篇顺序低频请求
（间隔 1.2 秒，诚实 User-Agent），403/429 硬停不绕。

## 主源：OpenCitations Meta，收录 36/40、标记 0/40，未过门

方法：以 DOI 精确检索
（`api.opencitations.net/meta/v1/metadata/doi:<doi>`，
免 key、免登录），返回记录的 `id` 字段含该 DOI 才认
命中。方法正对照：已知 DOI（Nature 2013 一篇）返回
1 条完整记录，证明 DOI 检索路线可用；其记录字段键集
为 id/title/author/pub_date/issue/volume/venue/page/
type/publisher/editor，无 correspond 类字段，`author`
为分号分隔的姓名列表（可带 ORCID/OMID 标识括号），
无通讯角色可取。无收录时返回空数组 `[]`（HTTP 200），
计为有效零结果。

结果：样本命中 **36/40（90.0%）**（全 HTTP 200），其中
3 篇命中记录 title 与 author 均为空（仅有 DOI 标识，
均为 ESSCIRC 2023），作者非空 33/40；阳性对照命中
1/2（IMS 2025 命中、CICC 2026 返回空数组）。全部 37 条
命中记录字段模式一致，无通讯字段，原始响应中亦无
correspond 字样，显式通讯标记 **0/40**（命中内 0/36）。

准确性：真值已知 3 篇（2 篇阳性对照 + 1 篇样本重叠）
标记召回 **0/3**；无阳性预测，精确率无定义。收录率
90.0% 为历轮替代源中最高一档，但记录模式根本没有
通讯作者角色，收录高也补不了标记缺口。

结论：OpenCitations Meta 对本库样本收录 90.0%、但无
通讯作者字段，未过门，不批量，该源关闭（除非未来其
Meta 记录新增通讯作者角色字段再议）。

## 补验源：zbMATH Open，收录 0/40、标记 0/40，未过门

方法：zbMATH 无按 DOI 精确检索的可用路线（探针以 DOI
作自由文本检索返回零结果），故以清洗后完整标题作
`search_string` 检索
（`api.zbmath.org/v1/document/_search?search_string=...&
results_per_page=5&page=0`，免 key、免登录）。方法
正对照：`search_string=Euler` 返回 HTTP 200、总结果
78,241 条，证明标题检索路线可用；其记录
`contributors.authors` 仅姓名与作者代码，无通讯角色。
无结果时 API 返回 HTTP 404 零结果形响应
（`result: null`），与正对照的 200 可辨，计为有效零
结果而非查询失效。

结果：样本命中 **0/40（0%）**（全为 404 零结果形），
阳性对照 **0/2**，显式通讯标记 **0/40**。即本库
IEEE/VDE/ACM 主体论文未以同题记录进入 zbMATH Open
（其收录以数学文献为界，EDA/算法跨界论文在本样本
中亦未出现）；且即便命中，contributors 字段模式也
没有通讯作者角色可取。

准确性：真值已知 3 篇均无记录，标记召回 **0/3**，
无阳性预测、精确率无定义。

结论：zbMATH Open 对本库样本收录 0%、无通讯标记，
未过门，不批量，该源关闭（除非未来其 API 新增通讯
作者字段且收录范围大幅扩展再议）。

## 请求账目

- 探针 9 次尝试：OpenCitations 2（对照 DOI 空数组、
  已知 DOI 完整记录，全 200）、dblp 2（均空回复无
  响应）、X-MOL 1（404）、zbMATH 4（错误路径 2 次
  404、正对照 Euler 200、DOI 自由文本 404）。
- OpenCitations 正式跑批：42 次（全 200）。
- zbMATH 正式跑批：42 次（全 404 零结果形）。
- 总计 93 次尝试、91 次有 HTTP 响应、2 次无响应。
  原始逐篇响应与样本存私有工作目录（未入仓；公开
  文档不含 ORCID iD、邮箱等个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,162（1.7%，出版方脚注提取，基线
  HEAD 口径），80% 判据需 ≥7,330 篇，差约 78.3 个
  百分点、约 7,178 篇。
- 本轮 OpenCitations Meta（收录 36/40、无通讯字段）
  与 zbMATH Open（收录 0/40、无通讯标记）均未补齐
  缺口，两源关闭。后续靠 CORE 配额恢复后查、
  Dimensions 获批后 200 DOI 样本验证、逐篇脚注核实，
  以及 dblp/X-MOL 等本批探针不可达候选在可达时再验，
  不降判据、不拿首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于未验公开源范围，抽样、
字段解析与计数为确定性 API 对照，无模型判断空间，
派模型只会增加往返成本。结论由上述实测数字直接得出。
