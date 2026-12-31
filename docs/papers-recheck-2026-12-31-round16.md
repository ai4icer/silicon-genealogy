# 论文逐 DOI 复核（2026-12-31，第十六轮 / expand16 第 6+7 项）

## 清单口径

- 接第十五轮（`docs/papers-recheck-2026-12-31-round15.md`）：续核第九圈 `data/papers_pool9.csv` 数据行第 137 行起（共 168 数据行，余 32 篇，含上轮 429 停点），核完转下一队列，计划约 150 篇（pool9 余 32 + 下一队列前 118）。
- 下一队列选择依据：历轮顺序为 pool7（round7–11）→ pool8（round11–14）→ pool9（round15），round9–11 的「下一轮起点」均列 pool10 在 pool9 之后；`docs/papers-recheck-*` 历史中无 pool10 顺序核查记录（仅 round9 计为第十圈 307 篇待补、round10/11 列入后续队列），故本轮转第十圈 `data/papers_pool10.csv`（共 307 数据行）自第 1 行起顺序核。
- 起点待核沿用主线口径约 1,944 篇（round15 剩余 1,904 + pool18 40）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行；为与并行 pool19 子任务错峰，先做通讯探针与准备，Crossref 请求段延迟至开始后约 4 分钟启动（请求段 2026-12-31 11:55:00–12:00:51 UTC），请求起始间隔 ≥6.5 秒；429 立即硬停、不重试、不换端点、不绕行（本轮实际触发，见下）。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 逐篇人工核对全称，不只靠缩写映射）、年份（Crossref published-print 优先）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修对应 CSV 行（见下，2 处，均在 `data/papers_pool9.csv`）；未改其他主表/graph/site，未 build，未 commit/push，未改 `scripts/collect_corresponding.py`。

## 结果

- 已核 **54 篇**（pool9 数据行第 137–168 行共 32 篇，pool9 至此全部核完；pool10 数据行第 1–22 行共 22 篇）；pool10 第 23 行 DOI `10.1109/led.2025.3640638` 请求返回 **429**（2026-12-31 12:00 UTC，无 Retry-After 头），按护栏立即硬停、未重试，该篇不计已核，计划 150 篇未全数完成。
  - 标题一致 54/54（自动归一化初判即 54/54）。
  - 年份一致 54/54（54 篇均取 published-print）。
  - 作者人数一致 54/54；姓名逐字一致 51/54，宽松一致 53/54。余 3 篇均为姓名展开程度差异、人数与顺序一致，不作不一致计、不改表：pool9 第 149、150 行 CSV `Shadi Dayeh` 对 Crossref `Shadi A. Dayeh` / `Shadi A Dayeh`（中间名首字母）；pool10 第 16 行 CSV `Sudipto Chakraborty` 对 Crossref `S. Chakraborty`（CSV 为全名展开、Crossref 仅首字母，宽松档亦不匹配，逐篇人工核对为同一作者位）。
  - venue 逐篇核 container-title：52/54 标签无误；2 篇实质误标，已修正（见下）。
  - 实质不一致 2 篇，修正 2 处。

## 修正披露（data/papers_pool9.csv，2 行）

- 数据行第 160 行 DOI `10.1109/uffc-js60046.2024.10794035`：Crossref container-title 为「2024 IEEE Ultrasonics, Ferroelectrics, and Frequency Control Joint Symposium (UFFC-JS)」（proceedings-article），属 UFFC-JS 会议论文，CSV 原标 `TUFFC`（期刊）有误，已改为 `UFFC-JS`。
- 数据行第 162 行 DOI `10.1109/vlsi-soc70418.2026.11740580`：Crossref container-title 为「2026 IFIP/IEEE 34th International Conference on Very Large Scale Integration (VLSI-SoC)」（proceedings-article），属 VLSI-SoC 会议论文，CSV 原标 `TVLSI`（期刊）有误，已改为 `VLSI-SoC`。
- 注：`UFFC-JS`、`VLSI-SoC` 均不在 build_graph venue 分档表内，合并 build 时按默认档计分，如需定档由主线决定（与 round15 `BioCAS` 同类）。

## 剩余量

- pool9 剩余待核 **0 篇**（168/168 已核完）；pool10 剩余待核 **285 篇**（数据行第 23–307 行，含 429 停点第 23 行）。
- 全队列剩余待核约 **1,890 篇**（起点口径 1,944 − 54）。DOI 待核清零判据尚差约 1,890 篇；并行新增论文圈（pool19 等）的待核量由主线合并时更新口径。

## 通讯作者探针（第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**无**（只查有无，未读取或记录值）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 11:51 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 字段 3/3 存在、标记 1 人，字段可用（仅探针，未写入数据表，未改动主聊通讯线脚本 `scripts/collect_corresponding.py`，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 37607`（秒；历轮 Reset 口径互不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无 key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行全部 NR、已匹配 0 行）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测 Remaining>0 后再由主线决定批量补采。

## 下一轮起点

- pool10 数据行第 23 行起（余 285 篇），其后 pool11 起各圈与旧池余量（约 1,890 篇口径，主线合并 pool19 后更新）；继续与并行 Crossref 任务错峰、≥6.5 秒间隔，429 硬停。
