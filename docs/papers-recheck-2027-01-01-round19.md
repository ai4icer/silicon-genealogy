# 论文逐 DOI 复核（2027-01-01，第十九轮 / expand19 第 6+7 项）

## 清单口径

- 接第十八轮（`docs/papers-recheck-2026-12-31-round18.md`）：pool10 已核完，
  起点待核约 1,638 篇（含 pool21 的 33 篇）。
- 本轮选 135 篇：优先核完 `data/papers_pool21.csv` 全部 33 篇，其后按旧池
  顺序续跑 `data/papers_pool11.csv` 数据行第 1–102 行（pool11 此前未核过，
  全表 187 篇）。
- 剩余量算法：起点口径 1,638 − 本轮已核 135 = 约 1,503 篇；本轮并行新增
  论文圈的待核量由主线合并时更新口径。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点（本轮未触发，135/135 个 200）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**（pool21 第 1–33 行 + pool11 第 1–102 行，计划全数
  完成，无 429、无错误）。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 123/135；余 12 篇均为 pool11 DAC/DATE 行的
    Martin D. F. Wong（CSV 全名）vs Crossref Martin Wong /
    Martin D.F. Wong，人数与顺序一致，不改表。
  - venue 逐篇核 container-title：133/135 标签无误（含 4 篇 MWTL 为
    更名前旧刊名 IEEE Microwave and Wireless Components Letters，
    同一期刊，与标签相符）；2 篇实质误标，已修正（见下）。

## 修正披露（2 行）

- `data/papers_pool21.csv` 数据行第 24 行：container-title 为「IEEE
  Transactions on Circuits and Systems for Artificial Intelligence」
  （DOI `10.1109/tcasai...`），CSV 原标 `TCSI` 有误（本仓 TCSI 指
  Transactions on Computational Social Systems），改为 `TCASAI`。
- `data/papers_pool11.csv` 数据行第 38 行：container-title 为「2026
  IEEE European Solid-State Electronics Research Conference
  (ESSERC)」（DOI 前缀 `10.1109/esserc...`），会议 2024 年起更名
  ESSERC，CSV 原标 `ESSCIRC` 有误，改为 `ESSERC`（同 round17 同类
  修正口径）。
- 注：`TCASAI`、`ESSERC` 均不在 build_graph venue 分档表内，合并
  build 时按默认档计分，定档由主线决定（同 round15–18 同类）。

## 剩余量

- pool21 待核清零（33/33 已核）；pool11 剩余待核 **85 篇**（数据行
  第 103–187 行），下一轮续核起点为 pool11 第 103 行，其后 pool12
  起各圈与旧池余量。
- 全队列剩余待核约 **1,503 篇**（1,638 − 135）。DOI 待核清零判据
  尚差约 1,503 篇。

## 通讯作者探针（第 7 项）

- OpenAlex 免费 key：**无**（环境变量 `OPENALEX_API_KEY` 未注入，
  未打印任何值）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`
  返回 200，`authorships` 3 条、`is_corresponding` 3/3 存在、标记
  1 人，字段可用（仅探针，未写入数据表，未改
  `scripts/collect_corresponding.py`，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 42765`（秒，
  历轮口径不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无
  key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**。距「通讯作者覆盖率 ≥80%」判据仍差
  全部，待免费 key 注入或探针实测 Remaining>0 后再批量补采。
