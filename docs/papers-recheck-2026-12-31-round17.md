# 论文逐 DOI 复核（2026-12-31，第十七轮 / expand17 第 6+7 项）

## 清单口径

- 接第十六轮（`docs/papers-recheck-2026-12-31-round16.md`）：续核第十圈 `data/papers_pool10.csv` 数据行第 23 行起（共 307 数据行，余 285 篇，含上轮 429 停点第 23 行），本轮计划约 150 篇。
- 起点待核沿用主线口径约 1,890 篇（round16 剩余口径；并行新增 pool20 的待核量由主线合并时更新）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行；为与并行 pool20 子任务错峰，先做通讯探针与准备，Crossref 请求段延迟至开始后约 6 分钟启动（请求段 2026-12-31 12:51:49–13:07:58 UTC），请求起始间隔 ≥6.5 秒；429 立即硬停、不重试、不换端点、不绕行（本轮未触发）。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u）、venue（Crossref container-title 与 CSV venue 逐篇人工核对全称，不只靠缩写映射）、年份（Crossref published-print 优先）、作者人数与姓名（逐字比对）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修对应 CSV 行（见下，36 处，均在 `data/papers_pool10.csv`）；未改其他主表/graph/site，未 build，未 commit/push，未改 `scripts/collect_corresponding.py`。

## 结果

- 已核 **150 篇**（pool10 数据行第 23–172 行，计划 150 篇全数完成，无 429、无其他请求失败）。
  - 标题一致 150/150（自动归一化初判 137/150；13 篇为归一化假阳性——标题首部小数/ISSCC session 编号被归一化拆分后误删，如 `15.1 W/mm`、`12.9 A ...`，逐篇人工核对原文一致，其中第 118 行仅 `<sub>T</sub>` 周边空白差异）。
  - 年份一致 150/150（150 篇均取 published-print）。
  - 作者人数一致 150/150；姓名逐字一致 148/150。余 2 篇均为姓名展开程度差异、人数与顺序一致，不作不一致计、不改表：第 57 行 CSV `Sudipto Chakraborty` 对 Crossref `S. Chakraborty`；第 64 行 CSV `Seon-Kyoo Lee` 对 Crossref `S. Lee`（CSV 均为全名展开、Crossref 仅首字母，逐篇人工核对为同一作者位）。
  - venue 逐篇核 container-title：114/150 标签无误；36 篇实质误标（两组系统性映射错误），已修正（见下）。
  - 实质不一致 36 篇，修正 36 处。

## 修正披露（data/papers_pool10.csv，36 行）

- 数据行第 53–57 行共 5 篇：Crossref container-title 为「2024/2025/2026 IEEE European Solid-State Electronics Research Conference (ESSERC)」（proceedings-article，DOI 前缀 `10.1109/esserc...`），属 ESSERC 会议论文，CSV 原标 `ESSCIRC` 有误，已改为 `ESSERC`（ESSCIRC 为其前身会议名，2024 年起更名 ESSERC，container-title 全称与年份均指向 ESSERC）。
- 数据行第 70–100 行共 31 篇：Crossref container-title 为「2022–2025 IEEE MTT-S International Microwave Workshop Series on Advanced Materials and Processes for RF and THz Applications (IMWS-AMP)」（proceedings-article，DOI 前缀 `10.1109/imws-amp...`），属 IMWS-AMP 研讨会论文，CSV 原标 `IMS`（International Microwave Symposium）有误，已改为 `IMWS-AMP`。
- 注：`ESSERC`、`IMWS-AMP` 均不在 build_graph venue 分档表内，合并 build 时按默认档计分，如需定档由主线决定（与 round15 `BioCAS`、round16 `UFFC-JS`/`VLSI-SoC` 同类）。同类系统性映射可能存在于其他未核 pool 的 `ESSCIRC`/`IMS` 行，后续轮次逐 DOI 核到时一并修正，本轮未跨表批量改。

## 剩余量

- pool10 剩余待核 **135 篇**（数据行第 173–307 行）。
- 全队列剩余待核约 **1,740 篇**（起点口径 1,890 − 150）。DOI 待核清零判据尚差约 1,740 篇；并行新增论文圈（pool20 等）的待核量由主线合并时更新口径。

## 通讯作者探针（第 7 项）

- OpenAlex 免费 key：**无**。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 12:45 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 字段 3/3 存在、标记 1 人，字段可用（仅探针，未写入数据表，未改动主聊通讯线脚本 `scripts/collect_corresponding.py`，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 41066`（秒；历轮 Reset 口径互不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无 key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行全部 NR、已匹配 0 行）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测 Remaining>0 后再由主线决定批量补采。

## 下一轮起点

- pool10 数据行第 173 行起（余 135 篇），其后 pool11 起各圈与旧池余量（约 1,740 篇口径，主线合并 pool20 后更新）；继续与并行 Crossref 任务错峰、≥6.5 秒间隔，429 硬停。核 `ESSCIRC`/`IMS` 标签行时注意 ESSERC/IMWS-AMP 系统性误标。
