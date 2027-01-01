# 论文逐 DOI 复核（2027-01-01，第二十九轮 / expand29 第 6 项）

## 清单口径

- 接第二十八轮（`docs/papers-recheck-2027-01-01-round28.md`）与 STATE.md：
  先核 pool31 全部 11 篇，其后 pool26 数据行第 8–105 行（98 篇），
  合计 **109 篇**。pool31 与 pool26 待核至此清零。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.6 秒（与并行
  pool32 的 Crossref 请求错开）；429 立即硬停、不重试、不换端点。
  脚本与原始日志在 goal hidden_files 的 `expand29_doi_recheck.*`
  （由 expand28 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **109 篇**，全部 200，**无 429**、无错误。
  - 标题一致 109/109；年份一致 109/109；作者人数一致 109/109。
  - 姓名逐字一致 107/109；其余 2 篇差异均非误录，不修正：
    pool26 第 25 行与第 105 行 CSV「C. Baks」对 Crossref
    「Christian W. Baks」/「Christian Baks」（缩写对全名，人数与
    顺序一致）。
  - venue 逐篇核 container-title：108/109 标签无误（含 1 篇 MWTL
    container-title 为更名前旧刊名 IEEE Microwave and Wireless
    Components Letters）；1 篇建议修正（见下）。

## 修正（1 行，合并时已改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（1 篇）

Crossref container-title 为「2025 IEEE European Solid-State
Electronics Research Conference (ESSERC)」（DOI 前缀
`10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标
`ESSCIRC` 有误（同 round17–28 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool31 第 1 行 | `10.1109/esserc66193.2025.11214127` | ESSCIRC | ESSERC | 6111 |

- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round15–28 同类）。

## 剩余量

- pool31、pool26 待核清零。全队列剩余待核约 **565 篇**（round28
  剩余约 674 篇 − 本轮已核 109 篇；未含本轮并行 pool32 净增 45 篇，
  合并后约 **610 篇**，下一轮先核 pool32 全部、再续旧池余量）。
  DOI 待核清零判据尚差约 610 篇。
