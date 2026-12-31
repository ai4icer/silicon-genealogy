# 论文逐 DOI 复核（2027-01-01，第二十轮 / expand20 第 6 项）

## 清单口径

- 接第十九轮（`docs/papers-recheck-2027-01-01-round19.md`）：pool21 已核完，
  pool11 剩余数据行第 103–187 行，起点待核约 1,503 篇（未含本轮
  新增 pool22）。
- 本轮选 135 篇：优先核完 `data/papers_pool22.csv` 全部 35 篇，其后
  续跑 `data/papers_pool11.csv` 数据行第 103–187 行（85 篇，pool11
  至此核完），不足部分续 `data/papers_pool12.csv` 数据行第 1–15 行
  补足 135。
- 剩余量算法：第十九轮口径 1,503 + 本轮新增 pool22 的 35 − 本轮
  已核 135 = 约 1,403 篇；本轮并行其他新增论文圈的待核量由主线
  合并时更新口径。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点（本轮未触发，135/135 个 200）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**（pool22 第 1–35 行 + pool11 第 103–187 行 +
  pool12 第 1–15 行，计划全数完成，无 429、无错误）。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 132/135；余 3 篇均为中间名缩写空格/有无差异
    （pool11 第 115、116 行 Martin D. F. Wong vs Crossref
    Martin D.F. Wong；pool12 第 6 行 Herschel A. Ainspan vs
    Herschel Ainspan），人数与顺序一致，不改表。
  - venue 逐篇核 container-title：134/135 标签无误（含 1 篇 MWTL 为
    更名前旧刊名 IEEE Microwave and Wireless Components Letters，
    同一期刊，与标签相符）；1 篇实质误标，已修正（见下）。

## 修正披露（1 行）

- `data/papers_pool12.csv` 数据行第 12 行：container-title 为「2026
  IEEE European Solid-State Electronics Research Conference
  (ESSERC)」（DOI 前缀 `10.1109/esserc...`），会议 2024 年起更名
  ESSERC，CSV 原标 `ESSCIRC` 有误，改为 `ESSERC`（同 round17/19
  同类修正口径）。
- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按
  默认档计分，定档由主线决定（同 round15–19 同类）。

## 剩余量

- pool22 待核清零（35/35 已核）；pool11 待核清零（187/187 已核）；
  pool12 剩余待核 **106 篇**（数据行第 16–121 行），下一轮续核
  起点为 pool12 第 16 行，其后 pool13 起各圈与旧池余量。
- 全队列剩余待核约 **1,403 篇**（1,503 + 35 − 135）。DOI 待核
  清零判据尚差约 1,403 篇。
