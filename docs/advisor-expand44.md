# 扩批44 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand44.csv`（100 边，列同
`advisor_edges_expand43.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 3952cd2；并行批次文件
（bios 等 expand44 文件）未触碰。

口径：沿用 expand7–43——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 companion edge(s)、不主张唯一导师；
relation_type 全记 phd（EPFL「Past EPFL PhD Students」名单）。

取表说明：expand43 留后续给出 EPFL people 整表余量两张（Babak Falsafi
19+3、Michael Gastpar 9，合计 31 边），不足一整批。本批另探 EPFL
people 同页式整表补足，按整表全取、不拆表凑数：Pierre Vandergheynst
41+3=44 边、Anja Skrivervik 21 边、Olivier Lévêque 1+3=4 边，与
Falsafi 22 + Gastpar 9 合计恰 100 边。五页同源同口径（people.epfl.ch，
Past EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例
入边并在 note 标注 codirector、不主张唯一导师。五位导师全名（Babak
Falsafi、Michael Gastpar、Pierre Vandergheynst、Anja Skrivervik、
Olivier Lévêque）以 people 页标题/页内原文为准。名单年份照页原文记
（含 2026 年 9 条，页内列于 Past 名单并带论文 DOI 链接）。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Babak Falsafi「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/babak.falsafi?lang=en | 19 + 3 人（2013–2026） | 22 | expand43 留后续整表；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 3 人 note 已标注，主导不在本批五表内 |
| EPFL people 页 Michael Gastpar「Past EPFL PhD Students」 | https://people.epfl.ch/michael.gastpar?lang=en | 9 人（2015–2026） | 9 | expand43 留后续整表；同上。导师已有 Berkeley 时期既有边 8 条（主表/expand29 同批重复记），本批 9 名 EPFL 学生与之无重叠、逐对查重 0 重复 |
| EPFL people 页 Pierre Vandergheynst「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/pierre.vandergheynst?lang=en | 41 + 3 人（2005–2026） | 44 | 本批新探整表；同上；codirector Hossein Mamaghanian 主导边为 expand43 Atienza 表，note 已标 companion |
| EPFL people 页 Anja Skrivervik「Past EPFL PhD Students」 | https://people.epfl.ch/anja.skrivervik?lang=en | 21 人（2000–2026） | 21 | 本批新探整表；同上 |
| EPFL people 页 Olivier Lévêque「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/olivier.leveque?lang=en | 1 + 3 人（2009–2017） | 4 | 本批新探整表；同上；codirector 3 人 note 已标注，主导不在本批五表内 |

合计入边 100 条（phd 100），年份 2000–2026，导师 5 位，学生 100 名
（本批内无学生双边；1 名学生与既有边构成共同指导，见查重）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,555 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复 0 条。
- 导师既有情况：Michael Gastpar 已有 Berkeley 既有导师边 8 条（图内
  有同名节点，合并时并入既有节点、勿建重名）；其余四位导师均无既有
  导师边、无既有学生边，图内无同名节点。
- 图内同名核查（graph persons 20,190 条按姓名归一化精确匹配）：
  学生中 1 名有同名节点，note 已标注合并前核身份——Hossein
  Mamaghanian（Vandergheynst codirector 组），另有 expand43 同年
  同校既有学生边（David Atienza Alonso 主导），按共同指导 companion
  标注。其余学生无同名节点、无既有导师边。

## 抽检说明

- EPFL 五页 curl 抓取 HTTP 200（44,632 / 37,334 / 47,035 / 42,657 /
  35,467 字节），导师全名与名单逐人核对（Falsafi 19+3、Gastpar 9、
  Vandergheynst 41+3、Skrivervik 21、Lévêque 1+3），原始抓页存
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
  规模，主导+codirector）**：Mihai Adrian Ionescu 58+2、Philippe
  Renaud 57+2、Martin Vetterli 56+4（导师已有既有边 8 条，取前逐对
  查重）、Christophe Ballif 47+3、Rüdiger Urbanke 20+4、Catherine
  Dehollain 19+7、Emre Telatar 17+3、Pierre-André Farine 17、
  Alexandre Schmid 5+6（people.epfl.ch/<slug>?lang=en 同页式，
  原始抓页已存本批 hidden_files 目录；取前逐对查重，codirector
  标注同本批口径）。已入边勿重取：Christian Enz、Edoardo Charbon、
  Maher Kayal、Sandro Carrara（既有批次已取）。Berkeley EECS
  Faculty 整表索引余 5 张学生边已全部在既有边（见 expand43），
  勿重取。

## Magpie 使用

未用 Magpie：取表由 expand43 留后续两表 + 同页式 EPFL 官方 people
整表探查直接凑足 100 边、逐行亲自核措辞已达标，事实逐页核、模型
线索不作证据，故无需 research 组找线索（实际模型/token：无）。
