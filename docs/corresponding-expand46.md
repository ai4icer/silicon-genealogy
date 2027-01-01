# 通讯作者探针 Expand46

日期：2027-01-01。基线 HEAD 828eff8。本批只写本文，不改 `data/corresponding.csv`、不改采集脚本、不改主表/graph/site，未 build，未 commit。

## 探针与小批验证

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只查有无，未打印值）。
- 单 DOI 探针：`10.1109/vlsitechnologyandcir46783.2024.10631485`（pool48 末篇，3 位作者，VLSI 2024），请求 OpenAlex works 接口（带 mailto polite pool）1 次，结果 **HTTP 200**（上轮 expand45 为 429、Remaining=0；本轮额度头 `X-RateLimit-Remaining: 397`、`X-RateLimit-Limit: 1000`、`X-RateLimit-Reset: 83755` 秒、`X-RateLimit-Remaining-USD: 0.0397`）。该篇 3 位作者 `is_corresponding` 全 false。
- 额度可用，按口径小批验证填充率：从 `data/papers_extra.csv` 等距抽 20 篇（覆盖 CICC/TCAS-I/ISCAS/TMTT/JSSC/TCAD/RFIC/ESSCIRC/IMS/ISSCC/JEDS/VLSI，2021–2026），顺序请求、间隔约 1.1 秒，**20/20 HTTP 200、无 429**。结果：带 `is_corresponding=true` 的论文 **3/20（15%）**（`10.1109/jssc.2025.3645444`、`10.1109/tmtt.2023.3330759`、`10.1109/tmtt.2023.3305181`，各 1 人），118 位作者中通讯标记 true 共 3 人；同批 `authorships.institutions` 非空 109/118 位作者（92.4%，机构路线见 `docs/institutions-expand46.md`）。额度头在小批期间于 Remaining 0 与 397 之间跳动（共享 IP 免费预算口径不稳），未触发 429；本批到此为止，未批量补采、不以末位作者冒充。探针与样本原始记录在 goal hidden_files 的 `expand46_corresponding_probe.log`、`expand46_corresponding_sample.json`（私有目录，未入仓）。

## 覆盖率与结论

- 通讯作者覆盖率如实披露：**0/8,186（0%）**（graph meta `corr_with_flag: 0`、`corr_doi_matched: 0`，论文总数 8,186）。`data/corresponding.csv` 现 2,863 行数据全部为 `NR:` 旧口径存量，`corr_openalex_ids` 非空 0 行，本批未改动。
- 距 ≥80% 差 80 个百分点，需至少 6,549 篇（ceil(0.8×8,186)）有通讯标记。
- 关键结论：OpenAlex `is_corresponding` 填充率实测仅约 15% 论文（3/20，此前 expand38–45 连续抽样全 false，本轮首次出现 true），即使全量 8,186 篇采完，按此填充率也只有约 1,200 篇量级带标记，**远达不到 80% 判据**。该字段只能作部分来源，须另找 Crossref/出版商页等来源补齐，或由 Hill 决定是否调整判据口径；在来源补齐前不得以末位作者冒充、不得把 15% 填充包装成覆盖率进展。无 key 共享预算不稳定（Remaining 头 0/397 跳动），批量采集前仍建议 Hill 注册免费 key 后再小批复验填充率。
- 本批未用 Magpie：探针与小批为确定性 API 请求与字段计数，无模型判断空间。
