# expand11 通讯作者 + 机构归属核查（只读报告，2026-12-31）

本轮只核查与统计，未改主表/graph/site，未 build/commit/push，未运行 `scripts/collect_corresponding.py`，`data/corresponding.csv` 未更新。基数实测（`data/graph.json`、`site/inst-data.js` meta，HEAD `b4ed26d` 后、expand11 并行分项落盘前口径）：学者 14,420 行（唯一 id 14,418，2 个 stub id 各重复 1 行，与 expand9/10 同）、入图论文 6,593 篇。本轮未用 Magpie：均为确定性统计与单次 API 探针，模型线索不作证据。

## 1) 通讯作者：覆盖率 0/6,593（0%），无 key、共享批量预算仍为 0

口径沿用 expand7/8/9/10：通讯作者只取 OpenAlex `authorships.is_corresponding` 公开标记，逐 DOI 存 `data/corresponding.csv` 并带 OpenAlex work 来源；无标记绝不拿末位作者冒充。

现状实测：

- 入图论文 6,593 篇，其中带 DOI 6,490 篇（唯一 DOI 6,490），无 DOI 103 篇。
- `data/corresponding.csv` 现有 2,863 行，全部为 `NR:not-collected-or-not-in-openalex`，非 NR 0 行、带通讯标记 0；覆盖率 0/6,593（按 DOI 口径 0/6,490）。该表行数落后于当前论文量，下次脚本运行会按当前 6,490 个 DOI 全量重写，NR 行自动重试。
- 当前环境未设置 `OPENALEX_API_KEY`（只查有无，未读值）。
- `scripts/collect_corresponding.py` 已复核：读 graph.json 论文 DOI，`filter=doi:` 每批 50 个（当前约 130 批）、批间 sleep 0.3s，断点续采（已匹配的非 NR 行跳过、NR 行下次重试），遇 HTTP 错误（含 429）立即硬停并把已采部分落盘；可选 `OPENALEX_API_KEY` 走自有预算，key 不进仓库/日志。

OpenAlex 最小探针（1 个 DOI `10.1109/ojsscs.2021.3113889`、`select=id,doi,authorships`，2026-12-31 07:37 UTC / 15:37 CST）：

- 结果 HTTP **200**：单篇 work 查询 `X-RateLimit-Cost-USD: 0`、credits used 0，返回 3 位作者、其中 `is_corresponding` 标记 1 位——标记字段本身可用，与 expand10 探针一致。
- 但响应头显示共享免费预算 `X-RateLimit-Remaining: 0`、`Remaining-USD: 0`、`Onetime-Remaining: 0`、`Prepaid-Remaining-USD: 0`（Limit 1,000 / $0.1）。即批量 `filter=doi:` 查询无额度，批量不可用；本轮按约束只探针 1 个 DOI、未试批量、未跑 collect 脚本。
- 重置时间口径不一致，如实披露：expand10 探针（07:07 UTC）报 `X-RateLimit-Reset: 66904` 秒、约 2027-01-01 01:43 UTC 重置；本次探针（07:37 UTC）报 `Reset: 5469` 秒（约 2026-12-31 09:08 UTC）。两次仅隔 30 分钟而 Reset 差约 17 小时，疑共享出口 IP/预算池不同或服务端口径变化，不能据此断言重置时刻；唯一确定的是本次探针时 Remaining 仍为 0。下轮应在探针 Remaining > 0 或有 key 时再跑脚本，不要按预测时刻盲跑。
- 建议（供主线，与 expand10 不变）：① 维护者免费 key 经 `OPENALEX_API_KEY` 注入后一次跑完约 130 批（首选，预算 0 只用免费档）；② 或等共享预算实测重置（Remaining > 0）后由后续轮次跑脚本断点续采；③ 单篇零成本端点逐篇查 6,490 次请求量过大且疑似绕额度口径，不建议。补采后 `is_corresponding` 实际标记完整度（尤其 IEEE 会议论文）须按实测披露，不能预估达标，更不能以末位补齐。
- 距判据「通讯作者覆盖率 ≥80%」需带标记 ≥5,275/6,593 篇，现差 **5,275 篇**。

## 2) 机构归属：覆盖率 1,518/14,420（10.5%），距 50% 差 5,692 人

口径沿用 expand7/8/9/10：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。

现状实测（`site/inst-data.js` meta）：

- 覆盖 1,518/14,420 = **10.5%**，归入 255 个机构；来源拆分 bio 1,016、affiliation 446、audit 42、bio-generic 14（canon_entries 449、audit_excluded 11、deceased_excluded 1）。expand10 报告以来学者 +220 行、覆盖人数未变，覆盖率 10.7%→10.5%。
- 未覆盖 12,901 行中：有署名机构字段（`institutions` 非空）仅 4 人，仍为存疑变体（裸 "Institute of Microelectronics" 2 人、"Electrical Engineering Department, University of California" 无校区 2 人），按口径正确地未合并；有简介 2,068 人，其中 1,425 人简介含「现职机构与头衔未核」标记（graph-only）。
- 距判据「机构归属 ≥50%」需覆盖 ≥7,210 人，现差 **5,692 人**。

expand9 的 29 人安全扩围清单**仍未回收**：本轮逐名核对，29 人全部仍在 graph 中且均不在 `inst-data.js` 覆盖集合内（0/29 已回收）。清单重列如下，供主线 build 时回收（建议 build_institutions 增加学生/在读与 affiliated 模式，或补 CANON 别名如 IIT Kanpur、Georgia Tech、TU Eindhoven 类缩写）：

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

存疑不并（expand9 列明，防误扩）：Yue Chao（Formerly a student at HKUST，过去时）、Xuesen Qian 与 Ziming Wang（2015 级硕士在读记录已过时）、Bindi Wang（同时 affiliated with TU Eindhoven 与 TU Delft，主机构存疑）。

即便 29 人全回收，覆盖也只升至 1,547/14,420（10.7%），距 50% 仍差 5,663 人。量级路径不变：外部署名采集，与通讯补采同源——一次 OpenAlex DOI 批量查询可同时回填通讯标记与论文署名机构（`authorships.institutions`）；署名机构为发文时机构、非现职，入表须排在简介现任之后并披露口径，存疑不并。Crossref affiliation 可作补充源（`scripts/crossref_backfill.py` 已有通道），须错峰低频、429 硬停。

## 结论

- 通讯作者 0/6,593（0%）：无 `OPENALEX_API_KEY`；单篇探针 200 且 `is_corresponding` 标记存在（零成本查询），但共享批量预算 Remaining 仍为 0，批量不可用，本轮未补采、未改 `data/corresponding.csv`；绝不以末位冒充。距 80% 判据差 5,275 篇。Reset 头两次探针口径不一致（66904s vs 5469s），重置时刻不可预估，以实测 Remaining > 0 或 key 注入为准。
- 机构归属 1,518/14,420（10.5%）：距 50% 判据差 5,692 人；expand9 的 29 人安全扩围清单仍未回收（逐名核对 0/29），已重列供主线 build 回收，回收后仍差 5,663 人；两项共同卡点仍是 OpenAlex 批量额度/key，解卡后一轮批量查询可同时推进通讯与机构。
