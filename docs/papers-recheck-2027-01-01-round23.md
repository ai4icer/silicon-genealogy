# 论文逐 DOI 复核（2027-01-01，第二十三轮 / expand23 第 6 项）

## 清单口径

- 接第二十二轮（`docs/papers-recheck-2027-01-01-round22.md`）：起点待核约
  1,176 篇（含 pool25 新增 8 篇）。
- 本轮计划选 135 篇：`data/papers_pool25.csv` 全部 8 篇，其后
  `data/papers_pool15.csv` 数据行第 66–88 行（23 篇），其后
  `data/papers_pool16.csv` 全部 30 篇，不足部分续
  `data/papers_pool17.csv` 数据行第 1–74 行补足。
- 实际因 Crossref 429 硬停（见下），只完成前 15 篇：pool25 第 1–8 行 +
  pool15 第 66–72 行。
- 剩余量算法：约 1,176 + 本轮并行 pool26 新增（未知，待合并时以实际
  净增计）− 本轮已核 15 = 约 1,161 + pool26 实际净增篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **15 篇**（pool25 第 1–8 行 + pool15 第 66–72 行，均为 200）。
  第 16 篇 pool15 数据行第 73 行（DOI `10.1109/tcsii.2025.3585366`）
  返回 **429**，按规则立即硬停，未重试、未换端点；计划中其余 120 篇
  （pool15 第 73–88 行、pool16 全部、pool17 第 1–74 行）本轮未核。
  - 标题一致 15/15；年份一致 15/15；作者人数一致 15/15；
    姓名逐字一致 15/15。
  - venue 逐篇核 container-title：14/15 标签无误；1 篇实质误标，
    已修正（见下）。

## 修正披露（1 行，pool 文件与 papers_extra.csv 同步修正）

- `data/papers_pool25.csv` 数据行第 2 行：container-title 为
  「2026 IEEE European Solid-State Electronics Research Conference
  (ESSERC)」（proceedings-article，DOI `10.1109/esserc71398.2026.11781964`），
  会议 2024 年起更名 ESSERC，CSV 原标 `ESSCIRC` 有误，改为 `ESSERC`
  （同 round17/19/20/22 同类处理）。`data/papers_extra.csv` 同 DOI
  1 行（数据行第 5927 行）同步修正。
- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round17/19/20/22 同类）。

## 剩余量

- pool25 待核清零（8/8 已核）；pool15 剩余待核 **16 篇**（数据行
  第 73–88 行）；pool16 全部 30 篇、pool17 第 1–74 行均未及核，
  下一轮起点为 pool26 全部（并行新增，如有），其后续核 pool15
  第 73 行，再其后 pool16、pool17 起各圈与旧池余量。
- 全队列剩余待核约 **1,161 + pool26 实际净增篇**（约 1,176 +
  pool26 新增 − 15）。DOI 待核清零判据尚差约 1,161 篇 + pool26 净增。
