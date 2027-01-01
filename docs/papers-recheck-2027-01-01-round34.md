# 论文逐 DOI 复核（2027-01-01，第三十四轮 / expand34 第 6+7 项）

## 清单口径

- 接第三十三轮（`docs/papers-recheck-2027-01-01-round33.md`）与
  STATE.md 续核点：旧队列 pool4-B 第 107–216 篇（按
  `docs/papers-pool4-batchB.md` 入选清单复核列「待」顺序、过滤
  至 `data/papers_extra.csv` 主表内共 244 篇，起于
  `10.1109/mwscas60917.2024.10658956`、止于
  `10.1109/lmwc.2021.3067233`），合计 **110 篇**。
- 本批只写本文件，未改任何 CSV 主表，未 build/commit/push；
  本轮无修正建议（见下）。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带
  mailto（polite pool），顺序请求、未并行，请求起始间隔
  ≥3 秒；429 立即硬停、不重试、不换端点。脚本、原始 JSON 与
  日志在 goal hidden_files 的 `expand34_doi_recheck.*`（由
  expand33 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化（去 HTML 标签/重音/标点、
  µ→u、去 ISSCC session 编号前缀）、venue（container-title
  全称逐篇核对）、年份（published-print 优先）、作者人数与
  姓名逐字比对。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作
  证据）。

## 结果

- 已核 **110 篇**（pool4-B 第 107–216 篇），全部
  HTTP 200，**无 429**、无错误。
  - 年份一致 110/110；作者人数一致 110/110。
  - 标题归一化一致 108/110；余 2 篇为 Crossref 标题带
    `<sub>`/`<sup>` 标签的表面差，剥标签后仅空格差异，实为
    同一标题，不修正：第 172 行
    （`10.1109/lmwc.2022.3161979`，P<sub>sat,3dB</sub>）、
    第 195 行（`10.1109/esscirc53450.2021.9567768`，
    16mm<sup>2</sup>）。
  - 姓名逐字一致 96/110；其余 14 篇差异均非误录，不修正：
    CSV「Ali M. Niknejad」对 Crossref「Ali Niknejad」7 篇
    （第 109/110/119/149/154/181/200 行）、CSV
    「David D. Wentzloff」对 Crossref「David Wentzloff」
    2 篇（第 111/162 行）、CSV「Seth R. Sanders」对
    Crossref「Seth Sanders」1 篇（第 118 行）、CSV
    「Fred C. Lee」对 Crossref「Fred Lee」1 篇（第 183 行，
    均为中间名首字母有无，保留仓内 canonical 拼法）；CSV
    「Vladimir Stojanovic」对 Crossref
    「Vladimir Stojanović」3 篇（第 113/127/133 行，重音
    符号差）。
  - venue 逐篇核 container-title：**110/110 标签无误**
    （JSSC 14、ISSCC 11、CICC 10、ESSCIRC 8、TPEL/IMS/
    MWTL 各 5、RFIC/TBioCAS/TCAS-II/TMTT/VLSI/DATE/
    ISCAS/TCAS-I 各 4、TCAD/JESTPE 各 3、MWSCAS/SSCL/
    TBME 各 2、TPWRS/EDL/OJ-SSCS/TAP/A-SSCC/
    IEEE Sensors Journal/TIE/ASP-DAC 各 1）。注：本批
    8 篇 ESSCIRC 为 2021–2023 年会议（更名 ESSERC 之前），
    container-title 亦为 ESSCIRC，标签正确、与 round33 的
    2025 年 ESSERC 修正不冲突。

## 修正建议

- **无**（0 行）。本轮无需改 pool 文件与 papers_extra.csv。

## 通讯作者探针（expand34 第 7 项）

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只查有无，未打印
  值）。
- OpenAlex 小探针 1 个请求（`works?filter=doi:...` 单 DOI、
  带 mailto）：HTTP **429**，响应头
  `X-RateLimit-Remaining: 0`、`X-RateLimit-Limit: 1000`、
  `Retry-After: 79422` 秒（共享 IP 免费日预算已耗尽，响应
  正文称约 01:43 UTC 重置）。
- 按既定口径未批量补采，未写 `data/corresponding_expand34.csv`，
  不以末位作者冒充通讯作者。通讯作者覆盖率维持
  **0/7,704（0%）**（STATE 口径），距 ≥80% 判据尚差
  6,164 篇；以免费 key 注入或实测 Remaining>0 为准再补采
  （脚本 `scripts/collect_corresponding.py` 已支持
  `OPENALEX_API_KEY` 环境变量）。

## 剩余量与续核点

- pool4-B 余 **28 篇**未核，下一续核点为 pool4-B 第 217 篇
  `10.1109/lmwc.2021.3067241`；其后 pool5-A/B/C、pool6-B/C
  旧队列（见 round4 队列顺序），另 pool34 新增 64 篇、
  pool35 新增 37 篇与 pool36 新增 45 篇待核（STATE 口径）。
- 全队列剩余待核约 **400 篇**（STATE 口径约 510 篇 − 本轮
  已核 110 篇；未含本轮并行新圈净增，合并后由主线更新口径）。
  DOI 待核清零判据尚差约 400 篇（另加并行新圈净增）。
