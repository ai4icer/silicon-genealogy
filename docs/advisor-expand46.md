# 扩批46 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand46.csv`（100 边，列同
`advisor_edges_expand45.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 828eff8；并行批次文件
（bios 等 expand46 文件）未触碰。

口径：沿用 expand7–45——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：expand45 留的 EPFL 余量六表（Ionescu 60、Vetterli 60、
Ballif 50、Dehollain 26、Telatar 20、Schmid 11）任意整表组合凑不出
恰好 100，本批另探 EPFL people 同页式整表 22 张（规模见下「余量」），
取余量两表 + 新探一表整表全取、不拆表凑数：Mihai Adrian Ionescu
58+2=60 边、Catherine Dehollain 19+7=26 边、Katerina Argyraki
11+3=14 边，合计恰 100 边（余量两表本批重抓实测规模与 expand45
记录一致）。三页同源同口径（people.epfl.ch，Past EPFL PhD Students
名单带论文 DOI 链接）；codirector 名单按先例入边并在 note 标注
codirector/companion、不主张唯一导师。三位导师全名（Mihai Adrian
Ionescu、Catherine Dehollain、Katerina Argyraki）以 people 页标题/
页内原文为准（Ionescu 页 slug 为 adrian.ionescu，标题作 Mihai Adrian
Ionescu）。名单年份照页原文记。

批内共同指导 1 例：Wolfgang Amadeus Vitale (2016) 同一论文
（epfl-thesis-6949）同时见于 Ionescu 主名单与 Dehollain codirector
名单，两边都入、note 互标 companion。与既有边共同指导 2 例：
Roberto La Rosa (2022) 本批 Dehollain 主名单、既有 Andreas Peter
Burg codirector 边（expand43，同一论文 epfl-thesis-10099）；Naci
Pekçokgüler (2023) 本批 Dehollain codirector 名单、既有 Andreas
Peter Burg 主边（expand43，同一论文 epfl-thesis-10599），note 均已
互标 companion。Ji Cao (2013，Ionescu 表) 图内已有同名节点且有既有
H.-S. Philip Wong postdoc 边（Stanford，非同阶段共同指导），note 已
标注合并前核身份、未标 companion。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Mihai Adrian Ionescu「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/adrian.ionescu?lang=en | 58 + 2 人（2004–2026） | 60 | expand45 留后续整表；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 2 人 note 已标注 companion；Vitale 与 Dehollain codirector 边同论文互标；Ji Cao 图内同名+既有 postdoc 边已标注核身份 |
| EPFL people 页 Catherine Dehollain「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/catherine.dehollain?lang=en | 19 + 7 人（2009–2024） | 26 | expand45 留后续整表；同上；codirector 7 人 note 已标注 companion；La Rosa / Pekçokgüler 与既有 Burg 边同论文互标，Vitale 与 Ionescu 主边同论文互标 |
| EPFL people 页 Katerina Argyraki「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/katerina.argyraki?lang=en | 11 + 3 人（2012–2026） | 14 | 本批新探同页式整表；同上；codirector 3 人 note 已标注 companion，主导不在本批三表内 |

合计入边 100 条（phd 100，其中 codirector/companion 名单 12 条、
另主名单 companion 互标 2 条），年份 2004–2026，导师 3 位，学生
99 名（Vitale 双边共同指导，其余学生本批内单边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,755 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复对 0 条
  （学生 Vitale 双边为不同导师的共同指导，非重复对）。
- 三位导师均无既有导师边、无既有学生边；Dehollain 图内已有同名
  节点（合并时并入既有节点），Ionescu、Argyraki 图内无同名节点。
- 学生中 3 名已有既有学生边（La Rosa、Pekçokgüler 与既有 Burg 边
  同论文共同指导，note 互标 companion；Ji Cao 既有 Wong postdoc
  边，note 标注核身份）。图内同名核查（graph persons 20,491 条按
  姓名归一化精确匹配）：另有 Yogesh Singh Chauhan、Xiao Liu、
  Kerim Türe、Mustafa Besirli 4 名学生有同名节点，note 已标注合并
  前核身份（Xiao Liu 为常见名，更须核身份勿直接并入）。其余学生
  无同名节点、无既有学生边。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（59,330 / 34,321 / 39,548 字节），
  导师全名与名单逐人核对（Ionescu 58+2、Dehollain 19+7、Argyraki
  11+3），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中（含锚文本
  `>姓名 (年份)</a>` 与 `href` 链接）、导师全名在页内命中、与既有边
  重叠 0、内部重复对 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，2027-01-01 本批实测名单
  规模，主导+codirector，均已逐对查重 0 重复）**：expand45 余量
  未取四表——Martin Vetterli 56+4（导师已有既有边 8 条、图内有
  节点；学生 Xiao-Yu Hu、Amin Karbasi 已有 Rüdiger Urbanke 既有边
  expand45，取时标 companion）、Christophe Ballif 47+3、Emre
  Telatar 17+3（学生 Marc Desgroseilliers、Serj Haddad、Alla
  Merzakreeva、Ayfer Özgür Aydin 已有 Olivier Lévêque codirector
  既有边 expand44，取时标 companion）、Alexandre Schmid 5+6。
  本批新探未取整表——Jean-Philippe Thiran 77+3、Wulfram Gerstner
  45+6、Boi Faltings 40+3、Dario Floreano 43、Auke Ijspeert
  37+5、Pascal Frossard 37+5（学生 Xiaowen Dong、Luigi Bagnato
  已有 Pierre Vandergheynst 既有边 expand44，取时标 companion）、
  Tobias Kippenberg 42、Jürgen Brugger 29+3、Nicolas Grandjean
  28+2（学生 Joachim Ciers、Marlene Glauser、Georg Rossbach、
  Ian Rousseau 已有 Raphaël Butté 既有边 expand41，Wei Liu 已有
  Rüdiger Urbanke 既有边 expand45，取时标 companion/核身份）、
  Sabine Süsstrunk 23+4、Olivier Martin 26、Alcherio Martinoli
  24+1（导师已有既有边 2 条、图内有节点）、Volkan Cevher 25
  （图内有节点）、Christophe Moser 21+4（导师已有 Demetri
  Psaltis 学生边 expand35、图内有节点）、Demetri Psaltis 18+3
  （导师已有既有边 64 条、图内有节点，本表 21 对与既有边仍
  0 重叠）、Anastasia Ailamaki 22、Pearl Pu 13+2（学生 Yu Chen
  已有既有边且为常见名，取时核身份）、Mark Pauly 14、George
  Candea 11+2、Christoph Koch 11、James Larus 3+2（codirector
  名单另有无年份条目未计入规模，取时须逐条核）。people.epfl.ch/
  <slug>?lang=en 同页式，原始抓页已存本批 hidden_files 目录；
  codirector 标注同本批口径。恰 100 整表组合示例（任选其一、
  取时重抓核规模）：Thiran 80 + Telatar 20；Ballif 50 + Telatar
  20 + Grandjean 30；Vetterli 60 + Martinoli 25 + Pu 15；
  Faltings 43 + Kippenberg 42 + Pu 15。已入边勿重取：Christian
  Enz、Edoardo Charbon、Maher Kayal、Sandro Carrara、Philippe
  Renaud、Rüdiger Urbanke、Pierre-André Farine、Mihai Adrian
  Ionescu、Catherine Dehollain、Katerina Argyraki（既有批次已
  取）。探查 slug yusuf.leblebici、christina.fragouli、
  ronan.boulic 返回 404，未猜 slug 强取。Berkeley EECS Faculty
  整表索引余 5 张学生边已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand45 余量两表 + 本批亲自 curl 探得的同页式
整表直接凑足恰好 100 边、逐行亲自核措辞已达标，事实逐页核、模型
线索不作证据，故无需 research 组找线索（实际模型/token：无）。
