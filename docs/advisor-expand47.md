# 扩批47 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand47.csv`（100 边，列同
`advisor_edges_expand46.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 22773c4；并行批次文件
（bios、corresponding 等 expand47 文件）未触碰。

口径：沿用 expand7–46——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：取 expand46「余量」恰 100 整表组合示例第一组，取时重抓
两页核规模与名单原文，实测与 expand46 记录一致：Jean-Philippe
Thiran 77+3=80 边、Emre Telatar 17+3=20 边，合计恰 100 边，
整表全取、不拆表凑数。两页同源同口径（people.epfl.ch，Past EPFL
PhD Students 名单带论文 DOI 链接）；codirector 名单按先例入边并在
note 标注 codirector/companion、不主张唯一导师。两位导师全名
（Jean-Philippe Thiran、Emre Telatar）以 people 页标题/页内原文
为准。名单年份照页原文记。

批内共同指导 0 例（100 名学生本批内各单边）。与既有边共同指导
4 例，均为 Telatar 表学生与既有 Olivier Lévêque 边（expand44）
同论文：Marc Desgroseilliers (2015，epfl-thesis-6683)、Serj
Haddad (2017，epfl-thesis-7639)、Alla Merzakreeva (2014，
epfl-thesis-6129) 本批 Telatar 主名单、既有 Lévêque codirector
边；Ayfer Özgür Aydin (2009，epfl-thesis-4483) 本批 Telatar
codirector 名单、既有 Lévêque 主边。note 均已互标 companion。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Jean-Philippe Thiran「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/jean-philippe.thiran?lang=en | 77 + 3 人（2003–2026） | 80 | expand46 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 3 人 note 已标注 companion |
| EPFL people 页 Emre Telatar「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/emre.telatar?lang=en | 17 + 3 人（2004–2025） | 20 | expand46 余量整表，本批重抓实测规模一致；同上；codirector 3 人 note 已标注 companion；Desgroseilliers / Haddad / Merzakreeva / Aydin 与既有 Lévêque 边同论文互标 |

合计入边 100 条（phd 100，其中 codirector/companion 名单 6 条、
另主名单 companion 互标 3 条），年份 2003–2026，导师 2 位，学生
100 名（本批内无双边学生）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,855 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复对 0 条。
- 两位导师均无既有导师边、无既有学生边，图内无同名节点（合并时
  新建节点）。
- 学生中 4 名已有既有学生边（上列 Telatar 表 4 人与既有 Lévêque
  边同论文共同指导，note 互标 companion）。图内同名核查（graph
  persons 20,702 条按姓名归一化精确匹配）：除该 4 名外，其余学生
  无同名节点、无既有学生边。

## 抽检说明

- EPFL 两页 curl 抓取 HTTP 200（44,150 / 36,175 字节），导师全名
  与名单逐人核对（Thiran 77+3、Telatar 17+3），原始抓页存私有
  工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中（含锚文本
  `>姓名 (年份)</a>` 与 `href` 链接）、导师全名在页内命中、与既有边
  重叠 0、内部重复对 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，2027-01-01 本批重抓实测
  名单规模，主导+codirector，均已逐对查重 0 重复，含与本批新边）**：
  Martin Vetterli 56+4（导师已有既有边 8 条、图内有节点；学生
  Xiao-Yu Hu、Amin Karbasi 已有 Rüdiger Urbanke 既有边 expand45，
  取时标 companion）、Christophe Ballif 47+3、Alexandre Schmid
  5+6、Wulfram Gerstner 45+6、Boi Faltings 40+3、Dario Floreano
  43、Auke Ijspeert 37+5、Pascal Frossard 37+5（学生 Xiaowen
  Dong、Luigi Bagnato 已有 Pierre Vandergheynst 既有边 expand44，
  取时标 companion）、Tobias Kippenberg 42、Jürgen Brugger 29+3
  （slug juergen.brugger，jurgen.brugger 返回 404）、Nicolas
  Grandjean 28+2（学生 Joachim Ciers、Marlene Glauser、Georg
  Rossbach、Ian Rousseau 已有 Raphaël Butté 既有边 expand41，
  Wei Liu 已有 Rüdiger Urbanke 既有边 expand45，取时标
  companion/核身份）、Sabine Süsstrunk 23+4、Olivier Martin 26、
  Alcherio Martinoli 24+1（导师已有既有边 2 条、图内有节点）、
  Volkan Cevher 25（图内有节点）、Christophe Moser 21+4（导师
  已有 Demetri Psaltis 学生边 expand35、图内有节点）、Demetri
  Psaltis 18+3（导师已有既有边 64 条、图内有节点，本表 21 对与
  既有边仍 0 重叠）、Anastasia Ailamaki 22、Pearl Pu 13+2（学生
  Yu Chen 已有既有边且为常见名，取时核身份）、Mark Pauly 14、
  George Candea 11+2、Christoph Koch 11、James Larus 3+2（本批
  重抓 codirector 2 人均带年份，未见 expand46 所记无年份条目，
  取时仍逐条核）。people.epfl.ch/<slug>?lang=en 同页式，原始
  抓页已存本批 私有工作目录；codirector 标注同本批口径。
  恰 100 整表组合示例（任选其一、取时重抓核规模）：Vetterli 60 +
  Martinoli 25 + Pu 15；Faltings 43 + Kippenberg 42 + Pu 15。
  已入边勿重取：Christian Enz、Edoardo Charbon、Maher
  Kayal、Sandro Carrara、Philippe Renaud、Rüdiger Urbanke、
  Pierre-André Farine、Mihai Adrian Ionescu、Catherine
  Dehollain、Katerina Argyraki、Jean-Philippe Thiran、Emre
  Telatar（既有批次已取）。Berkeley EECS Faculty 整表索引余
  5 张学生边已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand46 余量恰 100 组合（Thiran 80 + Telatar
20）本批重抓核实后直接凑足、逐行亲自核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：无）。
