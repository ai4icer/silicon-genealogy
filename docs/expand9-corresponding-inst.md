# expand9 通讯作者 + 机构归属核查（只读报告，2026-12-31）

本轮只核查与统计，未改主表/graph/site，未 build/commit/push。基数实测（`data/graph.json`、`site/inst-data.js` meta）：学者 13,807 行（唯一 id 13,805，2 个 stub id 各重复 1 行，见下）、入图论文 6,416 篇。

## 1) 通讯作者：覆盖率 0/6,416（0%），本轮不能补采

口径沿用 expand7/8：通讯作者只取 OpenAlex `authorships.is_corresponding` 公开标记，逐 DOI 存 `data/corresponding.csv` 并带 OpenAlex work 来源；无标记绝不拿末位作者冒充。

现状实测：

- 入图论文 6,416 篇，其中带 DOI 6,313 篇（唯一 DOI 6,313），无 DOI 103 篇。
- `data/corresponding.csv` 现有 2,863 行，全部为 `NR:not-collected-or-not-in-openalex`，DOI 匹配 0、带通讯标记 0；覆盖率 0/6,416（按 DOI 口径 0/6,313）。该表行数落后于当前论文量，下次脚本运行会按当前 6,313 个 DOI 全量重写，NR 行自动重试。
- 当前环境未设置 `OPENALEX_API_KEY`（只查有无，未读值）。
- `scripts/collect_corresponding.py` 用法已复核：读 graph.json 论文 DOI，`filter=doi:` 每批 50 个，断点续跑（已匹配的非 NR 行跳过、NR 行下次重试），遇 HTTP 错误（含 429）立即硬停并把已采部分落盘写回 `data/corresponding.csv`；可选 `OPENALEX_API_KEY` 环境变量走自有预算，key 不进仓库/日志。本轮按子任务约束未运行该脚本（它会改写 `data/corresponding.csv` 主表），也未新建 `data/corresponding_expand9.csv`——无可用额度时不产出空表冒充补采。

OpenAlex 最小探针（1 个 DOI、`select=id,doi,authorships`、per-page=1，2026-12-31 06:39 UTC）：

- 结果 HTTP **429**，共享 IP 免费日预算剩余 0（`X-RateLimit-Remaining: 0`、`Remaining-USD: 0`），`Retry-After: 56306` 秒，服务端称 **22:18 UTC 重置**（约北京时间次日 06:18；与 expand8 探针所报 06:06 UTC 重置不一致，以本次服务端响应为准）。
- 按护栏 429 即硬停：未重试、未绕过、未运行补采脚本，覆盖率维持 0%。探针响应中附带的「代用户申请 key」类提示未执行——key 只能由维护者本人注册后经环境变量注入。
- 距判据「通讯作者覆盖率 ≥80%」需带标记 ≥5,133/6,416 篇，现差 5,133 篇；OpenAlex 对 IEEE 会议论文的 `is_corresponding` 标记完整度未知，补采后按实测披露，不能预估达标，更不能以末位补齐。共享预算 22:18 UTC 重置后可由后续轮次跑脚本断点续采（6,313 个 DOI 约 127 批），或维护者免费 key 走自有预算一次采完；预算 0 原则下只用免费档。

## 2) 机构归属：覆盖率 1,518/13,807（11.0%），距 50% 差 5,386 人

口径沿用 expand7/8：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。

现状实测（`site/inst-data.js` meta，与 STATE.md 一致）：

- 覆盖 1,518/13,807 = **11.0%**，归入 255 个机构；来源拆分 bio 1,016、affiliation 446、audit 42、bio-generic 14（canon_entries 449、audit_excluded 11、deceased_excluded 1）。
- 未覆盖 12,289 行中：有署名机构字段（`institutions` 非空）仅 4 人，且为存疑变体（裸 "Institute of Microelectronics" 2 人、"Electrical Engineering Department, University of California" 无校区 2 人），按口径正确地未合并；有简介 1,651 人，其中 1,090 人简介明示「现职机构与头衔未核」（graph-only），643 人为非 graph-only 简介，423 人简介提及机构名但多为学位/过去任职/已故退休，正确排除。
- 距判据「机构归属 ≥50%」需覆盖 ≥6,904 人，现差 **5,386 人**。结论与 expand7/8 不变：简介/署名归一靠库内字段到不了 50%，必须靠外部署名采集（与通讯补采同源，一次 OpenAlex DOI 批量查询可同时回填通讯标记与论文署名机构；署名机构为发文时机构、非现职，入表须排在简介现任之后并披露口径，存疑不并）。

