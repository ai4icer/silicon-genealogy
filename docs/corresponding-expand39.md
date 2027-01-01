# expand39 通讯作者探针（2027-01-01）

## 探针结果

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只报有无，不报值）。
- OpenAlex 单 DOI 查询 1 次（`10.1109/esserc71398.2026.11782108`，
  带 mailto polite pool）：HTTP 200，命中
  `https://openalex.org/W7238872464`，标题与主表一致，
  authorships 9 条（与主表作者人数一致）。
- 限流头：`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Reset: 79253` 秒（约 22.0 小时）、
  `X-RateLimit-Limit: 1000`、`X-RateLimit-Credits-Used: 0`、
  `X-RateLimit-Onetime-Remaining: 0`、
  `X-RateLimit-Remaining-USD: 0`。与 expand38 探针
  （Remaining=0、Reset 约 66,676 秒）一致：共享 IP 免费
  日预算仍耗尽、无免费 key，Reset 未随时间正常递减
  （疑共享 IP 持续有请求刷新窗口），不能指望错峰等重置。
- 字段可用性（仅本探针 1 篇）：authorships 含
  `author_position`（first/middle×7/last），9 条
  `institutions` 均非空，但 `is_corresponding` 9 条全为
  false——该篇通讯标记缺失，提示即使额度恢复，
  `is_corresponding` 填充率也须先小批验证（≤20 篇）再
  决定批量口径，不能假设全覆盖。

## 结论

- 额度不可用，**未批量补采、未小批试采**（Remaining=0 时
  继续请求只会撞限流，且无 key 可提升额度）；未改主表、
  未改 `data/corresponding.csv`（现存 2,863 行、
  `corr_openalex_ids` 非空 0 行，系旧口径存量）。
- 通讯作者覆盖率如实披露为 **0/7,823（0%）**（HEAD
  `22f9c50` 入图论文口径，实测 `data/graph.json`
  papers=7,823），不以末位作者冒充通讯作者。距「通讯作者
  覆盖率 ≥80%」判据差 80 个百分点（需至少 6,259 篇有
  通讯标记），依赖免费 key（经安全入口填入环境变量，
  不进聊天）后先小批 ≤20 篇验证 `is_corresponding`
  填充率，再按 `scripts/collect_corresponding.py` 既有
  方式批量补采；若填充率本身远低于 80%，须另议口径
  （如 Crossref/出版社页通讯标记），不能靠 OpenAlex
  单源达标。
- 本文件只记录探针。未用 Magpie：确定性 API 探针，模型线索
  不作证据。

合并 pool42 后口径：通讯作者覆盖率 **0/7,863（0%）**，距 ≥80% 差 80 个百分点。
