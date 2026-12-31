# 论文逐 DOI 复核（2027-01-01，第二十七轮 / expand27 第 6 项）

## 清单口径

- 接第二十六轮（`docs/papers-recheck-2027-01-01-round26.md`）与 STATE.md：
  起点为 pool29 全部 8 篇、其后 pool19 数据行第 98 行。
- 本轮计划并实际核 135 篇，构成：`data/papers_pool29.csv` 全部 8 篇
  （pool29 至此清零），其后 `data/papers_pool19.csv` 数据行第 98–124 行
  （27 篇，pool19 至此清零），其后 `data/papers_pool20.csv` 全部 68 篇
  （pool20 至此清零），其后 `data/papers_pool21.csv` 数据行第 1–32 行
  （32 篇），四者合计 135 篇。

## 方法

- 逐 DOI 查 Crossref `works/{doi}`，User-Agent 标识仓库并带 mailto
  （polite pool），顺序请求、未并行，请求起始间隔 ≥6.5 秒（脚本设
  6.6 秒）；429 立即硬停、不重试、不换端点。脚本与原始日志在
  `~/workspace/goals/silicon-genealogy-mvp/hidden_files/expand27_doi_recheck.*`
  （由 expand26 脚本适配）。
- 对照 CSV 同 DOI 行核标题归一化、venue（container-title 全称逐篇
  核对）、年份（published-print 优先）、作者人数与姓名逐字比对。
- 本轮只记录修正建议，**未直接改 papers 文件**，由主合并时统一改
  （pool 文件与 `data/papers_extra.csv` 同步）。
- 未用 Magpie 做逐 DOI 核查（确定性 API 对照，模型线索不作证据）。

## 结果

- 已核 **135 篇**，全部 200，**无 429**、无错误。
  - 标题一致 135/135；年份一致 135/135；作者人数一致 135/135。
  - 姓名逐字一致 133/135；其余 2 篇差异均非误录，不修正：
    pool29 第 4 行 CSV「Chunbing Guo」对 Crossref「Chun-Bing Guo」
    （连字符写法差异）；pool19 第 111 行 CSV 同名消歧后缀
    「Jiaxin Liu (UESTC)」对 Crossref「Jiaxin Liu」（有意消歧标注，
    同 round26 口径）。
  - venue 逐篇核 container-title：112/135 标签无误（含 1 篇 MWTL
    container-title 为现刊名 IEEE Microwave and Wireless Technology
    Letters、3 篇 ESSCIRC 2021/2023 旧名相符、8 篇 TBioCAS 期刊
    container-title 为 IEEE Transactions on Biomedical Circuits and
    Systems）；23 篇建议修正（见下）。

## 修正建议（23 行，主合并时改 pool 文件与 papers_extra.csv 同步）

### ESSCIRC → ESSERC（4 篇，pool20 第 8–11 行）

Crossref container-title 为「2024/2025/2026 IEEE European Solid-State
Electronics Research Conference (ESSERC)」（DOI 前缀
`10.1109/esserc...`），会议 2024 年起更名 ESSERC，CSV 原标 `ESSCIRC`
有误（同 round17/19/20/22/23/25/26 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool20 第 8 行 | `10.1109/esserc71398.2026.11782072` | ESSCIRC | ESSERC | 5762 |
| pool20 第 9 行 | `10.1109/esserc71398.2026.11781985` | ESSCIRC | ESSERC | 5763 |
| pool20 第 10 行 | `10.1109/esserc66193.2025.11214110` | ESSCIRC | ESSERC | 5764 |
| pool20 第 11 行 | `10.1109/esserc62670.2024.10719429` | ESSCIRC | ESSERC | 5765 |

### TBioCAS → BioCAS（15 篇，pool20 第 38–40、42–44、48–49、51–53、55–58 行）

