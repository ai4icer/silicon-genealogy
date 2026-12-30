# 第五切片核查日志 — Berkeley/Michigan 批次 + 机构续跑（2026-12-30）

## 师承边 323 → 470（净增 147）
批次明细见 docs/advisor-verification-slice5-batchA.md，原始表
data/advisor_edges_slice5_batchA.csv 已合并入 data/advisor_edges.csv
（与存量去重交集 0，全部 L1/verified、带证据 URL）。

- Berkeley EECS 学位论文年份页 `[advisor: X]` 原文整表 113 条：
  Nikolic 44、Alon 25、Boser 21、Nguyen 14、Muller 9（1996–2026）。
- Michigan ECE Alumni in Academia `Advisor:` 字段 34 条
  （电路/RF/MEMS/成像方向过滤，口径见批次日志）。
- 存量修正 4 条 relation_type phd→co-advised（Ali Moin、Andy Zhou、
  Emily Naviasky、Meng Wei，年份页原文均为双导师），evidence_note 已注。
- 未入 2（Yicai Jiang 无 PhD 记录；Kaiyuan Yang 无 Advisor 措辞待复核）、
  年份口径争议 1（Alper Ozgurluk 取 EECS 索引年并标注）、源内去重 1。

## 机构续跑与未匹配再试
- OpenAlex 单探针仍 429（共享日预算耗尽，约 04:21 UTC 重置），停源未重试。
- Crossref missed 再试 15 篇回收 0（最佳标题相似度 0.344–0.796，
  均低于 0.85 门槛），剩余未匹配 15 篇。
- Crossref affiliations 续跑：todo 693，检查 35 篇后 429 硬停，
  填入 2 篇 / 13 作者槽位；affil_checked 累计 559，剩余 658 篇未检查。
- 重建后机构覆盖 180 → 184，学者 3,464 → 3,600（新增 stub 136），
  论文 1,275、合作边 12,560 不变，L2 候选重算 88 条。

## 模型网关考勤
线索整理派 main 组 1 次，240s 超时无产出、token 0，未重试；
师承边全部人工打开公开页面核实，无模型说法入边。
