# expand43 通讯作者探针（2027-01-01）

## 探针结果

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只报有无，不报值）。
- OpenAlex 单 DOI 查询 1 次（主表最新一篇，`data/graph.json`
  papers 末条
  `10.23919/vlsicircuits52068.2021.9492328`，带 mailto
  polite pool）：HTTP 200，命中
  `https://openalex.org/W3183895421`，标题与主表一致，
  authorships 7 条（与主表作者人数一致）。
- 限流头：`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Reset: 63337` 秒（约 17.6 小时）、
  `X-RateLimit-Limit: 1000`、`X-RateLimit-Credits-Used: 0`、
  `X-RateLimit-Onetime-Remaining: 0`、
  `X-RateLimit-Remaining-USD: 0`、
  `X-RateLimit-Limit-USD: 0.1`、
  `X-RateLimit-Prepaid-Remaining-USD: 0`、
  `X-RateLimit-Cost-USD: 0`。与 expand38–42 探针一致：
  共享 IP 免费日预算仍耗尽、无免费 key；Reset 较 expand42
  的 43884 秒回升至 63337 秒，Remaining 仍为 0，
  不能指望错峰等重置。
- 字段可用性（仅本探针 1 篇）：authorships 含
  `author_position`（first/middle×5/last），7 条中 6 条
  `institutions` 非空、1 条为空，但 `is_corresponding`
  7 条全为 false——与 expand40（9 条全 false）、expand41
  （10 条全 false）、expand42（7 条全 false）一致，连续
  四篇抽样通讯标记均缺失。提示即使额度恢复，
  `is_corresponding` 填充率也须先小批验证（≤20 篇）
  再决定批量口径，不能假设全覆盖；连续四篇全 false 也
  提示填充率可能远低于 80%，届时须另议口径。

## 结论

- 额度不可用且无 key，未达小批试采条件，**未批量补采、
  未小批试采**（Remaining=0 时继续请求只会撞限流，且无
  key 可提升额度）；未改主表、未改
  `data/corresponding.csv`（现存 2,863 行、全部为 `NR:`
  旧口径存量，`corr_openalex_ids` 非空 0 行），未改
  `scripts/collect_corresponding.py`。
- 通讯作者覆盖率如实披露为 **0/8,097（0%）**（基线 HEAD
  `9fedbfd` 入图论文口径，实测 `data/graph.json`
  papers=8,097），不以末位作者冒充通讯作者。距「通讯作者
  覆盖率 ≥80%」判据差 80 个百分点（需至少 6,478 篇有
  通讯标记），依赖免费 key（经安全入口填入环境变量，
  不进聊天）后先小批 ≤20 篇验证 `is_corresponding`
  填充率，再按 `scripts/collect_corresponding.py` 既有
  方式（filter=doi 批量、429 硬停、已采落盘）批量补采；
  若填充率本身远低于 80%，须另议口径（如 Crossref/
  出版社页通讯标记），不能靠 OpenAlex 单源达标。
- 本文件只记录探针。未用 Magpie：确定性 API 探针，模型线索
  不作证据。
