# 通讯作者探针 Expand44

日期：2027-01-01。基线 HEAD 3952cd2。本批只写本文，不改 `data/corresponding.csv`、不改采集脚本、不改主表/graph/site，未 build，未 commit。

## 探针

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只查有无，未打印值）。按口径无 key 只做 1 次单 DOI 探针看额度头，不批量、不小批试采、不以末位作者冒充通讯作者。
- 探针 DOI：`10.1109/twc.2026.3768087`（当前 graph papers 末条，6 位作者），请求 OpenAlex works 接口（带 mailto polite pool）1 次。
- 结果：HTTP 200，命中 `https://openalex.org/W7129689693`，标题与图内一致（Real-time Range-Angle Estimation and Tag Localization for Multi-static Backscatter Systems）。
- authorships 6 条，`author_position` 分布 first 1 / middle 4 / last 1；`institutions` 非空 6/6；`is_corresponding` true 0 条、false 6 条（全 false，与 expand38–43 连续抽样一致，提示该字段大面积缺失）。
- 限流头：`X-RateLimit-Remaining: 0`、`X-RateLimit-Reset: 77753` 秒（约 21.6 小时）、`X-RateLimit-Limit: 1000`、`X-RateLimit-Credits-Used: 0`、`X-RateLimit-Onetime-Remaining: 0`、`X-RateLimit-Remaining-USD: 0`、`X-RateLimit-Limit-USD: 0.1`、`X-RateLimit-Prepaid-Remaining-USD: 0`、`X-RateLimit-Cost-USD: 0`。无 key 额度仍为 0。

## 覆盖率与结论

- 通讯作者覆盖率如实披露：**0/8,136（0%）**。`data/corresponding.csv` 现 2,863 行数据全部为 `NR:` 旧口径存量，`corr_openalex_ids` 非空 0 行，本批未改动。
- 距 ≥80% 差 80 个百分点，需至少 6,509 篇（ceil(0.8×8,136)）有通讯标记。
- 即使额度恢复或 key 到位，也须先小批 ≤20 篇验证 `is_corresponding` 填充率再决定是否批量：本批探针再次出现全 false，若填充率仍接近 0，OpenAlex 该字段不可用，须改走 Crossref/出版商页等其他来源，不得以末位作者冒充。
- 本批未用 Magpie：探针为单次确定性 API 请求与额度头读取，无模型判断空间。
