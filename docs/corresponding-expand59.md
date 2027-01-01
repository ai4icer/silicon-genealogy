# 通讯作者替代来源验证 Expand59

日期：2027-01-02。基线 HEAD 61fd0b4。本批只写本文，不写
`data/corresponding_expand59.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与
TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
OpenCitations 0、OpenAIRE 元数据 0/40 与全文实例上限 4/40、
fatcat 元数据 0/40 与存档全文 0/40、HAL 0/40、BASE API 需
IP 注册被拒、INSPIRE-HEP 收录 2/40 标记 0/40、DataCite 收录
0/40、Semantic Scholar 无通讯标记字段、出版方脚注已入图
152 篇）。Dimensions 申请待提交，本批未碰。

## CORE 续查：第 6 篇仍 429 硬停，累计仍 5/40

样本沿用 Expand56 固定种子 `random.Random(56)` 抽的 40 篇、
同顺序（样本文件与 Expand57/58 相同）。本轮从续查点第 6 篇
`10.1109/tnano.2024.3361718` 起顺序低频续查 CORE
（`api.core.ac.uk/v3/search/works?q=doi:"<doi>"`）：首个请求即
**429**（`x-ratelimit-limit: 10`、剩余 0、无 retry-after），
按口径硬停不绕、未重试。配额为共享出口、非本任务独占，
Expand57/58 第 6 篇 429 后至今仍未恢复。

CORE 累计仍完成 5/40（收录命中 2/5、通讯标记 0/5，命中篇
作者对象只有 `name`、无 correspond/email/contact 键、全文
下载 403，见 Expand57 文档）。样本未补完，不据此报 CORE
覆盖率；续查点仍为第 6 篇，待配额窗口恢复后同顺序续跑。

## 候选筛选（未作正式验证）

选新源前对两个候选做了可行性筛查，均未进入正式样本验证：
X-MOL 搜索页对样本第 1 篇 DOI 显示 0 个结果，另 3 篇较早
样本 DOI 的站内精确检索亦无结果，IEEE IC 文献收录近乎为零；
Scilit 公开元数据 API 现需注册账号并邮件申请 token，且其
上游主要为 Crossref/PubMed 聚合、作者信息字段清单无通讯
标记。两者均不选，本轮正式验证源为 TechRxiv（历批
`docs/corresponding-expand*.md` 全文检索无 TechRxiv/X-MOL/
Scilit 记录，确认未验过）。

## 替代源：TechRxiv 预印本，样本精确命中 0/40，未过门

TechRxiv 是 IEEE 预印本服务器，其 PDF 首页脚注常见明确的
「Corresponding Author」声明，若样本论文有对应预印本，
可由脚注提取通讯作者（不靠位置推断）。验证方法：对同一样本
40 篇、同顺序，逐篇以标题查 Crossref
（`api.crossref.org/works?query.title=<title>&filter=prefix:10.36227&rows=5`，
即只搜 TechRxiv 注册前缀的记录，间隔 2 秒、polite-pool
mailto），标题归一化（小写、去标点）后与返回前 5 条逐一比对，
完全一致才算收录命中。

结果：40/40 请求均 200、无 429；**精确命中 0/40（0%）**，
每篇最佳标题相似度最高仅 0.58（第 40 篇），无近似命中，
即样本 40 篇在 TechRxiv 均无对应预印本，通讯标记覆盖
0/40。方法有效性正对照：以一篇已知 TechRxiv 论文标题
同法查询，首条即精确命中（相似度 1.0，
`10.36227/techrxiv.170475326.65758197/v1`），证明 0/40 是
收录缺失、非检索方法失效。另注：样本查询返回的 200 条
候选记录共 718 位作者，Crossref 元数据中作者 `role`
全部为 `author`、无 `corresponding-author`，即便有命中，
标记也只能靠 PDF 脚注、元数据层无字段。

结论：TechRxiv 对本库样本覆盖为 0，未过门，不写
`data/corresponding_expand59.csv`，不批量，无续查点
（该源关闭；除非未来样本构成变为预印本活跃领域再议）。

## 准确性与请求账目

- 样本与脚注真值（`data/corresponding_expand49.csv` 154 篇）
  重叠 0 篇，CORE 与 TechRxiv 均无可比对篇目，**准确性
  未验**；两源本轮均未产出任何通讯标记，无误标风险。
- 请求数合计：CORE 1（429）+ 候选筛选（X-MOL 搜索页
  2 次读取与站内精确检索 3 次、Scilit/X-MOL/TechRxiv
  公开资料检索 4 次，均未发正式样本请求）+ TechRxiv
  Crossref 标题查询 40（全 200）+ 正对照 1（200）。
  原始记录在私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,608（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,887 篇，差约 78.2 个百分点、约 6,735 篇。
- 本轮两源均未补齐缺口：CORE 样本仍未验完（5/40，配额
  429）、TechRxiv 覆盖 0/40 已关闭。后续靠 CORE 配额恢复
  后从第 6 篇续查、Dimensions 获批后 200 DOI 样本验证、
  逐篇脚注核实，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
