# 芯谱论文覆盖第十四圈（18 位薄覆盖学者，Crossref 429 中断）

日期：2026-12-31。本批只写 `data/papers_pool14.csv` 与本文件，未改主表/graph/site，未 build、未 commit/push。原始 Crossref 响应与脚本存 goal hidden_files 的 `pool14-raw/`（不进公开仓）。

## 429 硬停披露（本批关键事实）

Crossref 顺序查询第 2 个请求（首位学者的机构限定补召回）即返回 **429**，按口径立即硬停，未重试、未绕行、未换源。请求账目：计划 18 人 × 2 = 36 请求，实际发出 2 个（1 个 200、1 个 429）。

- 已查：Gabriele Atzeni 主查询（`query.author`，200，rows=1000 全量返回，精确匹配末位位置 139）；其机构限定补召回未查（429 发生在该请求），召回完整性有残余风险。
- 未查：其余 **17 位**全部未查（主查询与补召回均未发出）。17 位名单不写入本文件——选人规则排除 `docs/papers-pool*.md` 全文出现过的姓名，未查者若写入将被下一圈误排除；名单存 goal hidden_files `pool14-raw/selection.json`，下一圈应优先续查这 17 位 + Gabriele Atzeni 的机构补召回。

## 选人

避开前十三圈（`docs/papers-pool*.md` 全文出现过的姓名一律排除）已补学者，按库内薄覆盖（入图论文 2–16 篇、有简介、图内 last_year ≥2024）选 18 位，覆盖十二领域（pll/analog/rf/rfic/rfid/trx/adc/power/serdes/digital/eda/device）。候选池 202 位（口径同上且有机构锚）。

| 学者 | 主领域 | 机构（消歧锚） | 补前入图篇数 | 本批净增 |
|---|---|---|---:|---:|
| Gabriele Atzeni | analog/pll/rf/rfic | ETH Zürich | 11 | 8（仅主查询） |
| 其余 17 位 | 覆盖 adc/power/serdes/trx/digital/eda/device/rfid 等 | 见 selection.json | 4–16 | 未查（429） |

合计净增 **8 篇**（唯一 DOI，全部来自 Gabriele Atzeni 主查询）。

## 方法与口径

- Crossref `api.crossref.org/works` 顺序查询、未并行，带 polite-pool `mailto` 参数且 User-Agent 含 mailto，间隔 6 秒；`filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000。
- venue 口径同第十三圈：`docs/data-model.md` 六档 T1–T4 + 专题 Transactions（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）；T5/T6 不入。container 归一优先序同第十三圈（A-SSCC 先于 ISSCC、ASP-DAC/DATE 先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TVLSI 先于 VLSI、GLSVLSI/VLSI Design/ISVLSI 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal；TCSVT/TCASAI 归 TCSI）。
- 年份取 published-print（无则 published-online/issued），限 2021–2026。目标作者 given+family 精确匹配；入 CSV 用图内 canonical 名。排除 editorial/tutorial/session overview/correction 等非研究条目（本批已查部分 0 篇此类）。
- 消歧逐篇核机构署名+合著圈：8 篇中机构署名与 ETH Zürich 锚一致 5 篇、无署名但图内合著圈命中 3 篇（合著 Alessandro Novello 等 ETH 组核心成员，末位均为 Taekwang Jang），同名/存疑剔除 0 篇。
- 查重对照全部既有 `data/papers*.csv`（含 papers_extra 与 pool1–13 各批次）+ `data/graph.json` papers：DOI 集合 6,534、归一标题 6,600（去 ISSCC session 编号前缀）；已查 venue 候选 12 篇，其中已有 4 篇剔除（DOI 命中 4、仅标题命中 0），净增 8 篇。写盘后复查：与既有 DOI 重叠 0、归一标题重叠 0、批次内 DOI 无重复；模糊标题查重（token Jaccard ≥0.75）命中 0。
- topic 沿用主表 10 类标题关键词口径（wireline/optical → PLL → transceiver/RF → sensor/reference → ADC/DAC → power → VCO/oscillator → digital/EDA → device → analog/mixed-signal），未逐篇人工校订。
- Magpie 选人线索：research 组 1 次调用，实际模型 `auto/deepseek-v4-pro`，token 合计 4,359；提示 Zhen Li、Tong Zhang、Sayan Kumar 等同名风险高、须严格署名+合著圈消歧（该 3 位本批未查，下一圈续查时适用）。模型线索不作证据，事实以 Crossref 公开元数据人工核对为准。

## 分布（仅已查 8 篇）

- venue：VLSI 3、SSCL 2、ISSCC 1、JSSC 1、TCAS-I 1。
- 年份：2024 1、2023 1、2022 2、2021 4。
- topic：power 6、transceiver/RF 2。

## 复核与漏检披露

- **429 硬停，未查 17 位 + Gabriele Atzeni 机构补召回 1 项**，下一圈优先续查，不得以本批 8 篇冒充整圈完成。
- 逐 DOI 复核：本批未做抽样复核；8 篇字段来自 Crossref 检索 API 注册库记录，evidence_url = DOI 公开页；合并入主表前建议补逐 DOI 复核，不一致者剔除。
- Gabriele Atzeni 主查询精确匹配末位位置 139，截断风险低；但机构补召回缺失，仍可能漏召回署名变体篇目。
