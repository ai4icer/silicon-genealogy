# 扩批54 师承边（+100 边，未合并）

日期：2027-01-02。产出 `data/advisor_edges_expand54.csv`（100 边，列同
`advisor_edges_expand53.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 6749cb0；并行批次文件未触碰。

口径：沿用 expand7–53——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand53「余量」四整表（取时重抓四页核规模与名单原文，
实测与 expand53 记录一致：Nicolas Grandjean 28+2=30 边、Demetri
Psaltis 18+3=21 边、George Candea 11+2=13 边、Alexandre Schmid
5+6=11 边，合计 75 边），再另测新整表补齐恰 100：Martin Jaggi
11+3=14 边、Edouard Bugnion 9+2=11 边，合计 25 边；六整表全取、
不拆表凑数，总计恰 100 边。六页同源同口径（people.epfl.ch，Past
EPFL PhD Students 名单带论文 DOI 链接）；codirector 名单按先例入边
并在 note 标注 codirector/companion、不主张唯一导师。六位导师全名以
people 页标题/页内原文为准。名单年份照页原文记（含页上记 2026 的
条目）。本批 100 条论文链接均带编号（dx.doi.org/10.5075/epfl-thesis-*），
无无编号链接。

与既有边共同指导 20 例（同论文 DOI 核对一致、note 已标注 companion）：
主导名单边配既有 codirector 边 12 例——Joachim Ciers、Marlene
Glauser、Georg Rossbach、Ian Rousseau（Grandjean 主导，既有 Raphaël
Butté codirector 边）、Niyazi Ulas Dinç（Psaltis 主导，既有 Christophe
Moser codirector 边）、Rishabh Iyer（Candea 主导，既有 Katerina
Argyraki codirector 边）、Mohammad Javad Karimi（Schmid 主导，既有
Catherine Dehollain codirector 边）、Tao Lin（Jaggi 主导，既有 Babak
Falsafi codirector 边）、Seyedmahyar Emami、Adrien Ghosn（Bugnion
主导，既有 James Larus codirector 边，expand53）、Stanko Novakovic
（Bugnion 主导，既有 Babak Falsafi codirector 边）、Mia Primorac
（Bugnion 主导，既有 Katerina Argyraki codirector 边）；codirector
名单边配既有主导边 8 例——Leo Hsieh Jih-Liang Hsieh、Ilker Oguz、
Ugur Tegin（Psaltis codirector，既有 Christophe Moser 主导边）、
Arseniy Zaostrovnykh（Candea codirector，既有 Katerina Argyraki
主导边）、Mario Paulo Drumond Lages De Oliveira、Simla Burcu Harma
（Jaggi codirector，既有 Babak Falsafi 主导边）、Alexandros Daglis
（Bugnion codirector，既有 Babak Falsafi 主导边）、Jonas Fietz
（Bugnion codirector，既有 Katerina Argyraki 主导边）。其余 codirector
名单 10 条（Grandjean 2、Candea 的 Radu Banabic、Schmid 6、Jaggi 1）
note 已标注 companion、不主张唯一导师，其主导师边不在既有边内、待
后续批次整表取到时互标。codirector 名单边共 18 条，companion 标注
共 30 条（18 codirector + 12 主导名单配既有 codirector）。批内共同
指导 0 例。

身份存疑 1 例（已入边、note 已锚定）：Wei Liu（2019，Grandjean 主导
名单，epfl-thesis-9746）与既有 Rüdiger Urbanke 边下的「Wei Liu
(2019)」论文链接不同（epfl-thesis-9757），非同论文、不标 companion
共同指导；是否同一人未证实，合并时按论文 DOI 核身份、勿仅凭姓名挂
既有 stub 节点。

同名身份核查：图内同名节点（graph persons 21,813 条按姓名归一化
精确匹配）学生命中 23 名——其中 20 名为既有边 stub 节点、与本表
学生为同一人（同论文 DOI 核对一致，见上共同指导 20 例）；Wei Liu
为既有边 stub、身份存疑（见上）；Yao Chen（2024，epfl-thesis-10259）、
Xin Yang（2014，epfl-thesis-6457）、Mahsa Shoaran（2015，
epfl-thesis-6580）图内有同名节点、无证据为同一人，note 已锚定论文
DOI，合并时新建/核身份、勿直接挂同名节点。Danxuan Chen 等常见名
note 已锚定论文 DOI。其余学生无图内同名节点。导师侧：Demetri
Psaltis 图内有既有 stub 节点（既有导师边 64 行含主表与批次重复
口径），合并时挂既有节点；Nicolas Grandjean、George Candea、
Alexandre Schmid、Martin Jaggi、Edouard Bugnion 图内均无同名节点、
无既有边，合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Nicolas Grandjean「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/nicolas.grandjean?lang=en | 28 + 2 人（2008–2024） | 30 | expand53 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；主导名单 4 人与既有 Raphaël Butté codirector 边同论文标注 companion；Wei Liu 与既有 Urbanke 边论文不同、note 已锚定核身份；codirector 2 人 note 已标注 companion |
| EPFL people 页 Demetri Psaltis「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/demetri.psaltis?lang=en | 18 + 3 人（2012–2025） | 21 | expand53 余量整表，本批重抓实测规模一致；同上；导师已有既有边与图内节点；主导名单 Niyazi Ulas Dinç 与既有 Christophe Moser codirector 边同论文、codirector 3 人与既有 Christophe Moser 主导边同论文，均标注 companion |
| EPFL people 页 George Candea「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/george.candea?lang=en | 11 + 2 人（2011–2025） | 13 | expand53 余量整表，本批重抓实测规模一致；同上；主导名单 Rishabh Iyer 与既有 Katerina Argyraki codirector 边同论文、codirector Arseniy Zaostrovnykh 与既有 Katerina Argyraki 主导边同论文，均标注 companion |
| EPFL people 页 Alexandre Schmid「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/alexandre.schmid?lang=en | 5 + 6 人（2009–2024） | 11 | expand53 余量整表，本批重抓实测规模一致；同上；主导名单 Mohammad Javad Karimi 与既有 Catherine Dehollain codirector 边同论文标注 companion；codirector 6 人 note 已标注 companion |
| EPFL people 页 Martin Jaggi「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/martin.jaggi?lang=en | 11 + 3 人（2020–2026） | 14 | 本批新测整表，与 Bugnion 合计补齐 25；同上；主导名单 Tao Lin 与既有 Babak Falsafi codirector 边同论文、codirector 2 人与既有 Babak Falsafi 主导边同论文，均标注 companion |
| EPFL people 页 Edouard Bugnion「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/edouard.bugnion?lang=en | 9 + 2 人（2017–2026） | 11 | 本批新测整表，与 Jaggi 合计补齐 25；同上；主导名单 4 人与既有 James Larus / Babak Falsafi / Katerina Argyraki codirector 边同论文、codirector 2 人与既有 Babak Falsafi / Katerina Argyraki 主导边同论文，均标注 companion |

合计入边 100 条（phd 100，其中 codirector 名单 18 条、companion
标注 30 条），年份 2008–2026，导师 6 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 8,555 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。
- 导师既有边：Demetri Psaltis 有既有导师边（Caltech 时期等）；
  Nicolas Grandjean、George Candea、Alexandre Schmid、Martin
  Jaggi、Edouard Bugnion 均无既有导师边、无既有学生边。
- 学生中 21 名已有既有学生边（20 名同论文 companion + Wei Liu
  异论文存疑，见上）。图内同名核查（graph persons 21,813 条按姓名
  归一化精确匹配）：命中 23 名（同上，Yao Chen、Xin Yang、Mahsa
  Shoaran 为同名未证实、勿直接挂，Wei Liu 身份存疑），其余学生无
  同名节点。

## 抽检说明

- EPFL 六页 curl 抓取 HTTP 200（46,898 / 35,334 / 35,370 /
  34,297 / 36,545 / 41,841 字节），导师全名与名单逐人核对
  （Grandjean 28+2、Psaltis 18+3、Candea 11+2、Schmid 5+6、
  Jaggi 11+3、Bugnion 9+2），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页内命中、codirector 标注与页上名单分区
  位置 100/100 一致、与既有边重叠 0、内部重复对 0、Rebeiz 不在
  表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（本批新测，规模为 2027-01-02 实测、取时
  重抓核规模，主导+codirector；下列均已与既有边查重、整表重复边
  0 条）**：
  Hervé Bourlard 78+1、Michael Graetzel 70+8、Hubert Girault
  62+0、Rachid Guerraoui 43+3、Karl Aberer 43+1、László Forró
  42+2、Paul Dyson 37+3、Michaël Unser 38+0、Jérôme Waser 34+2、
  Jean-Pierre Hubaux 30+3、Serge Vaudenay 30+0、Nicolai Cramer
  30+0、Xile Hu 31+0、Bart Deplancke 27+5、Francesco Stellacci
  27+1、Kevin Sivula 23+5、Alfio Quarteroni 35+0、Dimitri Van De
  Ville 22+5、Henrik M. Rønnow 25+2、Felix Naef 21+5、Andras Kis
  23+1、Patrick Thiran 16+7、Colin Jones 23+0、Denis Gillet
  18+1、Esther Amstad 18+0、Fabrizio Carbone 15+3、Alireza Karimi
  8+7、Willy Zwaenepoel 14+1、Daniel Kressner 14+0、Carlotta
  Guiducci 11+1、Vincenzo Savona 12+0、Alexandre Alahi 10+1、
  Oleg Yazyev 7+1、Romain Fleury 7+1、Amir Zamir 5+1、Giuseppe
  Carleo 6+0、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0、
  Nicolas Flammarion 5+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Michaël Unser 38 +
  Jérôme Waser 36 + Felix Naef 26；Jean-Pierre Hubaux 33 + Bart
  Deplancke 32 + Alfio Quarteroni 35；Karl Aberer 44 + László
  Forró 44 + Carlotta Guiducci 12；Rachid Guerraoui 46 + Paul
  Dyson 40 + Daniel Kressner 14。
  已入边勿重取：expand53 清单所列各导师，及本批 Nicolas
  Grandjean、Demetri Psaltis（EPFL 名单）、George Candea、
  Alexandre Schmid、Martin Jaggi、Edouard Bugnion；另本批实测
  整表已全部在既有边、勿重取：Andreas Peter Burg 17+8、Anja
  Skrivervik 21+0、Babak Falsafi 19+3、David Atienza Alonso
  38+2、Elison Matioli 15+1、Giovanni De Micheli 35+6、Michael
  Gastpar 9+0、Paolo Ienne 17+2。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand53 余量四整表（75 边）加本批亲自新测
EPFL people 整表（Jaggi 14 + Bugnion 11 = 25 边）凑足、逐行亲自
核措辞已达标，事实逐页核、模型线索不作证据，故无需 research 组找
线索（实际模型/token：无）。
