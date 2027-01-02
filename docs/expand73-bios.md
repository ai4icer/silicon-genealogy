# 扩批73 简介（+155，graph-only）

日期：2027-01-02。产出 `data/bios_expand73.csv`（155 行，列同
`bios_expand72.csv`）；待合并时追加到主表 `data/bios.csv`。生成脚本存
私有工作目录（不进公开仓），只读 repo 既有文件、仅写本批 CSV 与本说明，未
build/commit/push，未碰并行批次文件。基线 HEAD 30f6af7（Expand72）。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；排除
  全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者。同名多节点
  按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 155 人（论文 ≥2 篇 24 人、1 篇 1 人、0 篇
  130 人；其中导师端点 5 人）。合格候选不足目标 220 人（差
  65 人），本批取全部 155 人，不编造凑数；本批后候选池余 0 人。
- 本批分层取 155（导师端点最优先）：
  1. 导师端点无简介 5 人全数入选：Martinus Adela Maria Gijs（学生 38）、Hans Peter Herzig（学生 20）、Viktor Kuncak（学生 18）、Mathieu Salzmann（学生 12）、Nicolas Macris（学生 12），学生数降序（同为 12 人者姓名升序）；
     均为 Expand72 新入 EPFL 导师（与 STATE 记录一致，当前基线复算确认）；
     本批前导师端点简介 744/749，本批后 749/749；
  2. 论文 ≥2 篇（非导师端点）24 人全数入选：`paper_count` 降序、
     `weighted.score` 降序次序、姓名升序兜底（6 篇 1 人、4 篇 3 人、3 篇 3 人、2 篇 17 人）；
  3. 学生端点（论文 <2 篇、无导师边）126 人全数入选：姓名升序
     （Ali Naqavi 至 Özgün Kocabiyik；本层 125 人图内论文数为 0、
     1 人为 1 篇）。

## 证据覆盖：graph-only 155 / 带公开页证据 0

本批全部 graph-only（同 expand60–72 口径）：`evidence_url` 留空，
`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认
身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。
后续有公开页证据时逐条升级并补 `evidence_url`。

导师端点 5 人据图内 `advisor_edges` 写指导学生数与学位机构（学位机构
包括École Polytechnique Fédérale de Lausanne），图内 0 篇论文、研究方向未标注。论文作者
24 人沿既有写法：「与 X 等合作的论文作者（图内合著聚类，现职机构与
头衔未核）。研究方向包括 A、B、C。」，X 为图内最高权重合著者，方向由图内
topics 映射取前 3。学生端点 126 人据图内师承记录写导师/学位机构/
年份/关系类型；其中 1 人图内另有 1 篇论文记录，与师承记录是否同一人
未确认（同名合并存疑），不并入简介方向。学位机构与年份只作师承记录
陈述，不升级为现职断言。

未用 Magpie：本批为确定性脚本生成（图内合著聚类/师承边归纳），模型
起草无增益且有编造现职风险；事实口径以 graph.json 为准。

## 领域分布（field_suggest 计数，一人可多标）

device 5、power 1、eda 1、rf 1；共 8 人有标，另 147 人留空（图内无领域
标签）。`field_suggest` 仅图内 `fields` 标签者填，其余留空不推断。

## 校验结果（2027-01-02 实测）

- CSV 恰 155 行（另表头 1 行），姓名唯一 155，全部在
  `nicknames.csv` 内，与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 标注 155 条；`bio_zh`/`bio_en`
  空值 0；`bio_zh` 长度 53–135 字。
- 导师端点 5 人图内论文数均为 0、领域标签均空，简介表述与图内一致；
  学生端点 126 人均有图内师承边。
- repo 既有文件未改动（仅新增本批两产物）。
