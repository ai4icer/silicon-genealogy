# expand10 通讯作者 + 机构归属核查（只读报告，2026-12-31）

本轮只核查与统计，未改主表/graph/site，未 build/commit/push，未运行 `scripts/collect_corresponding.py`。基数实测（`data/graph.json`、`site/inst-data.js` meta）：学者 14,200 行（唯一 id 14,198，2 个 stub id 各重复 1 行，与 expand9 同）、入图论文 6,537 篇。本轮未用 Magpie：均为确定性统计与单次 API 探针，模型线索不作证据。

## 1) 通讯作者：覆盖率 0/6,537（0%），探针单篇可用、批量额度仍为 0

口径沿用 expand7/8/9：通讯作者只取 OpenAlex `authorships.is_corresponding` 公开标记，逐 DOI 存 `data/corresponding.csv` 并带 OpenAlex work 来源；无标记绝不拿末位作者冒充。

现状实测：

- 入图论文 6,537 篇，其中带 DOI 6,434 篇（唯一 DOI 6,434），无 DOI 103 篇。
- `data/corresponding.csv` 现有 2,863 行，全部为 `NR:not-collected-or-not-in-openalex`，带通讯标记 0；覆盖率 0/6,537（按 DOI 口径 0/6,434）。该表行数落后于当前论文量，下次脚本运行会按当前 6,434 个 DOI 全量重写，NR 行自动重试。
- 当前环境未设置 `OPENALEX_API_KEY`（只查有无，未读值）。

OpenAlex 最小探针（1 个 DOI `10.1109/ojsscs.2021.3113889`、`select=id,doi,authorships`，2026-12-31 07:07 UTC）：

- 结果 HTTP **200**：单篇 work 查询 `X-RateLimit-Cost-USD: 0`、credits used 0，返回 3 位作者、其中 `is_corresponding` 标记 1 位——标记字段本身可用。
- 但响应头同时显示共享 IP 免费预算 `X-RateLimit-Remaining: 0`、`Remaining-USD: 0`，`X-RateLimit-Reset: 66904` 秒（约 2027-01-01 01:43 UTC 重置）。即：单篇零成本查询能通，不等于批量 `filter=doi:` 查询（`collect_corresponding.py` 每批 50 个、共约 129 批）有额度；本子任务按约束只做 1 个 DOI 探针、未试批量、未改主表，故批量可用性未验证、不预估。
- 建议（供主线）：① 维护者免费 key 经 `OPENALEX_API_KEY` 注入后一次跑完约 129 批（首选，预算 0 只用免费档）；② 或等约 2027-01-01 01:43 UTC 共享预算重置后由后续轮次跑脚本断点续采；③ 单篇零成本端点逐篇查 6,434 次请求量过大且疑似绕额度口径，不建议。补采后 `is_corresponding` 实际标记完整度（尤其 IEEE 会议论文）须按实测披露，不能预估达标，更不能以末位补齐。
- 距判据「通讯作者覆盖率 ≥80%」需带标记 ≥5,230/6,537 篇，现差 5,230 篇。

## 2) 机构归属：覆盖率 1,518/14,200（10.7%），距 50% 差 5,582 人

口径沿用 expand7/8/9：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。

现状实测（`site/inst-data.js` meta，与 STATE.md 一致）：

- 覆盖 1,518/14,200 = **10.7%**，归入 255 个机构；来源拆分 bio 1,016、affiliation 446、audit 42、bio-generic 14（canon_entries 449、audit_excluded 11、deceased_excluded 1）。expand9 以来学者 +393 行、覆盖人数未变，覆盖率 11.0%→10.7%。
- 未覆盖 12,681 行（14,200 − 1,518 − 1 行重复 stub id）中：有署名机构字段（`institutions` 非空）仅 4 人，仍为 expand9 所列存疑变体（裸 "Institute of Microelectronics" 2 人、"Electrical Engineering Department, University of California" 无校区 2 人），按口径正确地未合并；有简介 1,867 人，其中 1,306 人简介含「现职机构与头衔未核」标记（graph-only）。
- 距判据「机构归属 ≥50%」需覆盖 ≥7,100 人，现差 **5,582 人**。

可扩来源建议（结论与 expand7/8/9 不变，本轮未改数据）：

- 库内字段到不了 50%：expand9 列出的 29 人「简介明示现职/在读」安全扩围清单仍未回收（覆盖人数未变可证），建议主线在 build_institutions 增加学生/在读与 affiliated 模式后自动回收；即便全回收也只到约 10.9%。
- 唯一量级路径仍是外部署名采集，与通讯补采同源：一次 OpenAlex DOI 批量查询可同时回填通讯标记与论文署名机构（`authorships.institutions`）；署名机构为发文时机构、非现职，入表须排在简介现任之后并披露口径，存疑不并。Crossref affiliation 字段可作补充源（`scripts/crossref_backfill.py` 已有回填通道），但本轮 Crossref 已 429 硬停，须错峰低频。
- 两项共同卡点仍是 OpenAlex 批量额度/key；解卡后一轮批量查询可同时推进通讯与机构。

## 结论

- 通讯作者 0/6,537（0%）：无 `OPENALEX_API_KEY`；单篇探针 200 且 `is_corresponding` 标记存在（零成本查询），但共享批量预算剩余 0、约 2027-01-01 01:43 UTC 重置，批量可用性未验证；本轮未补采、未改 `data/corresponding.csv`；绝不以末位冒充。距 80% 判据差 5,230 篇。
- 机构归属 1,518/14,200（10.7%）：距 50% 判据差 5,582 人；库内可安全扩围 29 人清单（expand9）仍待回收，量级路径仍是 OpenAlex/Crossref 外部署名采集。
