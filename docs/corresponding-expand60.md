# 通讯作者替代来源验证 Expand60

日期：2027-01-02。基线 HEAD aed3eb1（Expand59）。本批只写本文，
不写 `data/corresponding_expand60.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex `is_corresponding`
填充率 15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与
TDM/link 上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
OpenCitations 0、OpenAIRE 元数据 0/40 与全文实例上限 4/40、
fatcat 元数据 0/40 与存档全文 0/40、HAL 0/40、BASE API 需
IP 注册被拒、INSPIRE-HEP 收录 2/40 标记 0/40、DataCite 收录
0/40、Semantic Scholar 无通讯标记字段、CORE 累计 5/40 配额
429、TechRxiv 精确命中 0/40 已关闭、出版方脚注已入图
152 篇）。Dimensions 申请待提交，本批未碰。

## 替代源：arXiv 预印本，样本精确命中 2/40、明确通讯声明 1/40，未过门

arXiv 此前仅在 Expand49/53/54 文档中作为个例被提及（单篇
实例核查），从未做过正式 40 篇样本验证，本轮为首次正式验证。
假设：样本论文若有 arXiv 版本，其 PDF 可能带明确的
「Corresponding authors」声明，可提取通讯作者（不靠位置推断、
不靠邮箱推断）。

样本沿用 Expand56 固定种子 `random.Random(56)` 抽的 40 篇、
同顺序（与 Expand57–59 相同）。方法：逐篇以标题查 arXiv API
（`export.arxiv.org/api/query?search_query=ti:"<title>"`，
间隔 3.5 秒），标题归一化（小写、去标点）后与返回条目逐一
比对，完全一致才算收录命中；同时核返回条目的 `arxiv:doi`
（期刊 DOI）是否与样本 DOI 一致。

结果：40/40 请求均 200、无 429；**精确标题命中 2/40（5%）**，
其余 38 篇返回 0 条目；期刊 DOI 匹配 0/40（两篇命中均未填
`arxiv:doi`）。方法有效性正对照：以已知 arXiv 论文
「Attention Is All You Need」同法查询，精确命中（标题归一化
完全一致），证明低命中是收录缺失、非检索方法失效。局限：
标题短语检索会漏掉改题的 arXiv 版本，故 2/40 是保守下限；
但即便漏检数倍，量级仍远低于 80% 判据所需。

## 命中篇通讯声明核查（PDF 全文）

- 第 11 篇 `10.1109/biocas67066.2025.00025` → arXiv:2510.27107
  （comment 注明 Accepted by BioCAS2025，作者 8 人）：PDF
  致谢脚注有明确声明「(Corresponding authors: Jie Yang;
  Mohamad Sawan…)」，作者名单中该二人亦带 † 标记。**明确
  通讯声明 1 篇**。
- 第 28 篇 `10.1109/jsen.2024.3453927` → arXiv:2407.09260
  （作者 3 人）：PDF 首页列出全部 3 位作者邮箱，但全文无
  corresponding 声明（「corresponding」仅出现在正文
  「the corresponding SNN」）。邮箱齐列不等于通讯标记，
  按判据不提取。**无通讯声明**。

即样本通讯标记覆盖 **1/40（2.5%）**。arXiv API 元数据层
作者对象只有姓名、无 correspond/email/contact 字段，标记
只能靠逐篇下 PDF 核脚注，无法批量结构化提取。

结论：arXiv 对本库样本收录 5%、明确通讯声明覆盖 2.5%，
未过门，不写 `data/corresponding_expand60.csv`，不批量，
无续查点（该源关闭；除非未来样本构成变为 arXiv 活跃领域
或 arXiv 元数据新增通讯字段再议）。

## 准确性与请求账目

- 样本与脚注真值（`data/corresponding_expand49.csv` 154 篇）
  重叠 0 篇，**准确性未验**；本轮唯一声明为 PDF 原文明示，
  未与出版版交叉核对，不入图、无误标风险。
- 请求数合计：arXiv 标题查询 40（全 200，含服务重启后断点
  续跑、已完成篇不重查）+ 正对照 1（200）+ 命中 PDF 下载 2。
  原始记录在私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,631（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,905 篇，差约 78.2 个百分点、约 6,753 篇。
- 本轮 arXiv 未补齐缺口（声明覆盖 2.5%）。后续靠 CORE 配额
  恢复后从样本第 6 篇续查、Dimensions 获批后 200 DOI 样本
  验证、逐篇脚注核实，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API 对照，
PDF 声明为原文核对，无模型判断空间，派模型只会增加往返
成本。结论由上述实测数字直接得出。
