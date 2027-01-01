# 通讯作者替代来源验证 Expand58

日期：2027-01-02。基线 HEAD 2e811d0。本批只写本文，不写
`data/corresponding_expand58.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与
TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
OpenCitations 0、OpenAIRE 元数据 0/40 与全文实例上限 4/40、
fatcat 元数据 0/40 与存档全文 0/40、HAL 0/40、BASE API 需
IP 注册被拒、INSPIRE-HEP 收录 2/40 标记 0/40、DataCite 收录
0/40、出版方脚注已入图 152 篇）。Dimensions 申请待提交，
本批未碰。

## CORE 续查：第 6 篇仍 429 硬停，累计仍 5/40

样本沿用 Expand56 固定种子 `random.Random(56)` 抽的 40 篇、
同顺序（与 Expand57 同一样本文件）。本轮从续查点第 6 篇
`10.1109/tnano.2024.3361718` 起顺序低频续查 CORE
（`api.core.ac.uk/v3/search/works?q=doi:"<doi>"`）：首个请求即
**429**（`x-ratelimit-limit: 10`、剩余 0、无 retry-after），
按口径硬停不绕、未重试。配额为共享出口、非本任务独占，
Expand57 第 6 篇 429 后至今仍未恢复。

CORE 累计仍完成 5/40（收录命中 2/5、通讯标记 0/5，命中篇
作者对象只有 `name`、无 correspond/email/contact 键、全文
下载 403，见 Expand57 文档）。样本未补完，不据此报 CORE
覆盖率；续查点仍为第 6 篇，待配额窗口恢复后同顺序续跑。

## 替代源：Semantic Scholar 字段级验证，无通讯标记字段，未过门

CORE 再遇 429 后转验 Semantic Scholar Graph API（免费无 key，
`api.semanticscholar.org/graph/v1/paper/DOI:<doi>`）。先做
字段可能性核查（样本第 1 篇
`10.1109/tbcas.2026.3752447`）：

- 常规字段请求 200，精确命中（`externalIds.DOI` 与样本 DOI
  一致），作者对象只有 `authorId` 与 `name` 两键，记录层无
  correspond/email/contact 键，`openAccessPdf.status=CLOSED`
  且无 URL，全文脚注路线对该篇不可达。
- 请求 `authors.isCorresponding` 子字段返回 **400**
  （`Unrecognized or unsupported fields: [authors.isCorresponding]`），
  即 API schema 无通讯作者标记字段；对照组 `authors.affiliations`
  与 `authors.homepage` 子字段均 200 可用（该篇 affiliations
  全空、homepage 全 null），证明 400 是字段不存在、非请求格式
  问题。

随后按同一样本 40 篇、同顺序启动逐 DOI 批量（间隔 2 秒），
第 1 篇即 **429**（共享出口配额），按口径硬停不绕、未重试。
因此 Semantic Scholar 样本覆盖率本轮未测完（已实取 1/40 且
精确命中），但字段级证据已足够判定：该源无结构化通讯标记，
即便覆盖率补测完成，标记也只能靠 OA 全文脚注，而样本首篇
即 CLOSED 无全文。未过门，不写 `data/corresponding_expand58.csv`，
不批量。续查点为样本第 1 篇批量（待配额恢复），但优先级低于
CORE 续查与 Dimensions 样本。

## 准确性与请求账目

- 样本与脚注真值（`data/corresponding_expand49.csv` 154 篇，
  主表 `publisher_footnote` 同为 154 行）重叠 0 篇，CORE 与
  Semantic Scholar 均无可比对篇目，**准确性未验**；两源本轮
  均未产出任何通讯标记，无误标风险。
- 请求数合计：CORE 1（429）+ Semantic Scholar 字段核查 4
  （常规 200、`isCorresponding` 400、affiliations 200、
  homepage 200）+ Semantic Scholar 批量 1（429）。
  原始记录在私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,600（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,880 篇，差约 78.2 个百分点、约 6,728 篇。
- 本轮两源均未补齐缺口：CORE 样本仍未验完（5/40，配额 429）、
  Semantic Scholar 无通讯标记字段且批量 429。后续靠 CORE
  配额恢复后从第 6 篇续查、Dimensions 获批后 200 DOI 样本
  验证、逐篇脚注核实，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
