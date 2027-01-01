# 通讯作者探针 Expand47

日期：2027-01-01。基线 HEAD 22773c4。本批只写本文，不改 `data/corresponding.csv`、不改采集脚本、不改主表/graph/site，未 build，未 commit。

## 探针与小批验证

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只查有无，未打印值）。
- 单 DOI 探针：`10.1109/vlsitechnologyandcir46769.2022.9830175`（pool49 末篇，8 位作者，VLSI 2022），请求 OpenAlex works 接口（带 mailto polite pool）1 次，结果 **HTTP 200**。额度头：`X-RateLimit-Remaining: 0`、`X-RateLimit-Limit: 1000`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Limit-USD: 0.1`、`X-RateLimit-Cost-USD: 0`、`X-RateLimit-Reset: 10539` 秒。该篇 8 位作者 `is_corresponding` 全 false，`authorships.institutions` 非空 8/8。
- 小批验证：探针 200 且单次成本头为 0，按口径从 `data/papers_extra.csv`（有 DOI 7,011 行）等距抽 20 篇（覆盖 CICC/IEDM/ISCAS/ISSCC/JSSC/TCAS-I/TCAS-II/TED/TMTT/TPEL/TVLSI/VLSI，2021–2026；末篇与探针 DOI 相同，为等距抽样自然落点），顺序请求、间隔约 1.1 秒，**20/20 HTTP 200、无 429**，全程 `X-RateLimit-Remaining: 0`（无 key 共享预算口径下 Remaining 头为 0 但请求仍成功、未触发限流，与 expand46 的 0/397 跳动一致地不稳定）。结果：带 `is_corresponding=true` 的论文 **3/20（15%）**（`10.1109/tcsi.2026.3716602`、`10.1109/jssc.2021.3102602`、`10.1109/ted.2026.3738079`，各 1 人），113 位作者中通讯标记 true 共 3 人；同批 `authorships.institutions` 非空 107/113 位作者（94.7%）。本批到此为止，未批量补采、不以末位作者冒充。探针与样本原始记录在 私有工作目录 的 `expand47_corresponding_probe.log`、`expand47_corresponding_sample.json`（私有目录，未入仓）。

## 覆盖率与结论

- 通讯作者覆盖率如实披露：**0/8,236（0%）**（graph meta `corr_with_flag: 0`、`corr_doi_matched: 0`、`corr_papers: 8,236`）。`data/corresponding.csv` 现 2,863 行数据全部为 `NR:` 旧口径存量，`corr_openalex_ids` 非空 0 行，本批未改动。
- 距 ≥80% 差 80 个百分点，需至少 6,589 篇（ceil(0.8×8,236)）有通讯标记。
- 填充率结论**未变化**：本轮 3/20（15%）与 expand46 的 3/20（15%）完全一致，两轮合并 6/40（15%）。OpenAlex `is_corresponding` 即使全量 8,236 篇采完，按此填充率也只有约 1,235 篇量级带标记，**远达不到 80% 判据**。该字段只能作部分来源，须另找 Crossref/出版商页等来源补齐，或由 维护者 决定是否调整判据口径；在来源补齐前不得以末位作者冒充、不得把 15% 填充包装成覆盖率进展。机构字段非空率则稳定在九成以上（本轮 94.7%、expand46 92.4%），机构路线可用性与通讯字段形成对照。无 key 时 Remaining 头长期为 0/跳动，批量采集前仍建议 维护者 注册免费 key 后再小批复验填充率。
- 本批未用 Magpie：探针与小批为确定性 API 请求与字段计数，无模型判断空间。
