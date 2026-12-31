# 论文逐 DOI 复核（2027-01-01，第二十四轮 / expand24 第 6 项）

## 清单口径

- 接第二十三轮（`docs/papers-recheck-2027-01-01-round23.md`）：起点待核约
  1,266 篇（含 pool26 新增 105 篇）。
- 本轮计划选 135 篇：`data/papers_pool26.csv` 全部 105 篇，其后
  `data/papers_pool15.csv` 数据行第 73–88 行（16 篇），其后
  `data/papers_pool16.csv` 数据行第 1–14 行（14 篇）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**，全部 200，**无 429**、无错误。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 132/135；3 篇差异均为图内 canonical 名「C. Baks」
    vs Crossref 全名（Chris Baks / Christian W. Baks / Christian Baks，
    pool26 第 6、25、105 行），属既定 canonical 口径，非错误，不修正。
  - venue 逐篇核 container-title：135/135 标签无误，本轮无 venue 修正。

## 剩余量

- pool26 待核清零（105/105 已核）；pool15 待核清零（第 73–88 行已核）；
  pool16 剩余待核 16 篇（数据行第 15–30 行），其后 pool17 起各圈与
  旧池余量。下一轮起点为 pool27 全部 11 篇，其后续核 pool16 第 15 行。
- 全队列剩余待核约 **1,142 篇**（约 1,266 − 本轮已核 135 + pool27
  新增 11）。DOI 待核清零判据尚差约 1,142 篇。
