# 芯谱论文覆盖第六圈批次A（Da Dalt / Jaeha Kim / Reiskarimian / Nauta / Maloberti / Chae）

日期：2026-12-31。本批只写 `data/papers_extra_pool6A.csv` 与本文件，未改主表/graph/site，未 commit/push。

> **未完成警告（合并前必读）**：Crossref 第 1 个请求（Nicola Da Dalt 主查询）即返回 HTTP 429，按任务「429 硬停不重试」规则立即停止，未再发出任何 Crossref 请求，未换端点、未降速续跑。因此本批为**零采集部分结果**：6 位学者主查询均未完成（Da Dalt 查询被限流、其余 5 人未发出），入选 0 篇不代表无论文。CSV 仅表头。补跑须待限流冷却后由新批次重新执行全流程。

## 方法（计划口径，沿用 `docs/papers-pool5-batchA.md`）

- Crossref `api.crossref.org/works` 顺序查询、请求间隔 ≥4.2 秒（脚本设 4.5 秒）、未并行；请求带 polite-pool mailto 参数且 User-Agent 含 mailto。每位先 `query.author=<全名>` + `filter=from-pub-date:2021-01-01,until-pub-date:2026-12-31`，rows=1000；再按易漏 venue 做 `query.author` + `query.container-title` 定向补召回 rows=300。实际发出 1 请求，HTTP 429 硬停，成功 0 请求。
- venue 口径：`docs/data-model.md` 六档中 T1–T4（JSSC/ISSCC/IEDM/Nature Electronics；VLSI/DAC/CICC/ESSCIRC·ESSERC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/JEDS；TPEL/TIE/TVT/TWC/TCOM/TMC/TCSI/ASP-DAC/OJ-SSCS/IEEE Sensors Journal）+ 专题 Transactions 识别段（TSP/TPDS/TAP/TEMC/TNANO/TAES/TGRS/TITS/TSG/TII/TMECH/TUFFC/TNET/TIFS/TKDE/TSE）。T5/T6 不入；container-title 归一时 A-SSCC 优先于 ISSCC、ASP-DAC 优先于 DAC、TCAS-II 先于 TCAS-I、OJ-SSCS/SSCL 先于 JSSC、TBioCAS 只认期刊不认 BioCAS 会议、GLSVLSI/VLSI-TSA 不计 VLSI、MDPI Sensors 不计 IEEE Sensors Journal。
- 年份取 published-print（无则 published/online/issued），限 2021–2026；目标作者精确匹配（given+family，含 Jae-Ha Kim / Young-Cheol Chae 等连字符变体核查）；排除 editorial/guest editorial/tutorial/session overview/correction/erratum 等非研究条目，invited 研究/综述保留。
- 消歧计划逐篇核机构署名+合著圈：Da Dalt（Infineon）、Jaeha Kim（Seoul National University，同名多、须署名/合著圈确证）、Reiskarimian（MIT，早期 Columbia）、Nauta（University of Twente）、Maloberti（University of Pavia）、Chae（Yonsei University）。因硬停，本批无候选可消歧。
- 查重计划对照 `data/papers_extra.csv` + `data/graph.json` papers + 既有 `papers_extra_pool*.csv` 的 DOI 与归一标题（去 ISSCC session 编号前缀）；topic 沿用主表 10 类标题关键词口径。本地基线预查（非候选）：主表 `papers_extra.csv` 中已有目标作者合著 Youngcheol Chae 9 篇、Franco Maloberti 3 篇、Negar Reiskarimian 1 篇，Da Dalt / Jaeha Kim / Nauta 0 篇；补跑时这些应被查重剔除。
- 模型辅助仅作线索，结论以公开元数据核实为准。

## 限流与复核

- 429 情况：**1 次**，且为首请求（Da Dalt 主查询 rows=1000，带 mailto polite pool）。随即硬停，未重试、未换端点；与并行批次共享同一出口是可能原因。
- 逐 DOI 复核：**0/0**（无入选篇目），待复核 **0 篇**；待补跑 6 人全部主查询 + 定向补召回 + 逐 DOI 复核。

## 候选 / 剔除 / 入选

- 候选 0 篇，入选 **0 篇**，剔除 0 篇（均因未采集，非无论文）。
- Nicola Da Dalt：候选 0，入选 0。主查询触发 429，未完成。
- Jaeha Kim：候选 0，入选 0。主查询未发出。
- Negar Reiskarimian：候选 0，入选 0。主查询未发出。
- Bram Nauta：候选 0，入选 0。主查询未发出。
- Franco Maloberti：候选 0，入选 0。主查询未发出。
- Youngcheol Chae：候选 0，入选 0。主查询未发出。
- venue 分布：无。年份分布：无。topic 分布：无。

## 补跑清单（429 冷却后新批次执行）

- 6 人主查询 rows=1000（顺序、间隔 ≥4.2 秒、mailto polite pool）。
- 定向补召回 rows=300：Da Dalt JSSC/ISSCC/ESSCIRC/CICC/TCAS-I/SSCL；Jaeha Kim JSSC/ISSCC/CICC/VLSI/TCAS-I/ESSCIRC/DAC；Reiskarimian JSSC/ISSCC/RFIC/IMS/TMTT/ESSCIRC；Nauta JSSC/ISSCC/ESSCIRC/CICC/TCAS-I/ISCAS；Maloberti JSSC/TCAS-I/TCAS-II/ESSCIRC/ISCAS/SSCL；Chae JSSC/ISSCC/VLSI/CICC/TCAS-I/ESSCIRC/A-SSCC。
- 逐篇机构+合著圈消歧（Jaeha Kim 同名重点）、与主表/graph/既有 pool DOI+归一标题查重、排除非研究条目、入选逐 DOI 复核。
