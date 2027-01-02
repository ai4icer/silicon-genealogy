# 扩批70 简介（+220，graph-only）

日期：2027-01-02。产出 `data/bios_expand70.csv`（220 行，列同
`bios_expand69.csv`）；待合并时追加到主表 `data/bios.csv`。生成脚本存
私有工作目录（不进公开仓），只读 repo 既有文件、仅写本批 CSV，未
build/commit/push，未碰并行批次文件。基线 HEAD f21383b（Expand69）。

## 对象与排序口径

- 来源：`graph.json` 中有诨号（`data/nicknames.csv`）、无简介者；排除
  全部既有 `data/bios*.csv` 已有姓名与图内已有 `bio_zh` 者。同名多节点
  按论文数（次序 weighted.score）取最高者计一人。
- 排除后合格候选 451 人（论文 ≥2 篇 70 人、1 篇 1 人、0 篇 380 人；
  其中导师端点 4 人）。候选池较上批余量 289 人回升，系 Expand69 合并
  后诨号自动扩新入实质学者所致。
- 本批分层取 220（导师端点最优先）：
  1. 导师端点无简介 4 人（Expand69 新入 EPFL 导师全数入选）：Murat
     Kunt（学生 47）、Rachid Cherkaoui（20）、Francesco Mondada
     （17）、Marc Ilegems（16），学生数降序；本批后导师端点简介
     736/736；
  2. 论文 ≥2 篇（非导师端点）70 人全数入选：`paper_count` 降序、
     `weighted.score` 降序次序、姓名升序兜底（10 篇 1 人、9 篇 1 人、
     8 篇 2 人、7 篇 2 人、6 篇 1 人、4 篇 3 人、3 篇 20 人、2 篇
     40 人）；
  3. 学生端点（论文 <2 篇、无导师边）146 人：姓名升序补足（池内
     377 人，取 Alexey Gribovskiy 至 Yiu-fai Isaac Wong；下一名
     Yixuan Cao 未入选；本层 146 人图内论文数均为 0）。
- 本批后候选池余 231 人。

## 证据覆盖：graph-only 220 / 带公开页证据 0

本批全部 graph-only（同 expand60–69 口径）：`evidence_url` 留空，
`evidence_note` 标注 graph-only 与图内依据，并声明本批未以公开页确认
身份、现职机构与头衔未核、不作推断；同名存疑者不强行匹配公开页。
后续有公开页证据时逐条升级并补 `evidence_url`。

导师端点 4 人据图内 `advisor_edges` 写指导学生数与学位机构（均为
École Polytechnique Fédérale de Lausanne），图内 0 篇论文、研究方向
未标注。论文作者 70 人沿既有写法：「与 X 等合作的论文作者（图内
合著聚类，现职机构与头衔未核）。研究方向包括 A、B、C。」，X 为图内
最高权重合著者，方向由图内 topics 映射取前 3。学生端点 146 人据图内
师承记录写导师/学位机构/年份/关系类型，图内无论文记录。学位机构与
年份只作师承记录陈述，不升级为现职断言。

未用 Magpie：本批为确定性脚本生成（图内合著聚类/师承边归纳），模型
起草无增益且有编造现职风险；事实口径以 graph.json 为准。

## 领域分布（field_suggest 计数，一人可多标）

digital 5、eda 4、device 3、power 2、serdes 1；共 15 人有标，另
205 人留空（图内无领域标签）。`field_suggest` 仅图内 `fields` 标签者
填，其余留空不推断。

## 校验结果（2027-01-02 实测）

- CSV 恰 220 行（另表头 1 行），姓名唯一 220，全部在
  `nicknames.csv` 内，与全部既有 `bios*.csv` 重名 0。
- `evidence_url` 非空 0 条；graph-only 标注 220 条；`bio_zh`/`bio_en`
  空值 0；`bio_zh` 长度 54–179 字。
- 导师端点 4 人图内论文数均为 0、领域标签均空，简介表述与图内一致；
  学生端点 146 人均有图内师承边。
- repo 既有文件未改动（仅新增本批两产物）。
