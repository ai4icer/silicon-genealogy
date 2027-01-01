# 扩批42 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand42.csv`（100 边，列同
`advisor_edges_expand41.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD d0f1b30；并行批次文件
（bios/corresponding/institutions 等 expand42 文件）未触碰。

口径：沿用 expand7–41——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 companion edge(s)、不主张唯一导师；
relation_type 全记 phd（EPFL「Past EPFL PhD Students」名单）。

取表说明：expand41 已取尽 Caltech EE Alumni 可续取部分并续了 EPFL
Maher Kayal、Raphaël Butté 两表，其留置清单给出 EPFL people 整表余量。
本批按整表全取、不拆表凑数，取其中三张恰凑足 100 边：Giovanni De
Micheli 页 35+6=41 边、Edoardo Charbon 页 34+1=35 边、Sandro Carrara
页 14+10=24 边，合计 100 边。EPFL 页式与既有 Christian Enz、Maher
Kayal 边同源同口径（people.epfl.ch，Past EPFL PhD Students 名单带
论文 DOI 链接）；codirector 名单按 Enz/Kayal 先例入边并在 note 标注
codirector、不主张唯一导师。三位导师全名（Giovanni De Micheli、
Edoardo Charbon、Sandro Carrara）以 people 页标题/页内原文为准。
名单年份照页原文记（含 2026 年 11 条，页内列于 Past 名单并带论文
DOI 链接）。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Giovanni De Micheli「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/giovanni.demicheli?lang=en | 35 + 6 人（2009–2026） | 41 | 名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 6 人 note 已标注，其中 4 人（Nima Aliakbari、Julien Michel Ghaye、Francesca Stradolini、Ioulia Tzouvadaki）主导边为本批 Carrara 表、note 已标 companion |
| EPFL people 页 Edoardo Charbon「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/edoardo.charbon?lang=en | 34 + 1 人（2008–2026） | 35 | 同上；codirector 1 人（Halil Andac Yigit，2025）note 已标注，其主导名单在 Andreas Burg 页（未取表，见留后续） |
| EPFL people 页 Sandro Carrara「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/sandro.carrara?lang=en | 14 + 10 人（2012–2026） | 24 | 同上；codirector 10 人中 9 人主导边为本批 De Micheli 表、note 已标 companion，余 1 人 Gözen Köklü 主导不在本批三表内 |

合计入边 100 条（phd 100），年份 2008–2026，导师 3 位，学生 87 名
（13 名学生同批双边：De Micheli 主导 + Carrara codirector 9 名、
Carrara 主导 + De Micheli codirector 4 名，均为共同指导、双边都入）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,355 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复 0 条。
- 导师既有情况：Edoardo Charbon 已有既有导师边（Yongjia Li，
  TU Delft，2015，co-advised）与图内节点；Giovanni De Micheli 与
  Sandro Carrara 图内已有同名节点（De Micheli 另有既有学生边，
  Alberto L. Sangiovanni-Vincentelli，UC Berkeley，1984），
  无既有导师边，合并时并入既有节点。
- 图内同名核查（graph persons 19,863 条按姓名归一化精确匹配）：
  学生中 15 名有同名节点，note 均已标注合并前核身份——Mingfei Yu、
  Jian Zhang（De Micheli 组）；Andrei Ardelean、Jad Benserhir、
  Francesco Gramuglia、Hung-Chi Han、Pouyan Keshavarzian、Yang Lin、
  Chang Liu、Tommaso Milanese、Paul Mos、Preethi Padmanabhan、
  Andrea Ruffino、Jiuxuan Zhao（Charbon 组）；Lin Du（Carrara 组）。
  其中 Hung-Chi Han 另有同名既有学生边（Christian Enz，EPFL，2024，
  与本批同年同校，按共同指导 companion 标注）；Yang Lin（既有边
  Clark Nguyen，UC Berkeley，2014）与 Chang Liu（既有边 Yu-Chong Tai，
  Caltech，1996）身份未假定同一，note 已标注 homonym check、合并
  须谨慎。其余学生无同名节点、无既有导师边。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（44,041 / 55,973 / 72,963 字节），
  导师全名与名单逐人核对（De Micheli 35+6、Charbon 34+1、
  Carrara 14+10），原始抓页存
  `~/workspace/goals/silicon-genealogy-mvp/hidden_files/exp42-advisor/`。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中、导师全名在页内
  命中、与既有边重叠 0、内部重复 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，2027-01-01 本批实测名单
  规模，主导+codirector）**：David Atienza Alonso 38+2、Andreas
  Peter Burg 17+8、Babak Falsafi 19+3、Paolo Ienne 17+2、Elison
  Matioli 15+1、Michael Gastpar 9（people.epfl.ch/<slug>?lang=en
  同页式，原始抓页已存本批 hidden_files 目录；取前逐对查重，
  codirector 标注同本批口径）。跨表 companion 提示：Mingfei Yu
  在 Atienza codirector 名单（本批 De Micheli 主导边已入）、
  Halil Andac Yigit 在 Burg 主导名单（本批 Charbon codirector 边
  已入）、Ties Jan Henderikus Kluter 在 Ienne codirector 名单
  （本批 Charbon 主导边已入）、Luca Gaetano Amarù 在 Burg
  codirector 名单（本批 De Micheli 主导边已入），后续取表时
  note 标 companion。Berkeley EECS Faculty 整表索引余 5 张
  （Elad Alon/Bernhard Boser/Rikky Muller/Clark Nguyen/Borivoje
  Nikolic）学生边已全部在既有边（经年份页入过），勿重取。

## Magpie 使用

未用 Magpie：取表顺序由 expand41 留置清单直接给出，三张 EPFL 官方
people 整表恰凑 100 边、逐行亲自核措辞已达标，事实逐页核、模型线索
不作证据，故无需 research 组找线索（实际模型/token：无）。
