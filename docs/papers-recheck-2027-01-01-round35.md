# 论文逐 DOI 复核（2027-01-01，第三十五轮 / expand35 第 6 项）

## 清单口径

- 接第三十四轮（`docs/papers-recheck-2027-01-01-round34.md`）与
  STATE.md 续核点：旧队列 pool4-B 余 28 篇（第 217–244 篇，按
  `docs/papers-pool4-batchB.md` 入选清单复核列「待」顺序、过滤
  至 `data/papers_extra.csv` 主表内共 244 篇，起于
  `10.1109/lmwc.2021.3067241`、止于
  `10.23919/vlsicircuits52068.2021.9492382`，pool4-B 待核至此
  清零）；余量不足 110 篇，顺延旧队列 pool5-A 前 82 篇（按
  `docs/papers-pool5-batchA.md` 入选清单复核列「待」顺序、过滤
  至主表内共 182 篇，起于 `10.1109/cicc65509.2026.11509616`、
  止于 `10.1109/jssc.2023.3268238`），合计 **110 篇**
  （pool4-B 28 + pool5-A 82）。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push；
  修正建议见下，供主代理合并时执行（pool 文件与
  papers_extra.csv 同步改）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥3 秒；429 立即硬停、不重试、不换端点。脚本、原始 JSON 与
  日志在 goal hidden_files 的 `expand35_doi_recheck.*`（由
  expand34 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果

- 已核 **110 篇**（pool4-B 28 + pool5-A 82），全部
  HTTP 200，**无 429**、无错误。
  - 标题归一化一致 110/110；年份一致 110/110；作者人数
    一致 110/110。
  - 姓名逐字一致 97/110；其余 13 篇差异均非误录，不修正：
    CSV「Ali M. Niknejad」对 Crossref「Ali Niknejad」2 篇
    （pool4-B 第 221/227 行）、CSV「Fred C. Lee」对 Crossref
    「Fred Lee」1 篇（pool4-B 第 242 行，均为中间名首字母
    有无，保留仓内 canonical 拼法）；CSV「Jason Thaine
    Stauth」对 Crossref「Jason Stauth」1 篇（pool5-A 第 7 行）
    与「Jason T. Stauth」5 篇（pool5-A 第 10/21/43/70/82 行，
    中间名展开/缩写，保留仓内 canonical）；CSV「Nereo
    Markulic」对 Crossref「Nereo Markulić」2 篇（pool5-A
    第 5/64 行，重音符号差）；CSV「Rezwan A. Rasul」对
    Crossref「Rezwan A Rasul」1 篇（pool5-A 第 76 行，句点
    有无）；CSV「Il-Min Yi」对 Crossref「Ii-Min Yi」1 篇
    （pool5-A 第 42 行，`10.1109/a-sscc60305.2024.10848606`，
    仓内 bios 以 Il-Min Yi 为 canonical 且有公开页证据，
    疑 Crossref 拼写差，保留不改，合并时可再核）。
  - venue 逐篇核 container-title：100/110 标签无误
    （JSSC 12、ISSCC 10、SSCL 9、TCAS-I/VLSI 各 8、
    RFIC/TMTT 各 7、CICC 6、TCAS-II/TPEL/ISCAS 各 5、
    ESSCIRC 3（均为 2023 年，更名前）、MWTL/OJ-SSCS
    各 3、TBME/TBioCAS/IMS 各 2、Nature Electronics/
    TED/A-SSCC 各 1）；10 篇建议修正（见下）。

## 修正建议（10 行，合并时改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（10 篇）

Crossref container-title 为「2024/2025/2026 IEEE European
Solid-State Electronics Research Conference (ESSERC)」（DOI
前缀 `10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV
原标 `ESSCIRC` 有误（同 round17–30、33 同类修正口径；本批
另 3 篇 2023 年 ESSCIRC 标签正确、不改）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool5-A 第 2 行 | `10.1109/esserc71398.2026.11782102` | ESSCIRC | ESSERC | 2220 |
| pool5-A 第 3 行 | `10.1109/esserc71398.2026.11781980` | ESSCIRC | ESSERC | 2221 |
| pool5-A 第 4 行 | `10.1109/esserc71398.2026.11782060` | ESSCIRC | ESSERC | 2222 |
| pool5-A 第 22 行 | `10.1109/esserc66193.2025.11214097` | ESSCIRC | ESSERC | 2240 |
| pool5-A 第 23 行 | `10.1109/esserc66193.2025.11214117` | ESSCIRC | ESSERC | 2241 |
| pool5-A 第 24 行 | `10.1109/esserc66193.2025.11213990` | ESSCIRC | ESSERC | 2242 |
| pool5-A 第 44 行 | `10.1109/esserc62670.2024.10719582` | ESSCIRC | ESSERC | 2261 |
| pool5-A 第 45 行 | `10.1109/esserc62670.2024.10719553` | ESSCIRC | ESSERC | 2262 |
| pool5-A 第 46 行 | `10.1109/esserc62670.2024.10719560` | ESSCIRC | ESSERC | 2263 |
| pool5-A 第 47 行 | `10.1109/esserc62670.2024.10719544` | ESSCIRC | ESSERC | 2264 |

## 剩余量与续核点

- pool4-B 待核清零。pool5-A 余 **100 篇**未核，下一续核点
  为 pool5-A 第 83 篇 `10.1109/jssc.2022.3226489`；其后
  pool5-B/C、pool6-B/C 旧队列（见 round4 队列顺序），另
  pool34 新增 64 篇、pool35 新增 37 篇、pool36 新增 45 篇
  与 pool37 新增 23 篇待核（STATE 口径）。
- 全队列剩余待核约 **313 篇**（STATE 口径约 423 篇 − 本轮
  已核 110 篇；未含本轮并行新圈净增，合并后由主线更新口径）。
  注：按旧队列分段清单计余量为 pool5-A 100 + pool5-B 334 +
  pool5-C 120 + pool6-B 151 + pool6-C 45 = 750 篇，与 STATE
  总量口径不一致，合并时请主线复核口径。DOI 待核清零判据
  尚差约 313 篇（STATE 口径，另加并行新圈净增）。

## 合并注（Expand35 合并时）

上列 10 条 ESSCIRC → ESSERC 修正建议**未采纳**：仓内 venue canonical
为 ESSCIRC（`scripts/build_graph.py` 将 esserc 归一为 ESSCIRC 计档，
pool 批次口径亦为「ESSERC 归 ESSCIRC」），单改 10 条会与主表其余
130 篇 2024–2026 年 ESSCIRC 标签不一致。合并时反向将主表
`data/papers_extra.csv` 中 34 行 ESSERC 标签统一归一为 ESSCIRC，
全表该会标签一致；批次 pool 文件保留历史原样（构建只读主表）。
