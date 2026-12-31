# 论文逐 DOI 复核（2027-01-01，第二十五轮 / expand25 第 6 项）

## 清单口径

- 接第二十四轮（`docs/papers-recheck-2027-01-01-round24.md`）：起点待核约
  1,142 篇，起点为 pool27 全部 11 篇、其后 pool16 第 15 行。
- 本轮计划选 135 篇，实际构成：`data/papers_pool27.csv` 全部 11 篇，
  其后 `data/papers_pool16.csv` 数据行第 15–30 行（16 篇，pool16 至此
  清零），其后 `data/papers_pool17.csv` 全部 102 篇（pool17 至此清零），
  三者合计 129 篇、不足 135，故续 `data/papers_pool18.csv` 数据行
  第 1–6 行（6 篇）凑满 135 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒（脚本设
  6.6 秒）；429 立即硬停、不重试、不换端点。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**，全部 200，**无 429**、无错误。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135；
    姓名逐字一致 135/135。
  - venue 逐篇核 container-title：125/135 标签无误（含 10 篇 MWTL 为
    更名前旧刊名 IEEE Microwave and Wireless Components Letters，
    同一期刊，与标签相符）；10 篇实质误标，已修正（见下）。

## 修正披露（10 行，pool 文件与 papers_extra.csv 同步修正）

- pool17 第 18–24 行（7 篇）、pool18 第 2–4 行（3 篇）：Crossref
  container-title 为「2024/2025/2026 IEEE European Solid-State
  Electronics Research Conference (ESSERC)」（DOI 前缀
  `10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标
  `ESSCIRC` 有误，改为 `ESSERC`（同 round17/19/20/22/23 同类修正
  口径）。`data/papers_extra.csv` 同 DOI 10 行（数据行第 5506–5512、
  5592–5594 行）同步修正。
- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round15–23 同类）。

## 剩余量

- pool27、pool16、pool17 待核清零；pool18 剩余待核 34 篇（数据行
  第 7–40 行），其后 pool19 起各圈与旧池余量。下一轮起点为 pool18
  第 7 行；若 pool28 新圈已合并入队，按既定口径先核 pool28 全部、
  再续 pool18 第 7 行。
- 全队列剩余待核约 **1,007 篇**（约 1,142 − 本轮已核 135；未含
  pool28 新增，落盘时 pool28 为 4 篇，合并后约 1,011 篇）。
  DOI 待核清零判据尚差约 1,007 篇（不含 pool28 新增）。
