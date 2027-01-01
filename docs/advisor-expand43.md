# 扩批43 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand43.csv`（100 边，列同
`advisor_edges_expand42.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 9fedbfd；并行批次文件
（bios/corresponding/institutions 等 expand43 文件）未触碰。

口径：沿用 expand7–42——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 companion edge(s)、不主张唯一导师；
relation_type 全记 phd（EPFL「Past EPFL PhD Students」名单）。

取表说明：expand42 留后续清单给出 EPFL people 整表余量六张。本批按
整表全取、不拆表凑数，取其中四张恰凑足 100 边：David Atienza Alonso
页 38+2=40 边、Andreas Peter Burg 页 17+8=25 边、Paolo Ienne 页
17+2=19 边、Elison Matioli 页 15+1=16 边，合计 100 边。EPFL 页式与
既有 Christian Enz、Maher Kayal、expand42 三表同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector、不主张唯一导师。
四位导师全名（David Atienza Alonso、Andreas Peter Burg、Paolo Ienne、
Elison Matioli）以 people 页标题/页内原文为准。名单年份照页原文记
（含 2026 年 10 条，页内列于 Past 名单并带论文 DOI 链接）。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 David Atienza Alonso「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/david.atienza?lang=en | 38 + 2 人（2013–2026） | 40 | 名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 2 人中 Jeremy Hugues-Felix Constantin 主导边为本批 Burg 表、Mingfei Yu 主导边为 expand42 De Micheli 表，note 已标 companion |
| EPFL people 页 Andreas Peter Burg「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/andreas.burg?lang=en | 17 + 8 人（2013–2026） | 25 | 同上；codirector 8 人中 Ahmed Yasir Dogan 主导边为本批 Atienza 表、Luca Gaetano Amarù 主导边为 expand42 De Micheli 表，note 已标 companion；主导名单 Halil Andac Yigit 的 codirector 边为 expand42 Charbon 表，note 已标 companion |
| EPFL people 页 Paolo Ienne「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/paolo.ienne?lang=en | 17 + 2 人（2006–2026） | 19 | 同上；codirector Ties Jan Henderikus Kluter 主导边为 expand42 Charbon 表，note 已标 companion |
| EPFL people 页 Elison Matioli「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/elison.matioli?lang=en | 15 + 1 人（2019–2026） | 16 | 同上；codirector 1 人 Bartu Karakurt（2025）note 已标注，主导不在本批四表内 |

合计入边 100 条（phd 100），年份 2006–2026，导师 4 位，学生 98 名
（2 名学生同批双边：Jeremy Hugues-Felix Constantin 的 Burg 主导 +
Atienza codirector、Ahmed Yasir Dogan 的 Atienza 主导 + Burg
codirector，均为共同指导、双边都入）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,455 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复 0 条。
- 导师既有情况：四位导师均无既有导师边、无既有学生边；图内有短名
  节点 David Atienza、Andreas Burg（合并时并入既有节点、勿建重名），
  Paolo Ienne、Elison Matioli 图内无同名节点。
- 图内同名核查（graph persons 20,031 条按姓名归一化精确匹配）：
  学生中 7 名有同名节点，note 均已标注合并前核身份——Darong Huang、
  Mingfei Yu（Atienza 组）；Halil Andac Yigit、Luca Gaetano Amarù
  （Burg 组）；Ties Jan Henderikus Kluter（Ienne 组）；
  Mohammad Samizadeh Nikoo、Taifang Wang（Matioli 组）。其中
  Mingfei Yu、Halil Andac Yigit、Luca Gaetano Amarù、
  Ties Jan Henderikus Kluter 另有 expand42 同年同校既有学生边，
  按共同指导 companion 标注。其余学生无同名节点、无既有导师边。

## 抽检说明

- EPFL 四页 curl 抓取 HTTP 200（53,542 / 42,477 / 34,067 / 39,591
  字节），导师全名与名单逐人核对（Atienza 38+2、Burg 17+8、
  Ienne 17+2、Matioli 15+1），原始抓页存
  私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中、导师全名在页内
  命中、与既有边重叠 0、内部重复 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，2027-01-01 本批实测名单
  规模，主导+codirector）**：Babak Falsafi 19+3、Michael Gastpar 9
  （people.epfl.ch/<slug>?lang=en 同页式，原始抓页已存本批
  hidden_files 目录；取前逐对查重，codirector 标注同本批口径）。
  两表合计仅 31 边，不足一整批，后续须另找整表来源补足、勿拆表
  凑数。Berkeley EECS Faculty 整表索引余 5 张（Elad Alon/Bernhard
  Boser/Rikky Muller/Clark Nguyen/Borivoje Nikolic）学生边已全部
  在既有边（经年份页入过），勿重取。

## Magpie 使用

未用 Magpie：取表顺序由 expand42 留后续清单直接给出，四张 EPFL 官方
people 整表恰凑 100 边、逐行亲自核措辞已达标，事实逐页核、模型线索
不作证据，故无需 research 组找线索（实际模型/token：无）。
