# 论文逐 DOI 复核（2027-01-01，第二十八轮 / expand28 第 6 项）

## 清单口径

- 接第二十七轮（`docs/papers-recheck-2027-01-01-round27.md`）与 STATE.md：
  起点为 pool30 全部 49 篇、其后 pool21 数据行第 33 行。
- 本轮计划并实际核 135 篇，构成：`data/papers_pool30.csv` 全部 49 篇
  （pool30 至此清零），其后 `data/papers_pool21.csv` 数据行第 33 行
  （1 篇，pool21 至此清零），其后 `data/papers_pool22.csv` 全部 35 篇、
  `data/papers_pool23.csv` 全部 15 篇、`data/papers_pool24.csv` 全部
  20 篇、`data/papers_pool25.csv` 全部 8 篇（四池至此清零），其后
  `data/papers_pool26.csv` 数据行第 1–7 行（7 篇），合计 135 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒（脚本设
  6.6 秒，与并行 pool31 的 Crossref 请求错开）；429 立即硬停、不重试、
  不换端点。脚本与原始日志在
  `~/workspace/goals/silicon-genealogy-mvp/hidden_files/expand28_doi_recheck.*`
  （由 expand27 脚本适配；运行中途 VM 重启中断于 pool30 第 25 行，
  已核 25 篇日志保留、未重复请求，续跑其余 110 篇并增量落 JSON）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 本轮只记录修正建议，**未直接改 papers 文件**，由主合并时统一改
  （pool 文件与 `data/papers_extra.csv` 同步），避免与并行批次冲突。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**，全部 200，**无 429**、无错误。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 133/135；其余 2 篇差异均非误录，不修正：
    pool30 第 38 行 CSV「Sang Won Son」对 Crossref「Sangwon Son」
    （空格写法差异）；pool26 第 6 行 CSV「C. Baks」对 Crossref
    「Chris Baks」（缩写对全名，人数与顺序一致）。
  - venue 逐篇核 container-title：132/135 标签无误（含 3 篇 MWTL
    container-title 为更名前旧刊名 IEEE Microwave and Wireless
    Components Letters、5 篇 MWTL 为现刊名、1 篇 TBioCAS 期刊
    container-title 为 IEEE Transactions on Biomedical Circuits and
    Systems、1 篇 BioCAS 会议标签无误）；3 篇建议修正（见下）。

## 修正建议（3 行，主合并时改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（3 篇）

Crossref container-title 为「2024/2026 IEEE European Solid-State
Electronics Research Conference (ESSERC)」（DOI 前缀
`10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标 `ESSCIRC`
有误（同 round17/19/20/22/23/25/26/27 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool30 第 6 行 | `10.1109/esserc71398.2026.11782150` | ESSCIRC | ESSERC | 6067 |
| pool30 第 7 行 | `10.1109/esserc62670.2024.10719433` | ESSCIRC | ESSERC | 6068 |
| pool23 第 3 行 | `10.1109/esserc71398.2026.11781920` | ESSCIRC | ESSERC | 5893 |

- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round15–27 同类）。

## 剩余量

- pool30、pool21、pool22、pool23、pool24、pool25 待核清零；pool26
  剩余待核 98 篇（数据行第 8–105 行），其后旧池余量。下一轮起点为
  pool26 第 8 行；若 pool31 新圈已合并入队，按既定口径先核 pool31
  全部、再续 pool26 第 8 行。
- 全队列剩余待核约 **663 篇**（round27 剩余约 749 篇不含 pool30，
  本轮核 pool30 外 86 篇，749 − 86 = 663；未含并行 pool31 净增，
  待合并时以实际净增计）。DOI 待核清零判据尚差约 663 篇 + pool31 净增。
