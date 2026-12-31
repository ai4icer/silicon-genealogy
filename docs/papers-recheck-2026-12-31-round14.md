# 论文逐 DOI 复核（2026-12-31，第十四轮 / expand14 第 6+7 项）

## 清单口径

- 接第十三轮（`docs/papers-recheck-2026-12-31-round13.md`）：续核第八圈 `data/papers_pool8.csv` 数据行第 356 行起（行号为数据行序号，不含表头；pool8 共 499 数据行，起点余 144 篇），本轮计划核 144 篇。
- 起点待核沿用第十三轮口径约 2,052 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto（polite pool），顺序请求、未并行；为与并行 pool17 子任务错峰，先延迟 3 分钟启动（请求段自 2026-12-31 10:17 UTC 起），请求起始间隔 6.0 秒；429 立即硬停、不重试、不换端点、不绕行。
- 对照 CSV 同 DOI 行，核对标题归一化（实体解码、剥 HTML 标签、标点/大小写/重音、µ→u、去 ISSCC session 编号前缀）、venue（Crossref container-title 与 CSV venue 逐篇人工核对全称，不只靠缩写映射）、年份（Crossref published-print 优先）、作者人数与姓名（逐字 + 忽略中间名首字母的宽松比对两档）。
- 本轮未用 Magpie：逐 DOI 核查是确定性 API 对照，模型线索不作证据，引入模型无增益。
- 发现 venue 标签错误直接修 `data/papers_pool8.csv` 对应行（见下，9 处）。

## 结果

- 已核 **144 篇**（pool8 数据行第 356–499 行），计划量全数完成，**未触发 429**（错峰延迟 + 6 秒间隔生效）。
  - 标题归一化一致 144/144。
  - 年份一致 144/144（全部取 published-print）。
  - 作者人数一致 144/144；姓名逐字一致 141/144，宽松一致 144/144。余 3 篇仅中间名首字母写法差异（第 419 行 CSV `Ronald Dreslinski` 对 Crossref `Ronald G. Dreslinski`；第 439 行 CSV `Anne-Johan Annema` 对 Crossref `A. J. Annema`；第 490 行 CSV `Yogesh Singh Chauhan` 对 Crossref `Yogesh S. Chauhan`），人数与顺序一致，不作不一致计、不改表。
  - venue 逐篇核 container-title：135/144 标签无误（其中 14 篇 MWTL 均为更名前旧刊名 IEEE Microwave and Wireless Components Letters、5 篇 ESSCIRC 为 2021/2022 年会议原名，均与标签相符）；9 篇实质误标，已修正（见下）。
  - 实质不一致 9 篇，修正 9 处。

## 修正披露（data/papers_pool8.csv，9 行）

- 数据行第 393、394 行 DOI `10.1109/biocas54905.2022.9948567`、`10.1109/biocas54905.2022.9948626`，第 473、475 行 DOI `10.1109/biocas49922.2021.9644963`、`10.1109/biocas49922.2021.9644946`：Crossref container-title 均为「IEEE Biomedical Circuits and Systems Conference (BioCAS)」（2022/2021），属 BioCAS 会议论文，CSV 原标 `TBioCAS`（期刊）有误，已改为 `BioCAS`（与第十三轮同类修正一致）。
- 数据行第 359、427 行 DOI `10.1109/vlsi-soc57769.2023.10321854`、`10.1109/vlsi-soc54400.2022.9939626`：container-title 为「IFIP/IEEE International Conference on Very Large Scale Integration (VLSI-SoC)」（2023/2022），属 VLSI-SoC 会议论文，CSV 原标 `TVLSI`（期刊）有误，已改为 `VLSI-SoC`。
- 数据行第 449、451 行 DOI `10.1109/imarc49196.2021.9714648`、`10.1109/imarc49196.2021.9714564`：container-title 为「2021 IEEE MTT-S International Microwave and RF Conference (IMARC)」，属 IMARC 会议论文，CSV 原标 `IMS` 有误，已改为 `IMARC`。
- 数据行第 499 行 DOI `10.1109/vlsi-dat52063.2021.9427353`：container-title 为「2021 International Symposium on VLSI Design, Automation and Test (VLSI-DAT)」，属 VLSI-DAT 会议论文，CSV 原标 `VLSI`（VLSI Technology and Circuits 研讨会）有误，已改为 `VLSI-DAT`。
- 注：`BioCAS`、`VLSI-SoC`、`IMARC`、`VLSI-DAT` 均不在 build_graph venue 分档表内，合并 build 时按默认档计分，如需定档由主线决定。

## 剩余量

- pool8 剩余待核 **0 篇**（499/499 已核完）。
- 全队列剩余待核约 **1,908 篇**（第十三轮口径 2,052 − 144）。DOI 待核清零判据尚差约 1,908 篇；并行新增论文圈（pool17 等）的待核量由主线合并时更新口径。

## 通讯作者探针（第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**无**（只查有无，未读取或记录值）。
- 单篇探针：`GET api.openalex.org/works/doi:10.1109/jssc.2025.3561578`（2026-12-31 10:33 UTC）返回 **200**，`authorships` 3 条、`is_corresponding` 标记 1 人，字段可用（仅探针，未写入数据表，未改动主聊通讯线脚本 `scripts/collect_corresponding.py`）。
- 响应头额度：`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Reset: 70371`（秒；历轮 Reset 口径互不一致，不据此断言重置时刻）。共享批量预算仍为 0 且无 key，按护栏未跑批量补采、未拿末位作者冒充通讯作者。
- 通讯作者覆盖率维持 **0**（`data/corresponding.csv` 2,863 行全部 NR、已匹配 0 行）。距「通讯作者覆盖率 ≥80%」判据仍差全部，待免费 key 注入或探针实测 Remaining>0 后再按脚本补采。

## 下一轮起点

- pool8 已核完；下一轮转其后各圈与旧池余量（约 1,908 篇口径，主线合并 pool17 后更新）；继续与并行 Crossref 任务错峰、6 秒间隔。
