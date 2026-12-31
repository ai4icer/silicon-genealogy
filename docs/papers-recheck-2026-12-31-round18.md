# 论文逐 DOI 复核（2026-12-31，第十八轮 / expand18 第 6+7 项）

## 清单口径

- 接第十七轮（`docs/papers-recheck-2026-12-31-round17.md`）：续核第十圈
  `data/papers_pool10.csv` 剩余数据行第 173–307 行共 135 篇，本轮核完
  pool10 全表。
- 起点待核沿用主线口径约 1,740 篇（round17 剩余口径）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒；429 立即
  硬停、不重试、不换端点（本轮未触发，135/135 个 200）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）；
  本轮 Magpie research 组仅用于合并前验收清单（实际模型
  auto/deepseek-v4-pro，2,170 token），不作事实证据。

## 结果

- 已核 **135 篇**（pool10 数据行第 173–307 行，计划全数完成，无 429）。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 131/135；余 4 篇为 CSV 全名展开、Crossref 仅首字母
    （第 184 行 Stefano Pellerano、300/304 行 Seon-Kyoo Lee、306 行
    Sudipto Chakraborty），人数与顺序一致，不改表。
  - venue 逐篇核 container-title：133/135 标签无误；2 篇实质误标，
    已修正（见下）。

## 修正披露（data/papers_pool10.csv，2 行）

- 数据行第 192 行：container-title 为「2022 IEEE Biomedical Circuits
  and Systems Conference (BioCAS)」（DOI 前缀 `10.1109/biocas...`），
  属 BioCAS 会议论文，CSV 原标 `TBioCAS`（期刊）有误，改为 `BioCAS`。
- 数据行第 230 行：container-title 为「IEEE Transactions on Circuits
  and Systems for Video Technology」（DOI `10.1109/tcsvt...`），CSV
  原标 `TCSI` 有误（本仓 TCSI 指 Transactions on Computational
  Social Systems），改为 `TCSVT`。
- 注：`BioCAS`、`TCSVT` 均不在 build_graph venue 分档表内，合并
  build 时按默认档计分，定档由主线决定（同 round15–17 同类）。

## 剩余量

- pool10 待核清零（307/307 已核）。
- 全队列剩余待核约 **1,605 篇**（1,740 − 135）；本轮新增 pool21
  33 篇待核，合计约 **1,638 篇**。DOI 待核清零判据尚差约 1,638 篇。

## 通讯作者探针（第 7 项）

- OpenAlex 免费 key：**无**（环境变量未注入）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`
  返回 200，`authorships` 3 条、`is_corresponding` 3/3 存在、标记
  1 人，字段可用（仅探针，未写入数据表，未改
  `scripts/collect_corresponding.py`，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 36238`（秒，
  历轮口径不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无
  key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**。距「通讯作者覆盖率 ≥80%」判据仍差
  全部，待免费 key 注入或探针实测 Remaining>0 后再批量补采。
