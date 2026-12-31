# 论文逐 DOI 复核（2026-12-31，第十二轮 / expand12 第 6+7 项）

## 清单口径

- 接第十一轮（`docs/papers-recheck-2026-12-31-round11.md`）：续核第八圈 `data/papers_pool8.csv` 数据行第 150 行起（行号为数据行序号，不含表头；pool8 共 499 数据行，起点余 350 篇），本轮计划核 180 篇。
- 起点待核沿用 STATE.md 口径约 2,258 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行，请求起始间隔 3.0 秒；429 立即硬停、不重试、不换端点、不绕行。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 缩写映射比对）、年份（Crossref published-print 优先）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修 `data/papers_pool8.csv` 对应行；本轮无此类错误，未改数据表。

## 结果

- 已核 **26 篇**（pool8 数据行第 150–175 行）：
  - 标题归一化一致 26/26。
  - 年份一致 26/26（全部取 published-print）。
  - 作者人数一致 26/26；姓名逐字一致 25/26，1 篇为全名/首字母写法差异（pool8 第 155 行，CSV 写 `Mau-Chung Frank Chang`、Crossref 写 `Mau-Chung F. Chang`），人数与顺序一致，不作不一致计。
  - venue 映射一致 24/26；余 2 篇为本轮映射表未收录缩写、人工核 container-title 实际相符（SSCL = IEEE Solid-State Circuits Letters，pool8 第 157、158 行）。
  - 实质不一致 0 篇，修正 0 处。
- pool8 第 176 行（DOI `10.1109/tcsii.2025.3547342`）请求返回 **429**（2026-12-31 09:07 UTC，无 Retry-After 头），按护栏立即硬停（本轮 429 共 1 次），未重试、未绕行。注：3.0 秒间隔下仅第 27 个请求即触发 429，早于上轮第 178 个请求，疑与并行子任务同 IP 共用 Crossref 额度有关；下一轮建议错峰。
- pool8 剩余待核 **324 篇**（数据行第 176–499 行）；本轮计划 180 篇中未及 154 篇。
- 全队列剩余待核约 **2,232 篇**（STATE 口径 2,258 − 26）。DOI 待核清零判据尚差约 2,232 篇；并行新增论文圈的待核量由主线合并时更新 STATE 口径。

## 通讯作者探针（第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**无**（只查有无，未读取或记录值）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 09:07 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 字段可用（探针篇通讯作者 1 人；仅探针，未写入数据表）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 75489`（秒，约 21 小时）。即共享额度仍为 0，单篇探针可达不等于批量可用；按护栏未批量刷、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行、已匹配 0 行；STATE 口径 DOI 匹配 0/6,601）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或共享额度重置后实测 Remaining>0 再补采。

## 下一轮起点

- pool8 数据行第 176 行起（余 324 篇），其后各圈与旧池余量；建议与并行 Crossref 任务错峰。
