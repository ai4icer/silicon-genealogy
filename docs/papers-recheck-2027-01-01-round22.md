# 论文逐 DOI 复核（2027-01-01，第二十二轮 / expand22 第 6 项）

## 清单口径

- 接第二十一轮（`docs/papers-recheck-2027-01-01-round21.md`）：起点待核约
  1,303 篇（含 pool24 新增 20 篇）。
- 本轮选 135 篇：`data/papers_pool24.csv` 全部 20 篇，其后
  `data/papers_pool13.csv` 数据行第 15–56 行（42 篇，pool13 至此核完），
  其后 `data/papers_pool14.csv` 全部 8 篇（pool14 至此核完），不足部分
  续 `data/papers_pool15.csv` 数据行第 1–65 行补足。
- 剩余量算法：约 1,303 + 本轮并行 pool25 新增（未知，待合并时以实际
  净增计）− 本轮已核 135 = 约 1,168 + pool25 实际净增篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点（本轮未触发，135/135 个 200）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**（pool24 第 1–20 行 + pool13 第 15–56 行 +
  pool14 第 1–8 行 + pool15 第 1–65 行，计划全数完成，无 429、无错误）。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135；
    姓名逐字一致 135/135。
  - venue 逐篇核 container-title：127/135 标签无误；8 篇实质误标，
    已修正（见下）。

## 修正披露（8 行，pool 文件与 papers_extra.csv 同步修正）

- `data/papers_pool15.csv` 数据行第 9–16 行共 8 篇：container-title
  为「2024/2025/2026 IEEE European Solid-State Electronics Research
  Conference (ESSERC)」（proceedings-article，DOI 前缀
  `10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标
  `ESSCIRC` 有误，改为 `ESSERC`（同 round17/19/20 同类处理）。
  `data/papers_extra.csv` 同 DOI 8 行（数据行第 5379–5386 行）同步修正。
- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round17/19/20 同类）。

## 剩余量

- pool24 待核清零（20/20 已核）；pool13 待核清零（56/56 已核）；
  pool14 待核清零（8/8 已核）；pool15 剩余待核 **23 篇**（数据行
  第 66–88 行），下一轮起点为 pool25 全部（并行新增），其后续核
  pool15 第 66 行，再其后 pool16 起各圈与旧池余量。
- 全队列剩余待核约 **1,168 + pool25 实际净增篇**（约 1,303 +
  pool25 新增 − 135）。DOI 待核清零判据尚差约 1,168 篇 + pool25 净增。
