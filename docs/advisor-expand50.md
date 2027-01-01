# 扩批50 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand50.csv`（100 边，列同
`advisor_edges_expand49.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD b40d6a1；并行批次文件
（bios 等 expand50 文件）未触碰。

口径：沿用 expand7–49——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：取 expand49「余量」恰 100 整表组合示例第一组，取时重抓三页核
规模与名单原文，实测与 expand49 记录一致：Wulfram Gerstner 45+6=51
边、Anastasia Ailamaki 22 边、Sabine Süsstrunk 23+4=27 边，合计恰
100 边，整表全取、不拆表凑数。三页同源同口径（people.epfl.ch，Past
EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例入边
并在 note 标注 codirector/companion、不主张唯一导师。三位导师全名
（Wulfram Gerstner、Anastasia Ailamaki、Sabine Süsstrunk）以 people
页标题/页内原文为准。名单年份照页原文记（含页上记 2026 的条目）。

批内共同指导 2 例（同论文双边、note 已互标 companion）：Silvio Borer
（2003，epfl-thesis-2826）Gerstner 主导 + Süsstrunk codirector；
Laurence Meylan（2006，epfl-thesis-3588）Süsstrunk 主导 + Gerstner
codirector。与既有边共同指导 2 例（同论文、note 已标注 companion）：
David Hasler（2001，epfl-thesis-2419）与 Patrick Vandewalle（2006，
epfl-thesis-3591）均已有 Martin Vetterli 主导边（expand48），本批入
Süsstrunk codirector 边。其余 codirector 名单 6 条（Gerstner 5、
Süsstrunk 1，扣除上列已互标者）note 已标注 companion、不主张唯一
导师，其主导师边不在既有边内、待后续批次整表取到时互标。

同名身份核查：图内同名节点（graph persons 21,222 条按姓名归一化
精确匹配）学生命中 4 名——Friedemann Zenke（2014，
epfl-thesis-6260），图内节点为 DATE 2023 神经形态/edge-AI 论文作者，
与本表学生应为同一人（主题仅作身份佐证、不作师承证据，师承证据为
people 页名单）；Chen Liu（2022，epfl-thesis-9128，Süsstrunk 影像
方向）与图内 Chen Liu 节点（CICC 2023 雷达 MPSoC 等论文）为常见名、
无证据为同一人，note 已锚定论文 DOI，合并时新建/核身份、勿挂同名
节点；David Hasler、Patrick Vandewalle 图内均为既有 Vetterli 边
stub 节点，与本表学生为同一人（同论文 DOI 核对一致，见上）。其余
学生无图内同名节点；Bin Jin、Chen Liu、Dongqing Wang、Ruofan Zhou
等常见名 note 已锚定论文 DOI，合并时新建/核身份、勿挂同名节点。
导师侧：Wulfram Gerstner、Anastasia Ailamaki、Sabine Süsstrunk
图内均无同名节点、无既有边，合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Wulfram Gerstner「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/wulfram.gerstner?lang=en | 45 + 6 人（2000–2026） | 51 | expand49 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 6 人 note 已标注 companion，其中 Laurence Meylan 与本批 Süsstrunk 主导边同论文互标 |
| EPFL people 页 Anastasia Ailamaki「Past EPFL PhD Students」 | https://people.epfl.ch/anastasia.ailamaki?lang=en | 22 人（2014–2026） | 22 | expand49 余量整表，本批重抓实测规模一致；同上；无 codirector 名单 |
| EPFL people 页 Sabine Süsstrunk「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/sabine.susstrunk?lang=en | 23 + 4 人（2001–2026） | 27 | expand49 余量整表，本批重抓实测规模一致（slug sabine.susstrunk）；同上；codirector 4 人 note 已标注 companion，其中 Silvio Borer 与本批 Gerstner 主导边同论文互标，David Hasler、Patrick Vandewalle 与既有 Martin Vetterli 边同论文标注 companion |

合计入边 100 条（phd 100，其中 codirector/companion 名单 10 条），
年份 2000–2026，导师 3 位，学生 98 名（Silvio Borer、Laurence
Meylan 各双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 8,155 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。
- 导师既有边：三位导师均无既有导师边、无既有学生边，图内均无节点。
- 学生中 2 名已有既有学生边（David Hasler、Patrick Vandewalle 的
  Martin Vetterli 边，均为同论文 companion，见上）。图内同名核查
  （graph persons 21,222 条按姓名归一化精确匹配）：命中 4 名
  （Friedemann Zenke、Chen Liu、David Hasler、Patrick Vandewalle，
  见上同名身份核查），其余学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（46,660 / 38,140 / 44,814 字节），
  导师全名与名单逐人核对（Gerstner 45+6、Ailamaki 22、
  Süsstrunk 23+4），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文逐字命中（含锚文本
  `>姓名 (年份)</a>` 与 `href` 链接）、导师全名在页内命中、与既有边
  重叠 0、内部重复对 0、Rebeiz 不在表内。
  抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（后续批次可用，规模为 expand49 实测、
  取时重抓核规模，主导+codirector）**：
  Boi Faltings 40+3（学生 Marina Boia、Igor Kulev、Valentina
  Sintsova 已有 Pearl Pu 既有边，取时核同论文标 companion）、
  Dario Floreano 43、Auke Ijspeert 37+5、Pascal Frossard 37+5
  （学生 Xiaowen Dong、Luigi Bagnato 已有 Pierre Vandergheynst
  既有边，取时核同论文标 companion）、Tobias Kippenberg 42、
  Jürgen Brugger 29+3（slug juergen.brugger；学生 Grégory
  Mermoud 已有 Alcherio Martinoli 既有边，取时核同论文标
  companion）、Nicolas Grandjean 28+2（学生 Joachim Ciers、
  Marlene Glauser、Georg Rossbach、Ian Rousseau 已有 Raphaël
  Butté 既有边，Wei Liu 已有 Rüdiger Urbanke 既有边，取时标
  companion/核身份）、Olivier Martin 26、Demetri Psaltis 18+3
  （导师已有大量既有边、图内有节点；学生 Niyazi Ulas Dinç、Leo
  Hsieh Jih-Liang Hsieh、Ilker Oguz、Ugur Tegin 已有 Christophe
  Moser expand49 边，取时核同论文标 companion）、Mark Pauly 14、
  George Candea 11+2（学生 Rishabh Iyer、Arseniy Zaostrovnykh
  已有 Katerina Argyraki 既有边，取时核同论文标 companion）、
  Christoph Koch 11、Alexandre Schmid 5+6（学生 Mohammad Javad
  Karimi 已有 Catherine Dehollain 既有边，取时核同论文标
  companion）、James Larus 3+2（codirector 2 人均带年份，取时仍
  逐条核）。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（任选其一、取时重抓核规模并逐对查重）：
  Faltings 43 + Floreano 43 + Pauly 14；Faltings 43 + Brugger 32 +
  Pauly 14 + Koch 11；Olivier Martin 26 + Kippenberg 42 +
  Brugger 32；Ijspeert 42 + Brugger 32 + Olivier Martin 26；
  Faltings 43 + Psaltis 21 + Pauly 14 + Koch 11 + Schmid 11；
  Ijspeert 42 + Olivier Martin 26 + Psaltis 21 + Koch 11。
  已入边勿重取：Christian Enz、Edoardo Charbon、Maher Kayal、
  Sandro Carrara、Philippe Renaud、Rüdiger Urbanke、Pierre-André
  Farine、Mihai Adrian Ionescu、Catherine Dehollain、Katerina
  Argyraki、Jean-Philippe Thiran、Emre Telatar、Martin Vetterli、
  Alcherio Martinoli、Pearl Pu、Christophe Ballif、Christophe
  Moser、Volkan Cevher、Wulfram Gerstner、Anastasia Ailamaki、
  Sabine Süsstrunk（既有批次已取）。Berkeley EECS Faculty
  整表索引余 5 张学生边已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand49 余量恰 100 组合（Gerstner 51 +
Ailamaki 22 + Süsstrunk 27）本批重抓核实后直接凑足、逐行亲自核
措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组找
线索（实际模型/token：无）。
