# 通讯作者替代来源验证 Expand50

日期：2027-01-01。基线 HEAD b40d6a1。本批只写本文，不写
`data/corresponding_expand50.csv`（未过门）、不改主表/graph/site，
未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充
通讯作者。出版方脚注一次性项已于 Expand49 完成，本批不重复。

承 Expand49：Unpaywall `z_authors.is_corresponding` 准确性门
已判定准确率 57.1%（4/7），未过门不批量。本批按 Expand48
后续路线第 2 项，续验 **Crossref 元数据 `corresponding-author`
角色**（Schema 5.5 新增）在本库 IEEE 存入中的实际填充率：
Expand48 该源首请求 429 未测成，Expand49 辅助对照 32 篇
全无此角色，本批扩大样本并覆盖最新年份存入。

## 方法

- 样本：与本轮 DOI 逐篇复核（round50）同批 110 篇，共用同一次
  Crossref `works/{doi}` 响应解析作者 `roles`，不额外发请求
  （同日并行批次亦用 Crossref，低频间隔 ≥8.6 秒，429 硬停
  不绕，本批未触发 429）。
- 样本构成：pool44 第 102–144 篇 + pool45 第 1–67 篇，2021–2026
  年（2026 年 20 篇、2025 年 20 篇、2024 年 18 篇、2023 年
  13 篇、2022 年 23 篇、2021 年 16 篇），25 个 venue，以
  TMTT/TCAS-II/JSSC/ISSCC 为主，626 位作者。
- 判定：作者 `roles` 含 `corresponding-author` 记为带标记；
  同时扫响应顶层含 correspond 的键。原始记录在私有工作目录
  `expand50_doi_recheck.json`（未入仓）。

## 结果：填充率 0/110，未过门

- 带 `corresponding-author` 角色的论文 **0/110（0%）**；626 位
  作者 `roles` 全部仅为 `author`；响应顶层含 correspond 的键
  0/110。含 2025–2026 年最新存入 40 篇同样为 0，即 IEEE 向
  Crossref 的存入尚未采用 Schema 5.5 通讯角色，增量亦无。
- 与 Expand49 辅助对照合并：Crossref 通讯角色累计实测
  **0/142 篇**。覆盖率为 0，无准确性可验，不存在过门批量
  的可能，本批不写 `data/corresponding_expand50.csv`。
- 已验来源全景（均未过门或不适用）：OpenAlex
  `is_corresponding` 填充率 15%（6/40）；Unpaywall 标记率
  30.2% 但准确率 57.1% 未过门；Europe PMC 0/20 查到；
  OpenCitations 0/20 带标记；Semantic Scholar 无此字段且
  两次首请求 429；Crossref 本批 0/110。现有公开元数据源
  组合仍无法同时满足覆盖与准确。

## 距 80% 判据的差距

- 当前带标记 152/8,365（1.8%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥6,692 篇，差约 78.2 个百分点、约 6,540 篇。
- Crossref 角色路线在 IEEE 改存入规范前贡献为 0；后续只能
  逐篇脚注核实（OA 全文/出版社页）、等上游数据源修复，或
  维护者另定可核实的采集路径，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：字段解析与计数为确定性 API 对照，无模型
判断空间，派模型只会增加往返成本。结论由上述实测数字直接
得出。
