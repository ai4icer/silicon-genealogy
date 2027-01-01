# 扩批48 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand48.csv`（100 边，列同
`advisor_edges_expand47.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 5cb87ae；并行批次文件
（bios 等 expand48 文件）未触碰。

口径：沿用 expand7–47——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），evidence_note
逐条引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导各边都入并在 note 标注 codirector (companion co-direction
edge)、不主张唯一导师；relation_type 全记 phd（EPFL「Past EPFL PhD
Students」名单）。

取表说明：取 expand47「余量」恰 100 整表组合第一组，取时重抓三页核
规模与名单原文，实测与 expand47 记录一致：Martin Vetterli 56+4=60
边、Alcherio Martinoli 24+1=25 边、Pearl Pu 13+2=15 边，合计恰
100 边，整表全取、不拆表凑数。三页同源同口径（people.epfl.ch，Past
EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例入边
并在 note 标注 codirector/companion、不主张唯一导师。三位导师全名
（Martin Vetterli、Alcherio Martinoli、Pearl Pu）以 people 页标题/
页内原文为准。名单年份照页原文记。

批内共同指导 0 例（100 名学生本批内各单边）。与既有边共同指导
3 例，均为同论文 DOI 互证：Xiao-Yu Hu (2002，epfl-thesis-2681)
本批 Vetterli 主名单、既有 Rüdiger Urbanke codirector 边
（expand45）；Amin Karbasi (2012，epfl-thesis-5524) 本批 Vetterli
codirector 名单、既有 Urbanke 主边（expand45）；Robert Konsbruck
(2009，epfl-thesis-4390) 本批 Vetterli codirector 名单、既有 Emre
Telatar 主边（expand47）。note 均已互标 companion。

同名身份核查：Pearl Pu 表 Yu Chen (2015，epfl-thesis-6353，论文
《Social Interface and Interaction Design for Group Recommender
Systems》，DOI 落地页核作者 Chen, Yu / 2015）与既有同名 Yu Chen 边
（Columbia 2017、Kahng 名单）为不同论文、不同人，不标 companion，
note 已锚定 EPFL 论文 DOI 并注明不合并；合并时勿挂到图内同名
Yu Chen 节点（ISSCC/ESSCIRC 2023–2024 作者）。同理 Li Chen
(2008，epfl-thesis-4140)、Feng Yang (2012，epfl-thesis-5330) 为
常见名，note 已锚定论文 DOI，图内同名节点（ADC 2023 / 带隙基准
2025 作者）不主张同一人，合并时新建/核身份。Michael Gastpar 图内
已有 stub 节点（既有导师边端点），与本表学生应为同一人。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Martin Vetterli「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/martin.vetterli?lang=en | 56 + 4 人（1999–2025） | 60 | expand47 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 4 人 note 已标注 companion；Hu / Karbasi / Konsbruck 与既有 Urbanke / Telatar 边同论文互标 |
| EPFL people 页 Alcherio Martinoli「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/alcherio.martinoli?lang=en | 24 + 1 人（2007–2024） | 25 | expand47 余量整表，本批重抓实测规模一致；同上；codirector 1 人 note 已标注 companion |
| EPFL people 页 Pearl Pu「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/pearl.pu?lang=en | 13 + 2 人（1999–2023） | 15 | expand47 余量整表，本批重抓实测规模一致；同上；codirector 2 人 note 已标注 companion；Yu Chen 同名身份已核（见上） |

合计入边 100 条（phd 100，其中 codirector/companion 名单 7 条、
另主名单 companion 互标 1 条），年份 1999–2025，导师 3 位，学生
100 名（本批内无双边学生）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 7,955 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复对 0 条。
- 导师既有边：Martin Vetterli 已有 4 条唯一导师边（UC Berkeley
  1995–1998，图内有节点）、Alcherio Martinoli 已有 1 条唯一导师边
  （Caltech 2006，图内有节点），本表与之 0 重叠；Pearl Pu 无既有
  导师边/学生边、图内无同名节点（合并时新建节点）。三位导师均无
  既有学生边。
- 学生中 4 名已有既有学生边（Hu / Karbasi / Konsbruck 同论文共同
  指导互标 companion；Yu Chen 为同名不同人，见上）。图内同名核查
  （graph persons 20,922 条按姓名归一化精确匹配）：除该 4 名与
  Michael Gastpar、Li Chen、Feng Yang 外，其余学生无同名节点、
  无既有学生边。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（36,824 / 39,086 / 27,665 字节），
  导师全名与名单逐人核对（Vetterli 56+4、Martinoli 24+1、Pu
  13+2），原始抓页存私有工作目录（不进公开仓）。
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
  Wulfram Gerstner 45+6、Christophe Ballif 47+3、Boi Faltings
  40+3、Dario Floreano 43、Auke Ijspeert 37+5、Pascal Frossard
  37+5（学生 Xiaowen Dong、Luigi Bagnato 已有 Pierre
  Vandergheynst 既有边，取时核同论文标 companion）、Tobias
  Kippenberg 42、Jürgen Brugger 29+3（slug juergen.brugger）、
  Nicolas Grandjean 28+2（学生 Joachim Ciers、Marlene Glauser、
  Georg Rossbach、Ian Rousseau 已有 Raphaël Butté 既有边，Wei
  Liu 已有 Rüdiger Urbanke 既有边，取时标 companion/核身份）、
  Sabine Süsstrunk 23+4（slug sabine.susstrunk）、Olivier Martin
  26、Volkan Cevher 25（图内有节点）、Christophe Moser 21+4
  （导师已有 Demetri Psaltis 学生边，图内有节点）、Anastasia
  Ailamaki 22、Demetri Psaltis 18+3（导师已有大量既有边、图内有
  节点，本表 21 对与既有边仍 0 重叠）、Mark Pauly 14、George
  Candea 11+2（学生 Rishabh Iyer、Arseniy Zaostrovnykh 已有
  Katerina Argyraki 既有边，取时核同论文标 companion）、Christoph
  Koch 11、Alexandre Schmid 5+6（学生 Mohammad Javad Karimi 已有
  Catherine Dehollain 既有边，取时核同论文标 companion）、James
  Larus 3+2（codirector 2 人均带年份，取时仍逐条核）。
  people.epfl.ch/<slug>?lang=en 同页式，原始抓页已存本批私有工作
  目录；codirector 标注同本批口径。
  恰 100 整表组合示例（任选其一、取时重抓核规模）：Ballif 50 +
  Moser 25 + Cevher 25；Gerstner 51 + Ailamaki 22 + Süsstrunk
  27；Faltings 43 + Floreano 43 + Pauly 14；Faltings 43 + Brugger
  32 + Moser 25；Grandjean 30 + Floreano 43 + Süsstrunk 27；
  Olivier Martin 26 + Kippenberg 42 + Brugger 32。
  已入边勿重取：Christian Enz、Edoardo Charbon、Maher Kayal、
  Sandro Carrara、Philippe Renaud、Rüdiger Urbanke、Pierre-André
  Farine、Mihai Adrian Ionescu、Catherine Dehollain、Katerina
  Argyraki、Jean-Philippe Thiran、Emre Telatar、Martin Vetterli、
  Alcherio Martinoli、Pearl Pu（既有批次已取）。Berkeley EECS
  Faculty 整表索引余 5 张学生边已全部在既有边（见 expand43），
  勿重取。

## Magpie 使用

未用 Magpie：取表由 expand47 余量恰 100 组合（Vetterli 60 +
Martinoli 25 + Pu 15）本批重抓核实后直接凑足、逐行亲自核措辞已
达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
