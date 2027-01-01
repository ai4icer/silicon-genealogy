# 扩批49 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand49.csv`（100 边，列同
`advisor_edges_expand48.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 747cc93；并行批次文件
（bios 等 expand49 文件）未触碰。

口径：沿用 expand7–48——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：取 expand48「余量」恰 100 整表组合示例第一组，取时重抓三页核
规模与名单原文，实测与 expand48 记录一致：Christophe Ballif 47+3=50
边、Christophe Moser 21+4=25 边、Volkan Cevher 25 边，合计恰
100 边，整表全取、不拆表凑数。三页同源同口径（people.epfl.ch，Past
EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例入边
并在 note 标注 codirector/companion、不主张唯一导师。三位导师全名
（Christophe Ballif、Christophe Moser、Volkan Cevher）以 people 页
标题/页内原文为准。名单年份照页原文记（含页上记 2026 的条目）。

批内共同指导 0 例（100 名学生本批内各单边）。与既有边共同指导
0 例：100 名学生均无既有学生边（逐对查重见下），故无 companion
互标；codirector 名单 7 条（Ballif 3、Moser 4）note 已标注
companion、不主张唯一导师，其主导师边不在既有边内、待后续批次
整表取到时互标（例：Demetri Psaltis 整表含本批 Moser 学生
Niyazi Ulas Dinç、Leo Hsieh Jih-Liang Hsieh、Ilker Oguz、
Ugur Tegin，见余量清单）。

同名身份核查：图内同名节点（graph persons 21,111 条按姓名归一化
精确匹配）仅 2 名学生命中——Cosimo Aprile (2018，
epfl-thesis-8693) 与 Arda Uran (2021，epfl-thesis-9082)，图内
节点均为与 Volkan Cevher 合作的 EPFL 神经记录 SoC 论文
（JSSC 2022 / CICC 2021）作者，与本表学生应为同一人（合著仅作
身份佐证、不作师承证据，师承证据为 people 页名单）。其余 98 名
学生无图内同名节点、无既有学生边；Laura Ding、Hengyu Li、
Qianyi Zhang、Yuting Yang、Yongtao Wu、Zhenyu Zhu 等常见名
note 已锚定论文 DOI，合并时新建/核身份、勿挂同名节点。导师侧：
Christophe Moser 图内已有 stub 节点（既有 Demetri Psaltis
学生边，2001），与本表导师应为同一人；Volkan Cevher 图内已有
节点（JSSC/CICC 论文作者，h-index 记录标注 EPFL），与本表导师
应为同一人；Christophe Ballif 图内无同名节点、无既有边，合并时
新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Christophe Ballif「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/christophe.ballif?lang=en | 47 + 3 人（2011–2026） | 50 | expand48 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 3 人 note 已标注 companion |
| EPFL people 页 Christophe Moser「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/christophe.moser?lang=en | 21 + 4 人（2015–2026） | 25 | expand48 余量整表，本批重抓实测规模一致；同上；codirector 4 人 note 已标注 companion；导师已有 Demetri Psaltis 学生边（2001）、图内有 stub 节点 |
| EPFL people 页 Volkan Cevher「Past EPFL PhD Students」 | https://people.epfl.ch/volkan.cevher?lang=en | 25 人（2014–2026） | 25 | expand48 余量整表，本批重抓实测规模一致；同上；无 codirector 名单；导师图内有节点 |

合计入边 100 条（phd 100，其中 codirector/companion 名单 7 条），
年份 2011–2026，导师 3 位，学生 100 名（本批内无双边学生）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 8,055 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复对 0 条。
- 导师既有边：三位导师均无既有导师边；Christophe Moser 已有
  Demetri Psaltis 学生边（2001，图内 stub 节点），Christophe
  Ballif、Volkan Cevher 无既有学生边（Cevher 图内有论文节点，
  Ballif 图内无节点）。
- 学生中 0 名已有既有学生边。图内同名核查（graph persons
  21,111 条按姓名归一化精确匹配）：除 Cosimo Aprile、Arda Uran
  外，其余学生无同名节点（见上同名身份核查）。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（41,880 / 48,100 / 49,835 字节），
  导师全名与名单逐人核对（Ballif 47+3、Moser 21+4、Cevher 25），
  原始抓页存私有工作目录（不进公开仓）。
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
  Wulfram Gerstner 45+6、Boi Faltings 40+3（学生 Marina Boia、
  Igor Kulev、Valentina Sintsova 已有 Pearl Pu 既有边，取时核
  同论文标 companion）、Dario Floreano 43、Auke Ijspeert 37+5、
  Pascal Frossard 37+5（学生 Xiaowen Dong、Luigi Bagnato 已有
  Pierre Vandergheynst 既有边，取时核同论文标 companion）、
  Tobias Kippenberg 42、Jürgen Brugger 29+3（slug juergen.brugger；
  学生 Grégory Mermoud 已有 Alcherio Martinoli 既有边，取时核
  同论文标 companion）、Nicolas Grandjean 28+2（学生 Joachim
  Ciers、Marlene Glauser、Georg Rossbach、Ian Rousseau 已有
  Raphaël Butté 既有边，Wei Liu 已有 Rüdiger Urbanke 既有边，
  取时标 companion/核身份）、Sabine Süsstrunk 23+4（slug
  sabine.susstrunk；学生 David Hasler、Patrick Vandewalle 已有
  Martin Vetterli 既有边，取时核同论文标 companion）、Olivier
  Martin 26、Anastasia Ailamaki 22、Demetri Psaltis 18+3（导师
  已有大量既有边、图内有节点，本表 21 对与既有边仍 0 重叠；学生
  Niyazi Ulas Dinç、Leo Hsieh Jih-Liang Hsieh、Ilker Oguz、
  Ugur Tegin 已有 Christophe Moser 本批边，取时核同论文标
  companion）、Mark Pauly 14、George Candea 11+2（学生 Rishabh
  Iyer、Arseniy Zaostrovnykh 已有 Katerina Argyraki 既有边，
  取时核同论文标 companion）、Christoph Koch 11、Alexandre
  Schmid 5+6（学生 Mohammad Javad Karimi 已有 Catherine
  Dehollain 既有边，取时核同论文标 companion）、James Larus
  3+2（codirector 2 人均带年份，取时仍逐条核）。
  people.epfl.ch/<slug>?lang=en 同页式，原始抓页已存本批私有工作
  目录；codirector 标注同本批口径。
  恰 100 整表组合示例（任选其一、取时重抓核规模）：Gerstner 51 +
  Ailamaki 22 + Süsstrunk 27；Faltings 43 + Floreano 43 +
  Pauly 14；Grandjean 30 + Floreano 43 + Süsstrunk 27；
  Olivier Martin 26 + Kippenberg 42 + Brugger 32；Ijspeert 42 +
  Brugger 32 + Olivier Martin 26；Faltings 43 + Brugger 32 +
  Pauly 14 + Koch 11。
  已入边勿重取：Christian Enz、Edoardo Charbon、Maher Kayal、
  Sandro Carrara、Philippe Renaud、Rüdiger Urbanke、Pierre-André
  Farine、Mihai Adrian Ionescu、Catherine Dehollain、Katerina
  Argyraki、Jean-Philippe Thiran、Emre Telatar、Martin Vetterli、
  Alcherio Martinoli、Pearl Pu、Christophe Ballif、Christophe
  Moser、Volkan Cevher（既有批次已取）。Berkeley EECS Faculty
  整表索引余 5 张学生边已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand48 余量恰 100 组合（Ballif 50 +
Moser 25 + Cevher 25）本批重抓核实后直接凑足、逐行亲自核措辞已
达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
