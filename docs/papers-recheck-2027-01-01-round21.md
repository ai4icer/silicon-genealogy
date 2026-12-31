# 论文逐 DOI 复核（2027-01-01，第二十一轮 / expand21 第 6 项）

## 清单口径

- 接第二十轮（`docs/papers-recheck-2027-01-01-round20.md`）：起点待核约
  1,418 篇（含 pool23 新增 15 篇）。
- 本轮选 135 篇：`data/papers_pool23.csv` 全部 15 篇，其后
  `data/papers_pool12.csv` 数据行第 16–121 行（106 篇，pool12 至此
  核完），不足部分续 `data/papers_pool13.csv` 数据行第 1–14 行补足。
- 剩余量算法：1,418 + 本轮新增 pool24 的 20 − 本轮已核 135 =
  约 1,303 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点（本轮未触发，135/135 个 200）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**（pool23 第 1–15 行 + pool12 第 16–121 行 +
  pool13 第 1–14 行，计划全数完成，无 429、无错误）。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 133/135；余 2 篇均为中间名缩写有无差异
    （pool12 第 119、121 行 Herschel A. Ainspan vs Crossref
    Herschel Ainspan），人数与顺序一致，不改表。
  - venue 逐篇核 container-title：133/135 标签无误（含 1 篇 MWTL
    为更名前旧刊名 IEEE Microwave and Wireless Components
    Letters，同一期刊）；2 篇实质误标，已修正（见下）。

## 修正披露（2 行，pool 文件与 papers_extra.csv 同步修正）

- `data/papers_pool23.csv` 数据行第 9 行：container-title 为
  「2025 IEEE Biomedical Circuits and Systems Conference
  (BioCAS)」，是会议论文而非期刊 TBioCAS，CSV 原标 `TBioCAS`
  有误，改为 `BioCAS`。
- `data/papers_pool12.csv` 数据行第 75 行：container-title 为
  「2024 IEEE 23rd International Conference on Trust, Security
  and Privacy in Computing and Communications (TrustCom)」，
  CSV 原标 `TCOM` 有误，改为 `TrustCom`。
- 注：`BioCAS`、`TrustCom` 不在 build_graph venue 分档表内，
  合并 build 时按默认档计分，定档由主线决定（同 round15–20 同类）。

## 剩余量

- pool23 待核清零（15/15 已核）；pool12 待核清零（121/121 已核）；
  pool13 剩余待核 **42 篇**（数据行第 15–56 行），下一轮续核起点
  为 pool13 第 15 行，其后 pool14 起各圈与旧池余量。
- 全队列剩余待核约 **1,303 篇**（1,418 + 20 − 135）。DOI 待核
  清零判据尚差约 1,303 篇。
