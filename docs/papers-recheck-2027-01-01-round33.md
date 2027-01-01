# 论文逐 DOI 复核（2027-01-01，第三十三轮 / expand33 第 6+7 项）

## 清单口径

- 接第三十二轮（`docs/papers-recheck-2027-01-01-round32.md`）与
  STATE.md：先核旧池 pool4-A 余 4 篇（按
  `docs/papers-pool4-batchA.md` 入选清单「待补」顺序、过滤至
  `data/papers_extra.csv` 主表内，起于
  `10.1109/tvlsi.2020.3042411`、止于
  `10.23919/vlsicircuits52068.2021.9492460`，pool4-A 待核至此
  清零），其后旧队列 pool4-B 前 106 篇（按
  `docs/papers-pool4-batchB.md` 入选清单复核列「待」顺序、过滤
  至主表内共 244 篇，起于 `10.1109/cicc65509.2026.11509582`、
  止于 `10.1109/jssc.2024.3384373`），合计 **110 篇**。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push；
  修正建议见下，供主代理合并时执行（pool 文件与
  papers_extra.csv 同步改）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥3 秒；429 立即硬停、不重试、不换端点。脚本、原始 JSON 与
  日志在 goal hidden_files 的 `expand33_doi_recheck.*`（由
  expand32 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果

- 已核 **110 篇**（pool4-A 4 + pool4-B 106），全部
  HTTP 200，**无 429**、无错误。
  - 年份一致 110/110；作者人数一致 110/110。
  - 标题归一化一致 109/110；余 1 篇为 Crossref 标题带
    `<i>`/`<sub>` 标签的表面差，剥标签后仅空格差异，实为
    同一标题，不修正：pool4-B 第 66 行
    （`10.1109/jssc.2025.3554814`，0.56fmax 下标）。
  - 姓名逐字一致 99/110；其余 11 篇差异均非误录，不修正
    （均 pool4-B）：CSV「Ali M. Niknejad」对 Crossref
    「Ali Niknejad」8 篇（第 25/27/58/61/62/72/76/88 行）、
    CSV「David D. Wentzloff」对 Crossref
    「David Wentzloff」2 篇（第 50/92 行，中间名首字母
    有无，保留仓内 canonical 拼法）；第 104 行
    （`10.1109/jssc.2024.3382933`）CSV
    「Vladimir Stojanovic」对 Crossref
    「Vladimir Stojanović」（重音符号差）。
  - venue 逐篇核 container-title：108/110 标签无误
    （JSSC 20、ISSCC 11、OJ-SSCS 8、ISCAS 8、IMS 7、
    RFIC 6、TCAS-I 6、TMTT 6、CICC 5、SSCL 5、MWSCAS 4、
    TBioCAS 4、TVLSI 3、MWTL 3、TBME 3、TCAS-II 2、
    TPEL 2、VLSI/TIM/TAP/TCAD/DAC 各 1）；2 篇建议修正
    （见下）。

## 修正建议（2 行，合并时改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（2 篇）

Crossref container-title 为「2025 IEEE European Solid-State
Electronics Research Conference (ESSERC)」（DOI 前缀
`10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标
`ESSCIRC` 有误（同 round17–30 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool4-B 第 49 行 | `10.1109/esserc66193.2025.11214063` | ESSCIRC | ESSERC | 2023 |
| pool4-B 第 50 行 | `10.1109/esserc66193.2025.11214028` | ESSCIRC | ESSERC | 2024 |

## 通讯作者探针（expand33 第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只查有无，未打印
  值）。
- OpenAlex 小探针 1 个请求（`works?filter=doi:...` 单 DOI、
  带 mailto）：HTTP **429**，响应头
  `X-RateLimit-Remaining: 0`、`X-RateLimit-Limit: 1000`、
  `Retry-After: 39263` 秒（共享 IP 免费日预算已耗尽，响应
  正文称约 14:04 UTC 重置）。
- 按既定口径未批量补采，未写 `data/corresponding_expand33.csv`，
  不以末位作者冒充通讯作者。通讯作者覆盖率维持
  **0/7,659（0%）**（STATE 口径），距 ≥80% 判据尚差
  6,128 篇；以免费 key 注入或实测 Remaining>0 为准再补采
  （脚本 `scripts/collect_corresponding.py` 已支持
  `OPENALEX_API_KEY` 环境变量）。

## 剩余量与续核点

- pool4-A 待核清零。pool4-B 余 **138 篇**未核，下一续核点
  为 pool4-B 第 107 篇 `10.1109/mwscas60917.2024.10658956`；
  其后 pool5-A/B/C、pool6-B/C 旧队列（见 round4 队列顺序），
  另 pool34 新增 64 篇与 pool35 新增 37 篇待核（STATE 口径）。
- 全队列剩余待核约 **465 篇**（STATE 口径约 575 篇 − 本轮
  已核 110 篇；未含本轮并行新圈净增，合并后由主线更新口径）。
  DOI 待核清零判据尚差约 465 篇（另加并行新圈净增）。
