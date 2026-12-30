# 芯谱二期第一批 批次A 核查日志（Berkeley Gray/Meyer + Stanford Murmann/Wooley，2026-12-30）

产出：`data/advisor_edges_phase2_batchA.csv` **113 条**（phd 101、co-advised 12，
全部 L1/verified，带 `field` 列：Gray/Murmann/Wooley 线 analog、Meyer 线 rf），
与存量 `data/advisor_edges.csv` 492 条按 (student, advisor) 去重交集 **0**。
中文名 `data/name_zh_phase2_batchA.csv` 1 条（Boris Murmann 鲍瑞思，SEMI 官方 bio 原文）。

## 存量已有（先 grep 核对，未重复入）

- Gray：Li Lin、Jacques C. Rudell、Thomas B. Cho、Luns Tee（4）
- Meyer：Asad A. Abidi、Nhat M. Nguyen、Ranjit Gharpurey、Ali M. Niknejad、Sang Won Son（5）
- Wooley：Behzad Razavi（1992）
- Murmann 本人：Boris Murmann → Bernhard Boser（Berkeley 2003，已在库）

## 源清单与整表情况

| 线 | 源 | 整表？ | 入边 |
|---|---|---|---|
| Paul R. Gray | UC Berkeley EECS `Ph.D. Dissertations - Paul R. Gray` faculty 页（44 条，1975–2011）+ 年份页 `[advisor: …]` 措辞抽核共同指导 | 是 | 40（44 − 存量 4；其中 co-advised 5） |
| Robert G. Meyer | UC Berkeley EECS `Ph.D. Dissertations - Robert G. Meyer` faculty 页（24 行、Hull 重复 1 行，1972–2006）+ 年份页抽核 | 是 | 18（23 人 − 存量 5；其中 co-advised 1） |
| Boris Murmann | Stanford `People - Murmann Mixed-Signal Group` alumni 名单（PhD 45 人，2007–2023）+ SearchWorks 抽核 | 是（组 alumni 名单） | 46（名单 45 + Nasrin Jaffari co-advised 1；其中 co-advised 5） |
| Bruce A. Wooley | 未找到公开 alumni/毕业生整表；Stanford SearchWorks 学位论文库逐条 `primary advisor` 记录 | 否，定向核 | 6（phd 5 + Jaffari co-advised 1） |
| 四位核心人物本人导师 | Berkeley EECS 论文页、Math Genealogy、Computer History Museum 口述史 | 定向核 | 3（Gray→Hamilton、Meyer→Hooper、Wooley→Pederson；Murmann→Boser 已在库） |

合计 40 + 18 + 46 + 6 + 3 = **113**。

## 措辞核对要点

- Berkeley faculty 页标题即 `Ph.D. Dissertations - <导师>`，逐条为
  「论文题 - 学生 [年份]」；evidence_note 引该原文。共同指导经年份页
  `[advisor: X and Y]` 原文确认后记 `co-advised`：Gray 线 Hajimorad
  （+Jay D. Keasling，论文委员会 Co-Chair 原文）、Kaneshiro（+Brodersen）、
  Yen（+Hodges）、Senderowicz（+Hodges）、Allstot（+Brodersen）；
  Meyer 线 Berny（+Ali Niknejad，tech report 页 `Advisors:` 原文）。
  其余年份页抽核均为单导师 `[advisor: Paul R. Gray]` / `[advisor: Robert G. Meyer]`。
- Murmann 组页为组 alumni 名单，逐条「姓名, PhD, 月 年」；标注
  `(collaboration with Prof. …)` 的 4 人（Kesler/Chun/Hall/Agarwal）记 co-advised，
  Hall 另有本人 CV `Boris Murmann (Co-Adviser)`佐证。
  SearchWorks 抽核 Walker、Ray Nguyen、Dastgheib、Boesch、Yangjin Oh、Iroaga
  均为 `Murmann, Boris primary advisor. Thesis advisor`，与名单一致。
  名单内昵称已规范化：Qianyun (Savy) Lu→Qianyun Lu、Si (Bill) Chen→Si Chen、
  Yang (Alex) Guo→Yang Guo。
- Wooley 无整表：SearchWorks 逐条打开核 `Wooley, Bruce A., 1943- primary advisor`
  + `Thesis (Ph. D.)--Stanford University, 年`：Robert J. Drost 2001、Min Xu 2001、
  Katayoun Falakshahi 1999、Joseph Michael Ingino Jr. 1999、Adrian Karl Ong 1999
  （imprint 1998 与论文注 1999 不一致，取论文注并在 note 标注）。
  Nasrin Jaffari 2011 记录同时列 Murmann 与 Wooley 为 primary advisor，两条 co-advised。
- 本人导师：Wooley 论文页 `Advisors: Donald O. Pederson`（Berkeley 1970）；
  Meyer Math Genealogy `Advisor 1: Daryl Egbert Hooper`（Melbourne 1968）；
  Gray CHM 口述史自述硕士随 Fred Lindholm、博士电路工作为 Doug Hamilton 建议、
  两人同为研究生导师，Bancroft 口述史目录作 `PhD with Doug Hamilton`，
  入 Paul R. Gray → Douglas J. Hamilton（Arizona 1969）。

## 未入及原因

- Murmann 名单中 Srikanth Arekapudi 为 Engineer's Degree（2004，非 PhD），
  未入；名单后段 Post-Doc / Visiting Scholar / Visiting Professor 等非学位条目未入。
- Wooley 其余学生（如 Ali Tabatabaei）仅见 Academic Family Tree 未核实线索与
  合著论文，无 `advisor/chair` 原文证据，合著不算证据，未入；Wooley 早期
  （1984–1990 年代）学生整表未找到，待 Stanford 学位论文库全量检索补。
- Ian A. Young 称受 Hodges 与 Gray 指导仅见弱来源人物页、且不在 Gray
  faculty 论文名单内，未入（争议/弱证据即隐藏）。
- Derek Shaeffer、Sunderarajan Mohan、Evelina Yeung、Bharadwaj Amrutur 等
  论文中 Wooley 为 associate advisor / reader / 委员会成员，主导师为他人，
  未入 Wooley 边（associate advisor 口径与 co-advised 不等同，留待统一口径）。
- Meyer 名单 Christopher D. Hull 同题重复两行，源内去重计 1 人。
- 中文名：本批学生多为非华人或无公开中文名证据（如 Yun Chiu、Wei Xiong
  未找到可确证中文名页），不按拼音猜；仅 Murmann 鲍瑞思 1 条入 name_zh。
  Chorng-Kuang Wang 汪重光已在存量 name_zh，未重复。
- 年份全部有源内依据，无留空、无编造。