Crossref container-title 为「2022–2026 IEEE Biomedical Circuits and
Systems Conference (BioCAS)」（DOI 前缀 `10.1109/biocas...`），属
BioCAS 会议论文，CSV 原标 `TBioCAS`（期刊）有误（同 round11/13/14/15/
18/21 同类修正口径）。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool20 第 38 行 | `10.1109/biocas72595.2026.11835723` | TBioCAS | BioCAS | 5792 |
| pool20 第 39 行 | `10.1109/biocas72595.2026.11835727` | TBioCAS | BioCAS | 5793 |
| pool20 第 40 行 | `10.1109/biocas72595.2026.11835421` | TBioCAS | BioCAS | 5794 |
| pool20 第 42 行 | `10.1109/biocas67066.2025.00025` | TBioCAS | BioCAS | 5796 |
| pool20 第 43 行 | `10.1109/biocas61083.2024.10798161` | TBioCAS | BioCAS | 5797 |
| pool20 第 44 行 | `10.1109/biocas61083.2024.10798305` | TBioCAS | BioCAS | 5798 |
| pool20 第 48 行 | `10.1109/biocas58349.2023.10388732` | TBioCAS | BioCAS | 5802 |
| pool20 第 49 行 | `10.1109/biocas58349.2023.10389111` | TBioCAS | BioCAS | 5803 |
| pool20 第 51 行 | `10.1109/biocas58349.2023.10388818` | TBioCAS | BioCAS | 5805 |
| pool20 第 52 行 | `10.1109/biocas58349.2023.10388528` | TBioCAS | BioCAS | 5806 |
| pool20 第 53 行 | `10.1109/biocas58349.2023.10388760` | TBioCAS | BioCAS | 5807 |
| pool20 第 55 行 | `10.1109/biocas58349.2023.10389127` | TBioCAS | BioCAS | 5809 |
| pool20 第 56 行 | `10.1109/biocas58349.2023.10388570` | TBioCAS | BioCAS | 5810 |
| pool20 第 57 行 | `10.1109/biocas54905.2022.9948655` | TBioCAS | BioCAS | 5811 |
| pool20 第 58 行 | `10.1109/biocas54905.2022.9948669` | TBioCAS | BioCAS | 5812 |

### TCSI → TCASAI（4 篇，pool20 第 64–67 行，标签统一建议）

Crossref container-title 为「IEEE Transactions on Circuits and Systems
for Artificial Intelligence」（DOI 前缀 `10.1109/tcasai...`），与 pool21
第 24 行同刊已用标签 `TCASAI` 不一致；建议统一为 `TCASAI`，避免同刊
双标签。是否统一由主合并决定。

| pool 行 | DOI | 旧 | 新 | papers_extra 数据行 |
|---|---|---|---|---|
| pool20 第 64 行 | `10.1109/tcasai.2025.3596210` | TCSI | TCASAI | 5818 |
| pool20 第 65 行 | `10.1109/tcasai.2026.3757112` | TCSI | TCASAI | 5819 |
| pool20 第 66 行 | `10.1109/tcasai.2026.3746180` | TCSI | TCASAI | 5820 |
| pool20 第 67 行 | `10.1109/tcasai.2024.3502573` | TCSI | TCASAI | 5821 |

- 注：`ESSERC`、`BioCAS` 不在 build_graph venue 分档表内，合并 build
  时按默认档计分，定档由主线决定（同 round15–26 同类）。

## 通讯作者 OpenAlex 探针（expand27 第 7 项）

- 本轮仅探针 1 次（`GET https://api.openalex.org/works?per-page=1`）：
  环境变量 `OPENALEX_API_KEY` **未设置**（未打印任何 key 值）；响应
  **429**，`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining: 0`、
  `Retry-After: 24321`（约 6.8 小时，免费共享 IP 日预算耗尽）。
- Remaining=0，按口径不批量采集、不绕限流；通讯作者覆盖率维持现状
  （STATE.md 口径通讯榜覆盖仍 0%，不拿末位冒充），判据 ≥80% 仍差
  80 个百分点，依赖 Hill 注册免费 key 后回补。

## 剩余量

- pool29、pool19、pool20 待核清零；pool21 剩余待核 1 篇（数据行
  第 33 行），其后 pool22 起各圈与旧池余量。下一轮起点为 pool21
  第 33 行；若 pool30 新圈已合并入队，按既定口径先核 pool30 全部、
  再续 pool21 第 33 行。
- 全队列剩余待核约 **749 篇**（round26 剩余约 876 篇不含 pool29，
  本轮核 pool29 外 127 篇，876 − 127 = 749）。DOI 待核清零判据尚差
  约 749 篇。
