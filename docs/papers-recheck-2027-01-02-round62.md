# 逐 DOI 复核第六十二轮（10/95 篇，429 硬停，待核未清零）

日期：2027-01-02。续第六十一轮续核点 pool62 第 21 篇
`10.1109/tvt.2021.3076843`，本轮计划核待核全量 95 篇
（pool62 余 3 篇 + pool63 新增 19 篇 + pool64 新增 73 篇）。
Crossref `works/{doi}` 顺序低频请求（间隔 ≥8.6 秒、polite-pool
mailto），第 11 次请求（pool63 第 8 篇）返回 HTTP 429，按既有
口径硬停、不重试、不换端点绕行。原始响应与脚本存私有工作
目录（不进公开仓）。本轮未直接改任何 CSV/graph/site/stats，
修正候选见下供集成（沿用既有做法：只记录、不擅自改主表）。

## 请求账目

| 项 | 数 |
|---|---|
| Crossref `works/{doi}` 请求 | 11 |
| HTTP 200 | 10 |
| HTTP 429 / 其他错误 | 1 / 0（pool63 第 8 篇，硬停） |
| 请求间隔 | ≥8.6 秒（沿用第六十一轮） |
| OpenAlex 请求 | 0（本轮不批量调用） |

## 逐篇核对结果：已核 10/10 实质一致，修正候选 0 行

标题归一比对 10/10 一致、年份 10/10 一致、作者数 10/10
一致、作者逐字比对 10/10 一致。venue canonical 实质 10/10
一致（VLSI 2、IEEE Sensors Journal 2、ISSCC 2、TVT 1、
ESSCIRC 1、IMS 1、JSSC 1）；其中 2 篇 container 字面与
canonical 关键词表不完全吻合，属映射表缺口而非主表错误，
不列修正候选：pool63 第 1 篇 container 为
「2026 IEEE European Solid-State Electronics Research
Conference (ESSERC)」，与主表 canonical 标签 ESSCIRC 为同一
会议的新名称（ESSERC），主表口径已定 ESSCIRC 不变；
pool63 第 6 篇 container 含排版空格「Solid- State」，
仍为 ISSCC。

| # | DOI | venue | 年 | 作者数 | 标题 | 作者逐字 |
|---|---|---|---|---|---|---|
| pool62-21 | 10.1109/tvt.2021.3076843 | TVT | 2021 | 3 | 一致 | 一致 |
| pool62-22 | 10.1109/vlsitechnologyandcir65830.2026.11577334 | VLSI | 2026 | 8 | 一致 | 一致 |
| pool62-23 | 10.1109/vlsitechnologyandcir65830.2026.11577605 | VLSI | 2026 | 13 | 一致 | 一致 |
| pool63-1 | 10.1109/esserc71398.2026.11782095 | ESSCIRC | 2026 | 3 | 一致 | 一致 |
| pool63-2 | 10.1109/jsen.2024.3355493 | IEEE Sensors Journal | 2024 | 3 | 一致 | 一致 |
| pool63-3 | 10.1109/jsen.2020.3031362 | IEEE Sensors Journal | 2021 | 6 | 一致 | 一致 |
| pool63-4 | 10.1109/ims40360.2025.11103899 | IMS | 2025 | 5 | 一致 | 一致 |
| pool63-5 | 10.1109/isscc49661.2025.10904772 | ISSCC | 2025 | 5 | 一致 | 一致 |
| pool63-6 | 10.1109/isscc42613.2021.9366034 | ISSCC | 2021 | 7 | 一致 | 一致 |
| pool63-7 | 10.1109/jssc.2025.3621280 | JSSC | 2026 | 5 | 一致 | 一致 |

pool62 23 篇至此全部核完（第 1–9 篇第六十轮、第 10–20 篇
第六十一轮、第 21–23 篇本轮）。

## 续核点与存量

- **待核未清零**：本轮计划 95 篇 − 已核 10 篇 = **85 篇**
  （pool63 余 12 篇 + pool64 73 篇）。
- 下一续核点为 pool63 第 8 篇 `10.1109/jssc.2021.3102603`
  （本轮 429 硬停处），下轮从该篇续核，不跳篇；pool63 核完
  后续 pool64 73 篇。
- 附带观察（供机构归属集成参考，详见
  docs/institutions-expand62.md）：本轮 10 篇 Crossref 响应
  中 42/58 个作者位带 affiliation 字符串。

未用 Magpie：DOI 核对为确定性脚本复算，模型线索不作证据；
事实以 Crossref 响应为准。
