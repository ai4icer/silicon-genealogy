# 论文逐 DOI 复核（2026-12-31，第十五轮 / expand15 第 6+7 项）

## 清单口径

- 接第十四轮（`docs/papers-recheck-2026-12-31-round14.md`，pool8 已核完）：本轮转第九圈 `data/papers_pool9.csv`（共 168 数据行），从数据行第 1 行起顺序核，计划约 150 篇。此前各轮仅把 pool9 计为「168−18 抽样＝150 未逐 DOI 复核」，无顺序核查起点记录，故本轮自第 1 行起核。
- 起点待核沿用 STATE.md 口径约 2,040 篇（合并 pool17 后）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行；为与并行 pool18 子任务错峰，先延迟 3 分钟启动（请求段 2026-12-31 11:09–11:24 UTC），请求起始间隔 6.5 秒；429 立即硬停、不重试、不换端点、不绕行（本轮实际触发，见下）。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 逐篇人工核对全称，不只靠缩写映射；ESSERC 按仓库口径归 ESSCIRC 规范标签）、年份（Crossref published-print 优先）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修 `data/papers_pool9.csv` 对应行（见下，5 处）；未改其他主表/graph/site，未 build，未 commit/push。

## 结果

- 已核 **136 篇**（pool9 数据行第 1–136 行）；第 137 行 DOI `10.1109/tcsi.2022.3195659` 请求返回 **429**，按护栏立即硬停、未重试，该篇不计已核，计划 150 篇未全数完成。
  - 标题一致 136/136（自动归一化初判 133/136，余 3 篇为 Crossref 标题内 HTML 标签剥离插空格的归一化假象，逐篇人工核对一致：第 4 行 `0.7pA<sub>rms</sub>` 对 CSV `0.7pArms`；第 102 行 `P<sub>OUT</sub>` 对 `POUT`；第 114 行 `650-<i>μ</i>W` 对 `650-μW`）。
  - 年份一致 136/136（135 篇取 published-print，1 篇 Nature Electronics 第 94 行无 published-print、取 published）。
  - 作者人数一致 136/136；姓名逐字一致 130/136，宽松一致 136/136。余 6 篇仅中间名首字母写法差异（第 26、54、64、70、71、129 行均为 CSV `Lucien J. Breems` 对 Crossref `Lucien Breems`），人数与顺序一致，不作不一致计、不改表。
  - venue 逐篇核 container-title：131/136 标签无误（其中 5 篇 ESSCIRC 为 2024/2026 年更名后 ESSERC，按仓库口径归 ESSCIRC 规范标签；1 篇 MWTL 为更名前旧刊名 IEEE Microwave and Wireless Components Letters，均与标签相符）；5 篇实质误标，已修正（见下）。
  - 实质不一致 5 篇，修正 5 处。

## 修正披露（data/papers_pool9.csv，5 行）

- 数据行第 118 行 DOI `10.1109/biocas72595.2026.11835763`、第 120、121 行 DOI `10.1109/biocas58349.2023.10389124`、`10.1109/biocas58349.2023.10388792`、第 122 行 DOI `10.1109/biocas54905.2022.9948586`、第 123 行 DOI `10.1109/biocas49922.2021.9645036`：Crossref container-title 均为「IEEE Biomedical Circuits and Systems Conference (BioCAS)」（2026/2023/2022/2021），属 BioCAS 会议论文，CSV 原标 `TBioCAS`（期刊）有误，已改为 `BioCAS`（与第十三、十四轮同类修正一致）。
- 注：`BioCAS` 不在 build_graph venue 分档表内，合并 build 时按默认档计分，如需定档由主线决定。

## 剩余量

- pool9 剩余待核 **32 篇**（数据行第 137–168 行，含 429 停点第 137 行）。
- 全队列剩余待核约 **1,904 篇**（STATE 口径 2,040 − 136）。DOI 待核清零判据尚差约 1,904 篇；并行新增论文圈（pool18 等）的待核量由主线合并时更新口径。

## 通讯作者探针（第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**无**（只查有无，未读取或记录值）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 11:07 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 字段 3/3 存在、标记 1 人，字段可用（仅探针，未写入数据表，未改动主聊通讯线脚本 `scripts/collect_corresponding.py`，未跑批量）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 62029`（秒；历轮 Reset 口径互不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无 key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行全部 NR、已匹配 0 行；STATE 口径 DOI 匹配 0/6,820）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测 Remaining>0 后再按脚本补采。

## 下一轮起点

- pool9 数据行第 137 行起（余 32 篇），其后各圈与旧池余量（约 1,904 篇口径，主线合并 pool18 后更新）；继续与并行 Crossref 任务错峰、≥6 秒间隔，429 硬停。
