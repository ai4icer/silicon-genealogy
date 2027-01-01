# expand38 通讯作者探针（2027-01-01）

## 探针结果

- 环境变量 `OPENALEX_API_KEY`：**不存在**（只报有无，不报值）。
- OpenAlex 单 DOI 查询 1 次（`10.1109/esserc71398.2026.11782108`，
  带 mailto polite pool）：HTTP 200，命中
  `https://openalex.org/W7238872464`，标题与主表一致，
  authorships 9 条（与主表作者人数一致）。
- 限流头：`X-RateLimit-Remaining: 0`、
  `X-RateLimit-Reset: 66676` 秒（约 18.5 小时）、
  `X-RateLimit-Limit: 1000`、`X-RateLimit-Credits-Used: 0`、
  `X-RateLimit-Onetime-Remaining: 0`。与 expand37 探针
  （Remaining=0、Reset 约 61,870 秒）一致：共享 IP 免费
  日预算耗尽、无免费 key。
- 字段可用性（仅本探针 1 篇）：authorships 含
  `author_position`，9 条 `institutions` 均非空，但
  `is_corresponding` 9 条全为 false——该篇通讯标记缺失，
  提示即使额度恢复，`is_corresponding` 填充率也须先小批
  验证（≤20 篇）再决定批量口径，不能假设全覆盖。

## 结论

- 额度不可用，**未批量补采、未小批试采**（Remaining=0 时
  继续请求只会撞限流，且无 key 可提升额度）。
- 通讯作者覆盖率如实披露为 **0/7,823（0%）**（合并 pool41
  后入图论文口径），不以末位作者冒充通讯作者。距「通讯作者
  覆盖率 ≥80%」判据差 80 个百分点，依赖免费 key（经安全
  入口填入环境变量，不进聊天）或共享 IP 日预算重置后错峰
  小批验证填充率再批量。
- 本文件只记录探针。未用 Magpie：确定性 API 探针，模型线索
  不作证据。
