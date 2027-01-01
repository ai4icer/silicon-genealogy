# 论文逐 DOI 复核（2027-01-01，第三十轮 / expand30 第 6+7 项）

## 清单口径

- 接第二十九轮（`docs/papers-recheck-2027-01-01-round29.md`）与 STATE.md：
  先核 pool32 全部 45 篇，其后旧池余量（约 565 篇）续核 65 篇，
  合计 **110 篇**。pool32 待核至此清零。
- 旧池 65 篇取 round4 旧池队列续核点
  （`docs/papers-recheck-2026-12-31-round4.md`：pool4-A
  `10.1109/jeds.2023.3298290` 起）：按 `docs/papers-pool4-batchA.md`
  入选清单「待补」顺序、过滤至 `data/papers_extra.csv` 主表内取
  65 篇，止于 `10.1109/iccad51958.2021.9643553`。该续核点起 pool4-A
  主表内共 95 篇，本轮核 65 篇，pool4-A 余 30 篇，下一续核点
  `10.1109/iccad51958.2021.9643435`，其后 pool4-B、pool5-A/B/C、
  pool6-B/C 旧队列。
- 本批只写本文件，未改 CSV 主表、未 commit；修正建议见下，供合并者
  执行（pool 文件与 papers_extra.csv 同步改）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥7.5 秒（与并行
  pool33 的 Crossref 请求错开）；429 立即硬停、不重试、不换端点。
  脚本与原始日志在 goal hidden_files 的 `expand30_doi_recheck.*`
  （由 expand29 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、µ→u、
  去 ISSCC session 编号前缀）、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **110 篇**（pool32 45 + 旧池 pool4-A 65），全部 200，
  **无 429**、无错误。
  - 年份一致 110/110；作者人数一致 110/110。
  - 标题归一化一致 109/110；余 1 篇为下标标记表面差，不修正：
    pool32 第 40 行（DOI `10.1109/ted.2023.3242932`）CSV
    「Ga2(TexO1-x)5」对 Crossref 带 `<sub>` 标签的同一化学式，
    剥标签后仅空格差异，实为同一标题。
  - 姓名逐字一致 98/110；其余 12 篇差异均非误录，不修正：
    pool32 共 11 篇 CSV「Tae-Kwang Jang」对 Crossref
    「Taekwang Jang」（连字符有无，人数与顺序一致，保留仓内
    canonical 拼法）；旧池 1 篇（DOI `10.1109/led.2021.3124290`）
    CSV「H.-S. Philip Wong」对 Crossref「H. -S. Philip Wong」
    （空格位置差）。
  - venue 逐篇核 container-title：106/110 标签无误；4 篇建议修正
    （见下）。

## 修正建议（4 行，合并时改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（3 篇）

Crossref container-title 为「2026 IEEE European Solid-State
Electronics Research Conference (ESSERC)」（DOI 前缀
`10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标
`ESSCIRC` 有误（同 round17–29 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool32 第 6 行 | `10.1109/esserc71398.2026.11782110` | ESSCIRC | ESSERC | 6127 |
| pool32 第 7 行 | `10.1109/esserc71398.2026.11782106` | ESSCIRC | ESSERC | 6128 |
| pool32 第 8 行 | `10.1109/esserc71398.2026.11782029` | ESSCIRC | ESSERC | 6129 |

### TCSI → TCASAI（1 篇）

Crossref container-title 为「IEEE Transactions on Circuits and
Systems for Artificial Intelligence」（DOI 前缀 `10.1109/tcasai...`），
CSV 原标 `TCSI` 有误（本仓 TCSI 指 Transactions on Computational
Social Systems，同 round19 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool32 第 39 行 | `10.1109/tcasai.2024.3507694` | TCSI | TCASAI | 6160 |

- 注：`ESSERC`、`TCASAI` 均不在 build_graph venue 分档表内，合并
  build 时按默认档计分，定档由主线决定（同 round15–29 同类）。

## 剩余量

- pool32 待核清零。全队列剩余待核约 **500 篇**（round29/STATE
  口径约 610 篇 − 本轮已核 110 篇；未含本轮并行 pool33 净增，
  合并后由主线更新口径，下一轮先核 pool33 全部、再续旧池
  pool4-A 余 30 篇起）。DOI 待核清零判据尚差约 500 篇（另加
  pool33 净增）。

## 通讯作者探针（第 7 项）

- OpenAlex 免费 key：**无**（环境变量 `OPENALEX_API_KEY` 未注入，
  只查有无、未打印任何值）。
- 单次探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`
  返回 200，`authorships` 3 条、`is_corresponding` 3/3 存在、标记
  1 人，字段可用（仅探针，未写入数据表，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 45893`（秒，
  历轮口径不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无
  key，按护栏未批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0/7,394**（STATE 口径）。距「通讯作者
  覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测
  Remaining>0 后再批量补采。
