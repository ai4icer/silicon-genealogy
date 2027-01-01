# 通讯作者替代来源验证 Expand62

日期：2027-01-02。基线 HEAD `5a70e56`。本批未过门，不写 corresponding
批次表、不改主表。判据不降，不以首位/末位作者冒充通讯作者，不以邮箱
推断通讯作者。

已验未过门源不重复（OpenAlex `is_corresponding` 填充率 15%、Unpaywall
准确率 57.1%、Crossref 角色与 TDM/link、Europe PMC 元数据与全文、
Semantic Scholar 无通讯标记字段、OpenCitations、OpenAIRE、fatcat、HAL、
BASE API 需 IP 注册被拒、INSPIRE-HEP、DataCite、CORE 配额 429、
TechRxiv、arXiv、CiNii、出版方脚注已入图 152 篇）。Dimensions 免费
访问申请待提交，本批未碰。

## 主源：DOAJ 公开 API，精确收录 0/40、通讯标记 0/40，未过门

DOAJ（Directory of Open Access Journals）是开放获取期刊目录，此前各轮
未验。选源理由：公开 API 免 key、按 DOI 可查、收录 OA 期刊文章元数据，
理论上可能暴露作者角色；且本库含 IEEE Open Journal of Solid-State
Circuits 等 OA 刊，值得实测其对本库的实际收录。BASE 已于此前轮次因
API 需 IP 注册被拒而关闭，故本轮在建议源中改选 DOAJ。

样本：自 `data/graph.json` 论文 DOI 非空 8,620 篇中以固定种子
`random.Random(62)` 抽 38 篇（DOI 前缀 10.1109 共 35 篇、10.1145 共
2 篇、10.23919 共 1 篇；含 JSSC 5、ISSCC 4、TCAS-I 4、MWTL 3、DAC/
CICC/TCAD/ESSCIRC/TCAS-II/ISCAS 各 2 等），另加脚注真值阳性对照
2 篇（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026 与 IMS 2025，
真值通讯作者分别为 Libo Qian 与 Theodore W. Callis），合计 40 篇。

方法：逐篇顺序低频请求（间隔 1 秒）
`doaj.org/api/search/articles/doi%3A<doi>`，只认返回条目
`bibjson.identifier` 中 DOI 与样本 DOI 精确一致者；命中者递归扫描全部
键与值中的 correspond/email/contact 标记。429 硬停不绕（本批未触发，
40/40 均 200）。

结果：**精确命中 0/40（0%）**，38 篇随机样本与 2 篇阳性对照
`total` 均为 0；样本内含 1 篇 IEEE OJ-SSCS（OA 刊）亦未收录。
通讯标记覆盖 **0/40（0%）**。

方法有效性正对照：以已知被 DOAJ 收录的 OA 文章 DOI
`10.3390/s23010001`（Sensors）同法查询，精确命中 1 条，证明 DOI
检索本身可用、低命中是收录缺失而非检索失效。该正对照记录的
`bibjson` 键集为 abstract/author/identifier/journal/keywords/link/
month/start_page/subject/title/year，作者条目仅 name 与 affiliations
两键，递归扫描 correspond/email/contact 均为 0——即 DOAJ 文章元数据
本身不含通讯作者标记字段，即便收录亦无法支撑通讯作者判据。

## 准确性与请求账目

- 阳性对照 2 篇真值通讯作者（Libo Qian、Theodore W. Callis）均未被
  DOAJ 收录，标记召回 0/2、无阳性预测（精确率无定义），准确性路线
  不成立。
- 请求数合计：DOAJ 样本 40（全 200）+ API 正对照 1（200）。
  原始响应存私有工作目录（未入仓）。

结论：DOAJ 对本库样本收录 0%、通讯标记 0%，且其元数据模式无通讯
标记字段，未过门，不写 `data/corresponding_expand62.csv`，不批量，
该源关闭（除非 DOAJ 新增作者角色/通讯字段再议）。

## 距 80% 判据的差距

- 当前带标记 152/8,723（1.7%，出版方脚注提取，见 STATE.md），80%
  判据需 ≥6,979 篇，差约 78.3 个百分点、约 6,827 篇。
- 本轮 DOAJ 未补齐缺口（收录 0%、标记 0%）。后续靠 CORE 配额恢复后
  续查、Dimensions 获批后 200 DOI 样本验证、逐篇脚注核实，不降
  判据、不拿首/末位冒充。

## Magpie 说明

未用 Magpie（token 0）：抽样、字段解析与计数为确定性 API 对照，无模型
判断空间，派模型只会增加往返成本。结论由上述实测数字直接得出。