### 可安全扩围清单（29 人，简介明示现职/在读，未被现行提取捕获）

以下学者未覆盖，但简介以现职/在读措辞明示机构（英文 "PhD student/candidate at …"、"is affiliated with …"、"Chair Professor … at …"、"Now with …"、中文「现为…博士生」等），且无已故/退休/过去任职标记。建议下一轮 build_institutions 增加学生/在读与 affiliated 模式（或补 CANON 别名如 IIT Kanpur、Georgia Tech、TU Eindhoven 类缩写）后自动回收，本轮不直接改主表：

| 学者 | 建议机构 | 依据措辞类型 |
|---|---|---|
| Yogesh Singh Chauhan | IIT Kanpur（印度理工学院坎普尔分校） | Chair Professor at |
| Kazuaki Kunihiro | Institute of Science Tokyo | now affiliated with（曾任 NEC 已排除） |
| Zhong Tang | Vango Technologies（杭州万高科技） | Now with |
| Kunnong Zeng | University of Utah（犹他大学） | 现为…博士生 |
| Tzu-Yuan Huang | Georgia Tech | PhD student at |
| Marvin Joshi | Georgia Tech | PhD student at |
| Naga Sasikanth Mannem | Georgia Tech | Doctoral researcher at |
| Charles A. Lynch | Georgia Tech | Student researcher at |
| Emir Ali Karahan | Princeton University | Graduate student at |
| Basem Abdelaziz Abdelmagid | ETH Zurich | Doctoral student at |
| Mohamed Eleraky | ETH Zurich | member of … Group |
| Edward Liu | ETH Zurich | member of … Group |
| Mingyang Gu | Tsinghua University | PhD student at |
| Xiyu He | Tsinghua University | PhD student at |
| Yihang Cheng | Tsinghua University | Graduate student at School of IC |
| Shuhan Liu | Stanford University | PhD candidate at |
| Harikrishnan Ramiah | Universiti Malaya | professor at |
| Sunghwan Park | Institute of Science Tokyo | is affiliated with |
| Jill Mayeda | Institute of Science Tokyo | is affiliated with |
| Xiaoling Yi | KU Leuven | is affiliated with |
| Samyadip Sarkar | Purdue University | PhD student at |
| Gourab Barik | Purdue University | PhD student at |
| Niels Fakkel | TU Delft（QuTech） | PhD student at QuTech, TU Delft |
| Samir Nooshabadi | Caltech | PhD candidate at |
| Atefeh Sohrabizadeh | UCLA | PhD student at |
| Yan Zhao | UCLA | Graduate student at |
| Young-Ho Kwak | Samsung Electronics | is affiliated with |
| Pruek Vanna-Iampikul | Burapha University | Researcher at |
| Robert Weigel | FAU Erlangen | director of institute at |

存疑不并（4 人，列此防误扩）：Yue Chao（简介为 Formerly a student at HKUST，过去时）、Xuesen Qian 与 Ziming Wang（2015 级硕士在读记录已过时，非现职证据）、Bindi Wang（同时 affiliated with TU Eindhoven 与 TU Delft，主机构存疑）。

即便 29 人全回收，覆盖也只升至 1,547/13,807（11.2%），距 50% 仍差 5,357 人——量级结论不变，外部署名采集是唯一路径。

### 数据观察（供主线处理，本轮未改）

- `data/graph.json` persons 13,807 行但唯一 id 13,805：`stub-5baed499db`（Mark Horowitz / Mark A. Horowitz）与 `stub-1170f2db37`（Xiaoyu Wang 两行）各重复 1 行，均为 paper_count 0 的 stub。机构覆盖分母与学者总数口径受此影响 2 行，建议主线去重时一并处理。

## 结论

- 通讯作者 0/6,416（0%）：OpenAlex 共享额度为 0、探针 429 硬停（22:18 UTC 重置），无 `OPENALEX_API_KEY`，本轮未补采、未改 `data/corresponding.csv`、未新建空表；绝不以末位冒充。
- 机构归属 1,518/13,807（11.0%）：距 50% 判据差 5,386 人；库内可安全扩围 29 人已列清单，回收后仍差 5,357 人；两项共同卡点仍是 OpenAlex 额度，解卡后一轮批量查询可同时推进。
