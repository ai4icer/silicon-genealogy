# 扩批52 师承边（+100 边，未合并）

日期：2027-01-02。产出 `data/advisor_edges_expand52.csv`（100 边，列同
`advisor_edges_expand51.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD b84807e；并行批次文件未触碰。

口径：沿用 expand7–51——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：取 expand51「余量」恰 100 整表组合示例第一组，取时重抓三页核
规模与名单原文，实测与 expand51 记录一致：Auke Ijspeert 37+5=42
边、Jürgen Brugger 29+3=32 边（slug juergen.brugger）、Olivier
Martin 26 边，合计恰 100 边，整表全取、不拆表凑数。三页同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector/companion、不主张
唯一导师。三位导师全名（Auke Ijspeert、Jürgen Brugger、Olivier
Martin）以 people 页标题/页内原文为准。名单年份照页原文记（含页上记
2026 的条目）。本批 100 条论文链接均带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。

与既有边共同指导 2 例（同论文 DOI 核对一致、note 已标注 companion）：
Ludovic Daler（2015，epfl-thesis-6608）本批为 Ijspeert codirector
边，既有 Dario Floreano 主导边在 expand51/主表；Grégory Mermoud
（2012，epfl-thesis-5392）本批为 Brugger codirector 边，既有
Alcherio Martinoli 主导边在 expand48/主表。其余 codirector 名单
6 条（Alexandros Anastasiadis、Ali Reza Manzoori、Zeynep Özge
Orhan、Pembe Gizem Ozdil、Mirjana Banjevic、Enrica Montinaro）
note 已标注 companion、不主张唯一导师，其主导师边不在既有边内、待
后续批次整表取到时互标。批内共同指导 0 例。

同名身份核查：图内同名节点（graph persons 21,593 条按姓名归一化
精确匹配）学生命中 3 名——Ludovic Daler、Grégory Mermoud 均为既有
边 stub 节点，与本表学生为同一人（同论文 DOI 核对一致，见上）；
Chen Yan（2017，epfl-thesis-7941）图内同名节点为 2024–2026 年
论文作者、与本表学生无证据为同一人，note 已锚定论文 DOI，合并时
新建/核身份、勿挂同名节点。其余学生无图内同名节点；Ya Wang、
Henry Yu、Xiaolong Wang 等常见名 note 已锚定论文 DOI，合并时
新建/核身份、勿挂同名节点。导师侧：Auke Ijspeert、Jürgen
Brugger、Olivier Martin 图内均无同名节点、无既有边，合并时新建
节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Auke Ijspeert「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/auke.ijspeert?lang=en | 37 + 5 人（2007–2026） | 42 | expand51 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 5 人 note 已标注 companion，其中 Ludovic Daler 与既有 Dario Floreano 主导边同论文标注 companion |
| EPFL people 页 Jürgen Brugger「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/juergen.brugger?lang=en | 29 + 3 人（2006–2025） | 32 | expand51 余量整表，本批重抓实测规模一致；同上；codirector 3 人 note 已标注 companion，其中 Grégory Mermoud 与既有 Alcherio Martinoli 主导边同论文标注 companion |
| EPFL people 页 Olivier Martin「Past EPFL PhD Students」 | https://people.epfl.ch/olivier.martin?lang=en | 26 人（2008–2023） | 26 | expand51 余量整表，本批重抓实测规模一致；同上；无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector/companion 名单 8 条），
年份 2006–2026，导师 3 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 8,355 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。
- 导师既有边：三位导师均无既有导师边、无既有学生边，图内均无节点。
- 学生中 2 名已有既有学生边（Ludovic Daler 的 Dario Floreano 边、
  Grégory Mermoud 的 Alcherio Martinoli 边，均为同论文 companion，
  见上）。图内同名核查（graph persons 21,593 条按姓名归一化精确
  匹配）：命中 3 名（同上三人，Chen Yan 为同名不同人、勿挂），其余
  学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（49,368 / 53,109 / 43,404 字节），
  导师全名与名单逐人核对（Ijspeert 37+5、Brugger 29+3、Olivier
  Martin 26），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中（含锚文本
  `>姓名 (年份)</a>` 与 `href` 链接；1 条姓名含撇号，页上为 HTML
  实体、解码后命中）、导师全名在页内命中、codirector 标注与页上
  名单分区位置 100/100 一致、与既有边重叠 0、内部重复对 0、
  Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，规模为 expand49–51 实测、
  取时重抓核规模，主导+codirector）**：
  Pascal Frossard 37+5（学生 Xiaowen Dong、Luigi Bagnato 已有
  Pierre Vandergheynst 既有边，取时核同论文标 companion）、Tobias
  Kippenberg 42、Nicolas Grandjean 28+2（学生 Joachim Ciers、
  Marlene Glauser、Georg Rossbach、Ian Rousseau 已有 Raphaël
  Butté 既有边，Wei Liu 已有 Rüdiger Urbanke 既有边，取时标
  companion/核身份）、Demetri Psaltis 18+3（导师已有大量既有边、
  图内有节点；学生 Niyazi Ulas Dinç、Leo Hsieh Jih-Liang Hsieh、
  Ilker Oguz、Ugur Tegin 已有 Christophe Moser expand49 边，取时
  核同论文标 companion）、George Candea 11+2（学生 Rishabh Iyer、
  Arseniy Zaostrovnykh 已有 Katerina Argyraki 既有边，取时核
  同论文标 companion）、Christoph Koch 11、Alexandre Schmid 5+6
  （学生 Mohammad Javad Karimi 已有 Catherine Dehollain 既有边，
  取时核同论文标 companion）、James Larus 3+2（codirector 2 人均带
  年份，取时仍逐条核）。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（任选其一、取时重抓核规模并逐对查重）：
  Frossard 42 + Kippenberg 42 + Koch 11 + Larus 5；Frossard 42 +
  Kippenberg 42 + Schmid 11 + Larus 5。余量其余整表（Grandjean 30、
  Psaltis 21、Candea 13 及未用之 Koch/Schmid 11）单靠本清单凑不出
  恰 100，后续批次须另测新整表补齐、不拆表凑数。
  已入边勿重取：Christian Enz、Edoardo Charbon、Maher Kayal、
  Sandro Carrara、Philippe Renaud、Rüdiger Urbanke、Pierre-André
  Farine、Mihai Adrian Ionescu、Catherine Dehollain、Katerina
  Argyraki、Jean-Philippe Thiran、Emre Telatar、Martin Vetterli、
  Alcherio Martinoli、Pearl Pu、Christophe Ballif、Christophe
  Moser、Volkan Cevher、Wulfram Gerstner、Anastasia Ailamaki、
  Sabine Süsstrunk、Boi Faltings、Dario Floreano、Mark Pauly、
  Auke Ijspeert、Jürgen Brugger、Olivier Martin（既有批次已取）。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand51 余量恰 100 组合（Ijspeert 42 +
Brugger 32 + Olivier Martin 26）本批重抓核实后直接凑足、逐行亲自核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
