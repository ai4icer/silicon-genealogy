# 通讯作者替代来源验证 Expand51

日期：2027-01-01。基线 HEAD 6dbbf61。本批只写本文，不写
`data/corresponding_expand51.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。已验未过门源不重复（OpenAlex 填充率 15%、Unpaywall
准确率 57.1%、Crossref 角色累计 0/142、Europe PMC 0/20、
OpenCitations 0/20、Semantic Scholar 无字段且 429、出版方脚注
已入图 152 篇）。

本批新源：**Crossref TDM/link 全文脚注可达性**，即 Crossref
`works/{doi}` 响应 `link[]` 中 intended-application 为
text-mining / syndication 的全文链接，能否公开取得全文并从
脚注提取通讯作者声明；并附 IEEE Xplore 文章页公开可达性
单篇探针。

## 方法

- 元数据样本：与本轮 DOI 逐篇复核（round51）同批已核 48 篇，
  共用同一次 Crossref 响应解析 `link[]`，不额外发请求
  （间隔 ≥8.6 秒，429 硬停；复核在第 49 个请求触发 429，
  样本止于 48 篇）。样本 2021–2026 年、19 个 venue、222 位
  作者，以 DATE/TCAS-I/VLSI/TVLSI/ASP-DAC 为主。
- 可达性抽样：对样本中带 text-mining / syndication 链接的
  论文顺序低频 GET（间隔约 9 秒），403/429 硬停不绕；
  similarity-checking 链接为查重专用、非公开全文源，不取用，
  也不计入可用覆盖。
- IEEE Xplore 探针：对 1 篇已有脚注真值的论文经 DOI 解析
  打开出版社文章页，核公开页是否含作者/脚注信息。

## 结果：可用链接覆盖上限 5/48（10.4%），未过门

- 48/48 篇带 `link[]`，共 53 条：similarity-checking 48 条
  （48/48，查重专用，不可用）、text-mining 2 条（2/48，
  均为 ACM ASP-DAC 落地页链接）、syndication 3 条（3/48，
  均为 IEEE accepted-manuscript PDF 链接，content-version
  为 am）。带任一非查重链接的论文仅 **5/48（10.4%）**，
  其余 43/48 只有查重链接。
- 可达性：首个 text-mining 链接 GET 返回 **403，按规则
  硬停**，其余 4 条未请求；已测可达 0/1。IEEE Xplore 文章页
  探针返回空响应体（HTTP 202，无可读文本），公开页脚注
  信息不可得（0/1）。
- 即使假设 5/48 的链接全部可达、脚注全部可提取且准确，
  该源覆盖上限也只有约 10.4%，且以 ACM/IEEE 少数带链接
  存入为限；准确性无从验证（无一篇成功取得全文与脚注
  真值比对）。覆盖与准确均未过门，不写
  `data/corresponding_expand51.csv`。
- 原始记录在私有工作目录 `expand51_doi_recheck.json` 与
  `expand51_corresponding_tdm.json`（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,418（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,735 篇，差约 78.2 个百分点、约 6,583 篇。
- Crossref TDM/link 路线上限约 10.4% 且实测可达 0，不能
  补齐缺口；后续只能靠逐篇脚注核实、Dimensions 等新数据源
  获批后样本验证，或等上游存入规范变化，不降判据、不拿
  首/末位冒充。

## Magpie 说明

本批未使用 Magpie：字段解析、计数与可达性判定为确定性
API 对照，无模型判断空间，派模型只会增加往返成本。
