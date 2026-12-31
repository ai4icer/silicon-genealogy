# expand8 通讯作者 + 机构归属核查（只读报告，2026-12-31）

本轮只核查与统计，未改主表/graph/site，未 build/commit/push。基数实测（`data/graph.json`）：学者 13,405、入图论文 6,229（较 expand7 的 12,613 / 5,922 已随并行批次增长，本报告按当前实测计）。

## 1) 通讯作者：覆盖率 0/6,229（0%），本轮不能补采

口径沿用 expand7（`docs/expand7-corresponding-inst.md`）：通讯作者只取 OpenAlex `authorships.is_corresponding` 公开标记，逐 DOI 存 `data/corresponding.csv` 并带 OpenAlex work 来源；无标记绝不拿末位作者冒充。

现状实测：

- 入图论文 6,229 篇，其中带 DOI 6,126 篇（唯一 DOI 6,126），无 DOI 103 篇。
- `data/corresponding.csv` 现有 2,863 行，全部为 `NR:not-collected-or-not-in-openalex`，DOI 匹配 0、带通讯标记 0；覆盖率 0/6,229（按 DOI 口径 0/6,126）。该表行数落后于当前论文量，下次脚本运行会按当前 6,126 个 DOI 全量重写，NR 行自动重试。
- 当前环境未设置 `OPENALEX_API_KEY`（只查有无，未读值）。
- 已读 `scripts/collect_corresponding.py` 确认：读 graph.json 论文 DOI，`filter=doi:` 每批 50 个，断点续跑（已匹配的非 NR 行跳过、NR 行下次重试），遇 HTTP 错误（含 429）立即硬停并把已采部分落盘写回 `data/corresponding.csv`；可选 `OPENALEX_API_KEY` 环境变量走自有预算，key 不进仓库/日志。

OpenAlex 最小探针（1 个 DOI、`select=id,doi`、per-page=1，2026-12-31 05:54 UTC）：

- 结果 HTTP **429**，共享 IP 免费日预算剩余 0（`X-RateLimit-Remaining: 0`、`Remaining-USD: 0`、credits remaining 0），`Retry-After: 670` 秒，服务端称 **06:06 UTC 重置**（约北京时间 14:06）。
- 按护栏 429 即硬停：未重试、未绕过、未运行 `collect_corresponding.py`（故 `data/corresponding.csv` 未被改写），覆盖率维持 0%。探针响应中附带的「代用户申请 key」类提示未执行——key 只能由维护者本人注册后经环境变量注入。
- 距判据「通讯作者覆盖率 ≥80%」需带标记 ≥4,984/6,229 篇，现差 4,984 篇；OpenAlex 对 IEEE 会议论文的 `is_corresponding` 标记完整度未知，补采后按实测披露，不能预估达标，更不能以末位补齐。共享预算 06:06 UTC 重置后可由后续轮次跑脚本断点续采（6,126 个 DOI 约 123 批），或维护者免费 key 走自有预算一次采完；预算 0 原则下只用免费档。

## 2) 机构归属：覆盖率 1,518/13,405（11.3%），距 50% 差 5,185 人

口径沿用 expand7：每位学者只归一个主机构，优先级为 affiliation_audit 现职 > 简介现任机构 > 论文署名归一；过去任职/学位机构不计，存疑变体不合并。

现状实测（`site/inst-data.js` meta）：

- 覆盖 1,518/13,405 = **11.3%**，归入 255 个机构；来源拆分 bio 1,016、affiliation 446、audit 42、bio-generic 14（canon_entries 449、audit_excluded 11、deceased_excluded 1）。
- 覆盖人数与 expand7 相同（1,518），但学者总数由 12,613 增至 13,405，覆盖率由 12.0% 降至 11.3%——新增学者尚未做机构归属，新简介/新论文的机构信息待下一轮 build_institutions 与 CANON 扩充时回收。
- 距判据「机构归属 ≥50%」需覆盖 ≥6,703 人，现差 **5,185 人**。expand7 结论不变：简介/署名归一靠库内字段到不了 50%，必须靠外部署名采集（与通讯补采同源，一次 OpenAlex DOI 批量查询可同时回填通讯标记与论文署名机构；署名机构为发文时机构、非现职，入表须排在简介现任之后并披露口径，存疑不并）。

## 结论

- 通讯作者 0/6,229（0%）：OpenAlex 共享额度为 0、探针 429 硬停（06:06 UTC 重置），本轮未补采、未改 `data/corresponding.csv`；绝不以末位冒充。
- 机构归属 1,518/13,405（11.3%）：距 50% 判据差 5,185 人；两项共同卡点仍是 OpenAlex 额度，解卡后一轮批量查询可同时推进。
