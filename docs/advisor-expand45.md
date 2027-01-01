# 扩批45 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand45.csv`（100 边，列同
`advisor_edges_expand44.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 0fdb90d；并行批次文件
（bios/corresponding/institutions 等 expand45 文件）未触碰。

口径：沿用 expand7–44——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：用 expand44 文档「EPFL people 整表余量」三张整表全取、
不拆表凑数：Philippe Renaud 57+2=59 边、Rüdiger Urbanke 20+4=24 边、
Pierre-André Farine 17 边，合计恰 100 边（本批实测规模与 expand44
记录一致）。三页同源同口径（people.epfl.ch，Past EPFL PhD Students
名单带论文 DOI 链接）；codirector 名单按先例入边并在 note 标注
codirector/companion、不主张唯一导师。三位导师全名（Philippe Renaud、
Rüdiger Urbanke、Pierre-André Farine）以 people 页标题/页内原文为准。
名单年份照页原文记。注：Renaud 名单中 Bartlomiej Romanowicz (1997)
的论文链接在页内原文即为 `http://dx.doi.org/10.5075/epfl-thesis-`
（编号缺失），note 照原文引、未补造编号。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Philippe Renaud「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/philippe.renaud?lang=en | 57 + 2 人（1997–2023） | 59 | expand44 留后续整表；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*，Romanowicz 一条编号缺失照原文），note 逐条引名单原文与 DOI；codirector 2 人 note 已标注 companion，主导不在本批三表内 |
| EPFL people 页 Rüdiger Urbanke「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/rudiger.urbanke?lang=en | 20 + 4 人（2002–2025） | 24 | expand44 留后续整表；同上；codirector 4 人 note 已标注 companion，主导不在本批三表内 |
| EPFL people 页 Pierre-André Farine「Past EPFL PhD Students」 | https://people.epfl.ch/pierre-andre.farine?lang=en | 17 人（2010–2018） | 17 | expand44 留后续整表；同上，无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector/companion 6 条），年份
1997–2025，导师 3 位，学生 100 名（本批内无学生双边、无学生已有
既有学生边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,655 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复 0 条。
- 三位导师均无既有导师边、无既有学生边，图内无同名节点；100 名学生
  均无既有学生边（无共同指导 companion 需与既有边互标，codirector
  6 条仅按本页名单标注）。
- 图内同名核查（graph persons 20,331 条按姓名归一化精确匹配）：
  学生中 3 名有同名节点，note 已标注合并前核身份——Jens Anders
  （Renaud 表）、Youssef Tawk 与 Chao Wang（Farine 表；Chao Wang
  为常见名，更须核身份勿直接并入）。其余学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（31,414 / 42,267 / 28,159 字节），
  导师全名与名单逐人核对（Renaud 57+2、Urbanke 20+4、Farine 17），
  原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中（含锚文本
  `>姓名 (年份)</a>` 与 `href` 链接）、导师全名在页内命中、与既有边
  重叠 0、内部重复 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，2027-01-01 本批实测名单
  规模，主导+codirector，均已逐对查重 0 重复）**：Mihai Adrian
  Ionescu 58+2（slug 为 adrian.ionescu，学生 Ji Cao 已有
  H.-S. Philip Wong 既有边、取时核身份并标 companion）、Martin
  Vetterli 56+4（导师已有既有边 8 条、学生与既有边 0 重叠，合并时
  并入既有节点）、Christophe Ballif 47+3、Catherine Dehollain
  19+7（学生 Roberto La Rosa、Naci Pekçokgüler 已有 Andreas Peter
  Burg 既有边 expand43，取时标 companion）、Emre Telatar 17+3
  （学生 Marc Desgroseilliers、Serj Haddad、Alla Merzakreeva、
  Ayfer Özgür Aydin 已有 Olivier Lévêque codirector 既有边
  expand44，取时标 companion）、Alexandre Schmid 5+6
  （people.epfl.ch/<slug>?lang=en 同页式，原始抓页已存本批
  hidden_files 目录；codirector 标注同本批口径）。余量六表任意
  整表组合均凑不出恰好 100（如 60+26+11=97、50+26+20=96），
  下一批须另探 EPFL people 同页式整表补足。已入边勿重取：
  Christian Enz、Edoardo Charbon、Maher Kayal、Sandro Carrara
  （既有批次已取）。Berkeley EECS Faculty 整表索引余 5 张学生边
  已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand44 留后续三张整表直接凑足恰好 100 边、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
