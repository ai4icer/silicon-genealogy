# 第五切片批次A核查日志 — Berkeley / Michigan（2026-12-30）

产出：`data/advisor_edges_slice5_batchA.csv`，新增 **147 条**
（Berkeley 113 + Michigan 34），confidence 全 L1、status 全 verified。
未改 `data/advisor_edges.csv` 本体，未运行 build_graph，未 commit/push。
与现有 323 条按 student+advisor 去重：交集 **0**。

## Berkeley EECS 学位论文年份页（113 条）

来源：Berkeley EECS Ph.D. Dissertations 索引。先用五位导师的
Faculty 索引页（elad / nikolic / rikky / boser / ctnguyen）枚举学生与年份，
再逐年打开年份页核对 `[advisor: X]` 原文措辞；年份页列两名导师的
记 `co-advised`，只列一名的记 `phd`。覆盖年份 1996–2026
（导师在 Berkeley 的全部博士毕业生，非仅 2016–2025）。

| 导师 | 入边 | 年份范围 | 其中 co-advised |
|---|---|---|---|
| Elad Alon | 25 | 2012–2025 | 13 |
| Borivoje Nikolic | 44 | 2003–2026 | 11 |
| Rikky Muller | 9 | 2021–2025 | 2 |
| Bernhard Boser | 21 | 1996–2019 | 1 |
| Clark Nguyen | 14 | 2011–2025 | 1 |

注：
- 早期年份页写作 `Bernhard E. Boser`，advisor 字段统一为 Bernhard Boser，
  原文措辞已写进 evidence_note。
- Clark Nguyen 在 Berkeley 与 Michigan 两段为同一人（Clark T.-C. Nguyen），
  两校学生分别入边，advisor 字段统一用页面措辞 `Clark Nguyen`。
- Nikolic 2026 年 3 条（Bob Zhou / Nayiri Krzysztofowicz / Sunjin Choi）
  已在 2026 年份页列出，按页面年份入边。
- 本批只入五位指定导师的边；共同导师中非五人者（如 Krste Asanović、
  Vivek Subramanian、Michael Lustig）按前批次口径未补边，
  但其姓名保留在 evidence_note 的原文措辞里。

## Michigan ECE「Alumni in Academia」（34 条）

来源：Michigan ECE Alumni in Academia 页（整页打开核对，
含 2017–2024 段与 prior to 2017 段）。该页覆盖全 ECE，
本批按电路/RF/MEMS/成像方向导师过滤入边：
Flynn 3、Wentzloff 1、Afshari 5（+Dreslinski 共同导师 1）、
Blaauw 5、Sylvester 5（+Richard Brown 共同导师 1）、
Clark Nguyen 2、Rebeiz 3、Mortazawi 3、Euisik Yoon 3、
Mona Jarrahi 1、Mina Rais-Zadeh 1，合计 34。
每条均有页面 `Advisor:` / `Advisors:` 字段原文，学位年取页面 PhD 年。
Michigan WICS 已入的 Christine Weston 两条不在本页重复出现，未重复入。
非电路方向导师（如控制、信号处理、电磁场、光电子）的条目本批未入，
不计入未入计数，留待后续按方向扩批时再核。

## 未入 / 去重 / 争议记录

- 去重 1：Robert Schneider（Clark Nguyen，2015）在 Faculty 索引页与
  2015 年份页均重复列同一条目，只入 1 条。
- 未入 1：Yicai Jiang（Michigan 页 `Advisors: Michael Flynn and John Hayes`）
  页面只列 MSE EE:S 2005，无 PhD 学位记录，不入博士师承边。
- 未入 1：Kaiyuan Yang（Michigan 页 `(PHD 2017; Dennis Sylvester)`）
  无 `Advisor:` 字段措辞，按明确措辞口径不入，待学位论文 Chair 页复核。
- 年份口径争议 1（关系无争议）：Alper Ozgurluk 的 EECS 索引年份为 2019，
  BSAC 出版物列表把同一学位论文记为 2020；degree_year 取 EECS 索引年 2019，
  差异已写进 evidence_note。
- 措辞范围差异 1（关系无争议）：Biqi Rebekah Zhao 的 2025 年份页只列
  `[advisor: Michael Lustig and Rikky Muller]`；EECS 新闻的 Apple PhD
  Fellowship 条目曾列 Advisors: Alon/Muller/Lustig/Liu。按学位论文索引
  措辞只入 Muller co-advised 边，未据新闻补 Alon/Liu 边。
- 与存量边 relation_type 不一致 4 条（合并时建议同步修正存量）：
  Ali Moin→Rabaey、Andy Zhou→Rabaey、Emily Naviasky→Niknejad、
  Meng Wei→Niknejad 在存量中为 `phd`，年份页原文均为双导师；
  本批新增的 Alon/Muller 边已记 `co-advised`。
  （Ayan Biswas / Paul Kwon / Yi-Hsuan Shih 的存量 Stojanovic 边已是
  co-advised，一致。）
- 观察未入 1：Berkeley 1999 年份页 `Dennis M. Sylvester
  [advisor: Chenming Hu]`，不在本批五位导师范围内，未入，
  可作后续批次候选。

## 证据页类型

- Berkeley：官方 EECS 学位论文年份页 `[advisor: X]` 字段（113 条），
  Faculty 索引页仅作枚举与交叉核对，不作 evidence_url。
- Michigan：官方 ECE Alumni in Academia 页 `Advisor:` 字段（34 条）。
- 无搜索摘要、Wikipedia、仅合著或模型说法入边。
