# TRX 批次 B 核查日志（欧洲无线/毫米波 TRX 活跃组）

日期：2026-12-30。基线 commit `3e6139b`（5317 学者 / 2305 师承边）。本批次只写批次文件，未合并、未改主数据、未推送。

## 产出

| 文件 | 行数（不含表头） |
|---|---|
| `data/advisor_edges_trx_batchB.csv` | 105 |
| `data/bios_trx_batchB.csv` | 16 |
| `data/name_zh_trx_batchB.csv` | 1 |
| `data/field_tags_trx_batchB.csv` | 110（全部为新标签 `trx`） |

校验：与 `data/advisor_edges.csv` 按 (student, advisor) 查重 0 重复；批次内 0 重复；evidence_url 全非空；relation_type 仅 phd/co-advised；confidence 全 L1、status 全 verified。`trx` 为本批次新引入的 field 标签（主表此前无此值）。

## 入边按组（105 条）

### KU Leuven — Reynaert / Steyaert（22 条）
- 活跃证据：Reynaert MICAS 页载指导 20+ 博士、19 篇 ISSCC、毫米波/太赫兹收发机与 RF PA；2024 Bell Labs Prize（THz sensing）。Steyaert 2024-10 退休（院长 2012–2020），指导 64 名毕业博士但无公开整表。
- Reynaert 毕业生整表 17 条：其研究页 “Graduated Ph.D. Students” 逐条姓名+年月+论文题（2011–2018，含赵涤燹 Dixian Zhao、李连鸣 Lianming Li，二人中文名/简介主表已有，未重复）。
- Lianming Li–Steyaert co-advised 1 条：东南大学课程页明载「师从 Michiel Steyaert 教授及 Patrick Reynaert 教授」。
- Steyaert 早期学生 4 条：imec 文章自述 Craninckx/Crols/Borremans/Janssens 为 1990 年代 Steyaert 指导的博士生；仅 Craninckx 年份（1997）有据，其余年份留空。

### TU Delft — de Vreede / Alavi（9 条）
- 活跃证据：DISRUPT ERC Synergy 全数字发射机（de Vreede/Alavi/Babaie + UCD）；2024–2025 JSSC/TMTT 毫米波 Doherty PA 多篇。Serdijn（生物医学）/Makinwa（传感器）主表已有 4/11 边，本批次不扩，仅补 trx 标签。
- 论文仓/ELCA 页 Promotor/Copromotor 明文：Beikmirza 2023、Yiyu Shen 2021（各 2 条）、Kumaran 2026（双 promotor，2 条 co-advised）、Alavi–de Vreede co-advised 2014（补主表缺边）、Qureshi–de Vreede（主表已有 Qureshi–Long）、Calvillo-Cortes 2014（双 promotor 2 条）。

### Twente — Nauta / Klumperink（16 条）
- 活跃证据：ICD 组 2025–2026 JSSC mixer-first receiver 多篇；Klumperink IEEE Fellow 2020。
- Research UT 论文记录 Supervisor/Co-Supervisor 字段：Thijssen 2021、Golabi Ghezel Ahmad 2022、Kundur Subramaniyan 2023、Zanen 2023、Purushothaman 2024、Lien 2018、Ghahremani 2020（+Annema）、van Zanten 2025（+van der Zee）。双 Supervisor 者两边均记 co-advised。

### Pavia — Mazzanti / Manstretta / Castello / Svelto（33 条）
- 活跃证据：Svelto 2019/2020 学年起任校长，AIC 实验室现由 Mazzanti 主持；Manstretta/Castello 为微电子实验室 RF/mm-wave TRX 主力。
- 证据为博士学校 Alumni 整表（Student | Tutor | Laboratory），取 Cycle XXIV–XXXVIII 的 TRX 实验室条目；degree_year 页面未逐人给出，留空并在 note 写 Cycle（XXXVI 对应 2024 毕业，已双证）。多 Tutor 者均记 co-advised。传感器方向（Bonizzoni/Malcovati 组）不在本批次，未摘。

### UCD — Anding Zhu（10 条，归属强度已标注）
- 证据为 UCD RF & Microwave Research Group 人员页 “Graduates and Alumni” 整表（PhD 2020–2024 子集），组长为祝安定。**页面未逐人写 supervisor**，每条 note 明写此归属口径，合并时请复核是否接受组级归属。撞名排除：Yang Xu、Meng Li（主表已有同名不同人）未入。

### ETH — Hua Wang / Studer（5 条）
- 任务范围写 Huang，实查 ETH 活跃 TRX 为 Hua Wang（IDEAS，2021 起教授，2025 IEEE Microwave Prize）；Qiuting Huang 未查到近年 TRX 活跃组证据，记查无。Hua Wang 佐治亚理工时期学生 Taiyun Chi/Song Hu/Jong Seok Park/Tso-Wei Li 主表已有边，未重复；新增 ETH 博士论文 Basem Abdelaziz Abdelmagid 2026（supervisor 字段明文，记录标注 in review）。
- Studer：Castañeda、Mirfarshbafan（导师明文，年份留空）+ Studer 本人上行边 2 条（CV 明载双导师 Fichtner/Bölcskei，2009）。

### Lund — Andreani（2 条）
- Mattisson 2021 年自 Ericsson 退休、兼职教授至 2023，非近年活跃组且无 alumni 整表，仅写简介+trx 标签。Andreani 两名学生以博士论文致谢「my supervisor」明文入边（Mahmoud 2017、Andersson 2014）。

## 简介 / 中文名 / trx 标签
- 简介 16 条：缺简介的组长/关键人（Reynaert、de Vreede、Studer、Manstretta、Mattisson、Sjöland、Annema、van der Zee）+ 代表学生 8 名；与主表 bios 查重后写入，field_suggest 均含 trx。
- 中文名仅 1 条新证据：Patrick Reynaert = 帕特克·雷纳尔特（科学网培训班页明载，transliteration）。其余候选（de Vreede/Studer 等）未找到公开中文译名，不猜不自创；赵涤燹、李连鸣、沈羿禹、王华、祝安定主表已有。
- trx 标签 110 人：本批次入边涉及 102 人 + Serdijn/Makinwa/Samori/Levantino/Babaie/Hagelauer/Mattisson/Sjöland。

## 查无整表 / 排除项
- Steyaert 64 名毕业博士无公开整表；Reynaert 本人导师是否为 Steyaert 无明文（仅合著/同组），未入边。Bart Philippe（PhD KU Leuven 2021，与 Reynaert 合著 Springer 书）无 supervisor 明文，合著不入边。
- ETH IDEAS/GEMS 无公开 alumni 整表；在读博士生一律未入边。Dongwon Lee 论文为生物传感器且 Hua Wang 为 examiner 非 supervisor，排除。
- Polimi：Samori 主表已有 2 边、Levantino 已有 13 边，未找到其余毕业生整表，仅补 trx 标签。
- Ulm Ortmanns 方向为连续时间 ΣΔ ADC/生物医学，非 TRX，排除。Erlangen/TUM Hagelauer 无 alumni 整表，仅 trx 标签。Imperial Papavassiliou 现方向 memristor/ReRAM，非近年 TRX，排除。
- imec：Nereo Markulic、Kuba Raczkowski 导师无明文（仅与 Craninckx/Wambacq 合著），未入边；主表已有 imec 相关边 4 条未重复。
- Lund：Tobias Tired 仅 Licentiate 非 PhD；Anders Nejdel 导师未核明文；均未入边。
- 全名未核者按记录原样入边并在 note 标注：S. S. Golabi Ghezel Ahmad、A. Ghahremani、W. Fichtner。
