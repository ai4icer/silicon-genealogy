# 论文逐 DOI 复核（2026-12-31，第十三轮 / expand13 第 6+7 项）

## 清单口径

- 接第十二轮（`docs/papers-recheck-2026-12-31-round12.md`）：续核第八圈 `data/papers_pool8.csv` 数据行第 176 行起（行号为数据行序号，不含表头；pool8 共 499 数据行，起点余 324 篇），本轮计划核 180 篇。
- 起点待核沿用 STATE.md 口径约 2,232 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行；为与并行 pool16 子任务错峰（上轮同 IP 共用额度第 27 个请求即 429），先做准备统计并延迟 4 分钟启动，请求起始间隔 6.0 秒；429 立即硬停、不重试、不换端点、不绕行。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 缩写映射比对）、年份（Crossref published-print 优先）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修 `data/papers_pool8.csv` 对应行（见下，2 处）。

## 结果

- 已核 **180 篇**（pool8 数据行第 176–355 行），计划量全数完成，**未触发 429**（错峰 + 6 秒间隔生效；上轮 3 秒间隔并行时第 27 个请求即 429）。
  - 标题归一化一致 176/180；余 4 篇（第 225、315、327、350 行）仅 Crossref 标题含 `<sub>`/`<sup>` 标记、剥标签后多出空格（如 `V<sub>RMS</sub>` 对 CSV `VRMS`），人工核对为同一标题，实质一致 180/180。
  - 年份一致 180/180（全部取 published-print）。
  - 作者人数一致 180/180；姓名逐字一致 176/180，宽松一致 179/180（第 214、218、255 行仅中间名首字母写法差异）；余 1 篇第 186 行 CSV 写 `Qun Jane Gu`、Crossref 写 `Qun Gu`，人数与顺序一致，为姓名写法差异，不作不一致计、不改表（CSV 全名更完整）。
  - venue 映射一致 158/180；余 22 篇人工核 container-title：
    - 18 篇 MWTL：期刊 2023 年更名为 IEEE Microwave and Wireless Technology Letters（原 Microwave and Wireless Components Letters），缩写 MWTL 不变，标签无误，不改。
    - 2 篇 ESSCIRC（第 202、203 行）：2024 年会议更名 ESSERC（European Solid-State Electronics Research Conference），仓库口径以 ESSCIRC 为该会议族规范标签（`scripts/build_graph.py` 亦将 esserc 归一为 ESSCIRC），不改。
    - 2 篇实质误标，已修正（见下）。
  - 实质不一致 2 篇，修正 2 处。

## 修正披露（data/papers_pool8.csv，2 行）

- 数据行第 326 行 DOI `10.1109/biocas58349.2023.10388628`、第 327 行 DOI `10.1109/biocas58349.2023.10389165`：Crossref container-title 均为「2023 IEEE Biomedical Circuits and Systems Conference (BioCAS)」，属 BioCAS 会议论文，CSV 原标 `TBioCAS`（期刊）有误，已改为 `BioCAS`（该标签在其他 pool 已有使用）。注：`BioCAS` 不在 build_graph venue 分档表内，合并 build 时按默认档计分，如需定档由主线决定。

## 剩余量

- pool8 剩余待核 **144 篇**（数据行第 356–499 行）。
- 全队列剩余待核约 **2,052 篇**（STATE 口径 2,232 − 180）。DOI 待核清零判据尚差约 2,052 篇；并行新增论文圈的待核量由主线合并时更新 STATE 口径。

## 通讯作者探针（第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**无**（只查有无，未读取或记录值）。
- 已读 `scripts/collect_corresponding.py` 与 `docs/expand11-corresponding-inst.md`：脚本按 `filter=doi:` 每批 50 个补采 `authorships.is_corresponding`，断点续跑、遇 HTTP 错误硬停落盘；无 key 时走共享额度。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 09:42 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 标记 1 人，字段可用（仅探针，未写入数据表）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 52024`（秒，约 14.4 小时；历轮 Reset 口径互不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无 key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行全部 NR、已匹配 0 行；STATE 口径 DOI 匹配 0/6,689）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测 Remaining>0 后再按脚本补采。

## 下一轮起点

- pool8 数据行第 356 行起（余 144 篇），其后各圈与旧池余量；继续与并行 Crossref 任务错峰、6 秒间隔。
