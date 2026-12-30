# 第四切片核查日志（2026-12-30）

## 师承扩边：224 → 323（净增 99）
- 批次A 存量实验室补完 44：Galton (UCSD) 11（含 Bourhis 双导师 2 条，
  学位年两源冲突 2025/2026 留空）、Kinget (Columbia) 16（2017–2022 共
  13 名学生 + 3 条副导师边，CV "Ph.D. Theses Advised" 整表）、
  Razavi (UCLA) 17（答辩公告/毕业册/学位论文 Chair 逐人核）。
  无法证实未入：Galton 6 人（扫描件无 Chair 措辞/年份冲突）、
  Razavi 14 人（早期论文无公开 Chair 页），不凑数。
- 批次B 新实验室 54：UC Berkeley EECS 学位论文年份页 2016–2025 整表
  过滤模拟/RF/PLL 导师 52（Niknejad 22、Stojanovic 20、Rabaey 10），
  Michigan WICS 2（Weston co-advised Wentzloff/Flynn）。
  MIT/Stanford/Georgia Tech 无整表 advisor 源，未入；
  Berkeley Alon/Nikolic/Muller/Boser/Nguyen 学生同源可补，留后续批次。
- Enthoven 副导师补边 1：TU Delft Repository 论文记录两名 Promotor
  （Babaie/Sebastiano）此前只入一边，现补齐。
- 每条边均打开证据页核对明确措辞；搜索摘要/Wikipedia/仅合著/
  同实验室名单不入边；与既有 224 条去重交集 0。

## weak 9 条锚定：9/9 补锚成功，degree_year 数值均不变
抽检 50 条中 9 条 weak（关系明确、年份/身份未在证据 URL 内锚定）
逐条补学位年/身份证据页：Tripurari（Kinget alumni 页 Feb 2014）、
Ham（CaltechTHESIS 记录 Advisor+2002）、Ho（Chen 组 alumni 页 2017）、
Lei（Law 个人页 Thesis Supervision 2012–2016）、
Gao（论文前置页全名+委员会+答辩日）、Yadav（Kinget alumni 页全名+
co-advised+Oct 2012）、Qi（IEEE 作者简介 Ph.D. 2018，答辩 2017-12-15
为答辩年口径，note 已注明）、Lin（Martins CV 整表 Jul 2014 Supervisor）、
Enthoven（Repository 论文记录 2026 已授）。兄弟边同步换锚。
口径：degree_year 取授学位年，非答辩年。

## 论文与机构线
- OpenAlex 单探针仍 429（共享日预算耗尽），按纪律停源；
  改走 Crossref 顺序请求（1 req/s，429 硬停）。
- 未匹配 140 篇回收 125，剩余 15 未匹配；入图论文 1,150 → 1,275
  （另 5 篇匹配但作者列表为空，未入图）。
- affiliation 回填：检查 524 篇后触发 Crossref 429 停源，其中 140 篇
  填入机构、877 个作者槽位；机构覆盖 41 → 180（归一后 distinct，
  去院系前缀与尾部国家/城市段）；有机构学者 730/3,464（21.1%），
  ≥2 篇学者 434/1,110（39.1%）。剩余约 693 篇未检查，限速解除后续跑
  `scripts/crossref_backfill.py affiliations`（已查标记 affil_checked）。
- 模型网关本轮 1 次调用 403（权益不足），token 0，未重试；
  师承边全部人工打开公开页面核实，无模型说法入边。
