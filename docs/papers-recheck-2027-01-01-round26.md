# 论文逐 DOI 复核（2027-01-01，第二十六轮 / expand26 第 6 项）

## 清单口径

- 接第二十五轮（`docs/papers-recheck-2027-01-01-round25.md`）：起点待核约
  1,011 篇（含 pool28 新增 4 篇），起点为 pool28 全部 4 篇、其后
  pool18 数据行第 7 行。
- 本轮计划并实际核 135 篇，构成：`data/papers_pool28.csv` 全部 4 篇
  （pool28 至此清零），其后 `data/papers_pool18.csv` 数据行第 7–40 行
  （34 篇，pool18 至此清零），其后 `data/papers_pool19.csv` 数据行
  第 1–97 行（97 篇），三者合计 135 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒（脚本设
  6.6 秒）；429 立即硬停、不重试、不换端点。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**，全部 200，**无 429**、无错误。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 130/135；其余 5 篇（pool19 第 40、88、91、93、95 行）
    唯一差异为 CSV 中同名消歧后缀「Jiaxin Liu (UESTC)」对 Crossref
    「Jiaxin Liu」，属有意消歧标注、非误录，不修正。
  - venue 逐篇核 container-title：133/135 标签无误（含 6 篇 MWTL
    container-title 为现刊名 IEEE Microwave and Wireless Technology
    Letters、3 篇 ESSCIRC 2022 旧名相符）；2 篇实质误标，已修正（见下）。

## 修正披露（2 行，pool 文件与 papers_extra.csv 同步修正）

- pool19 第 25–26 行（2 篇）：Crossref container-title 为「2025/2024
  IEEE European Solid-State Electronics Research Conference
  (ESSERC)」（DOI 前缀 `10.1109/esserc...`），会议 2024 年起更名
  ESSERC，CSV 原标 `ESSCIRC` 有误，改为 `ESSERC`（同 round17/19/20/
  22/23/25 同类修正口径）。`data/papers_extra.csv` 同 DOI 2 行
  （数据行第 5655–5656 行）同步修正。
- 注：`ESSERC` 不在 build_graph venue 分档表内，合并 build 时按默认档
  计分，定档由主线决定（同 round15–25 同类）。

## 剩余量

- pool28、pool18 待核清零；pool19 剩余待核 27 篇（数据行第 98–124 行），
  其后 pool20 起各圈与旧池余量。下一轮起点为 pool19 第 98 行；若
  pool29 新圈已合并入队，按既定口径先核 pool29 全部、再续 pool19
  第 98 行。
- 全队列剩余待核约 **876 篇**（约 1,011 − 本轮已核 135；未含 pool29
  新增）。DOI 待核清零判据尚差约 876 篇（不含 pool29 新增）。
