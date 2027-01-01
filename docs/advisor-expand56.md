# 扩批56 师承边（+100 边，未合并）

日期：2027-01-02。产出 `data/advisor_edges_expand56.csv`（100 边，列同
`advisor_edges_expand55.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD e08fb30；并行批次文件未触碰。

口径：沿用 expand7–55——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand55「EPFL people 整表余量」恰 100 组合示例第一组
（取时重抓三页核规模与名单原文，实测与 expand55 记录一致：Jean-Pierre
Hubaux 30+3=33 边、Bart Deplancke 27+5=32 边、Alfio Quarteroni
35+0=35 边，合计恰 100 边）；三整表全取、不拆表凑数。三页同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector/companion、不主张
唯一导师。三位导师全名以 people 页标题/页内原文为准。名单年份照页
原文记（含页上记 2026 的条目）。本批 97 条论文链接带编号
（dx.doi.org/10.5075/epfl-thesis-*），3 条无编号链接（Hubaux 名单
Pierre-Alain Etique 1995、Jean-Paul Gaspoz 1995、Juan Martins
1996，页上链接即 `http://dx.doi.org/10.5075/epfl-thesis-`，照原文
记、身份以名单姓名+年份锚定）。

与既有边共同指导 1 例：Julia Catharina Cajan（2014，
epfl-thesis-6308）在 Deplancke 页 codirector 名单，本批 note 已标注
companion codirector edge to Felix Naef for the same thesis already
exists in existing edges（Naef 主导边已在主表/expand55）、不主张唯一
导师。其余 codirector 名单 7 条（Hubaux 3、Deplancke 另 4）note 已
标注 companion、不主张唯一导师，其主导师边不在既有边内、待后续批次
整表取到时互标。批内共同指导 0 例。本批 100 条论文 DOI 与全部既有
边 note 逐条核对，除上述 Cajan 外无同论文既有边。

同名身份核查：图内同名节点（graph persons 22,075 条按姓名归一化
精确匹配）学生命中 3 名——Jun Luo（2006，epfl-thesis-3456）、Peng
Chen（2014，epfl-thesis-6118）图内有同名节点、无证据为同一人，note
已锚定论文 DOI 并注明勿直接挂同名节点；Julia Catharina Cajan 图内
同名节点即同论文（epfl-thesis-6308）本人、与既有 Naef 边同人。其余
学生无图内同名节点。导师侧：Jean-Pierre Hubaux、Bart Deplancke、
Alfio Quarteroni 图内均无同名节点、无既有边（导师边/学生边均 0），
合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Jean-Pierre Hubaux「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/jean-pierre.hubaux?lang=en | 30 + 3 人（1995–2023） | 33 | expand55 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接，3 条无编号照原文记（见上）；Jun Luo 常见名 note 已锚定核身份；codirector 3 人 note 已标注 companion |
| EPFL people 页 Bart Deplancke「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/bart.deplancke?lang=en | 27 + 5 人（2012–2026） | 32 | expand55 余量整表，本批重抓实测规模一致；同上；codirector 5 人 note 已标注 companion，其中 Julia Catharina Cajan 与既有 Felix Naef 边同论文互标（见上） |
| EPFL people 页 Alfio Quarteroni「Past EPFL PhD Students」 | https://people.epfl.ch/alfio.quarteroni?lang=en | 35 + 0 人（2001–2018） | 35 | expand55 余量整表，本批重抓实测规模一致；同上；Peng Chen 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中 codirector 名单 8 条、companion
标注 8 条），年份 1995–2026，导师 3 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 8,755 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。
- 导师既有边：Jean-Pierre Hubaux、Bart Deplancke、Alfio Quarteroni
  均无既有导师边、无既有学生边。
- 学生中 1 名已有既有学生边（Julia Catharina Cajan→Felix Naef，
  同论文共同指导 companion，见上）；其余 99 名无既有学生边。100 条
  论文 DOI 与既有边 note 重叠仅 Cajan 1 例（已互标）。图内同名核查
  （graph persons 22,075 条按姓名归一化精确匹配）：命中 3 名（Jun
  Luo、Peng Chen 为同名未证实、勿直接挂；Cajan 为同论文同人，见
  上），其余学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（31,365 / 39,229 / 35,814 字节），
  导师全名与名单逐人核对（Hubaux 30+3、Deplancke 27+5、Quarteroni
  35+0），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页内命中、codirector 标注与页上名单分区
  位置 100/100 一致、与既有边重叠 0、内部重复对 0、Rebeiz 不在
  表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand55 本批已取三表后更新，规模为
  2027-01-02 实测、取时重抓核规模，主导+codirector；下列均已与
  既有边查重、整表重复边 0 条）**：
  Hervé Bourlard 78+1、Michael Graetzel 70+8、Hubert Girault
  62+0、Rachid Guerraoui 43+3、Karl Aberer 43+1、László Forró
  42+2、Paul Dyson 37+3、Serge Vaudenay 30+0、Nicolai Cramer
  30+0、Xile Hu 31+0、Francesco Stellacci 27+1、Kevin Sivula
  23+5、Dimitri Van De Ville 22+5、Henrik M. Rønnow 25+2、Andras
  Kis 23+1、Patrick Thiran 16+7、Colin Jones 23+0、Denis Gillet
  18+1、Esther Amstad 18+0、Fabrizio Carbone 15+3、Alireza Karimi
  8+7、Willy Zwaenepoel 14+1、Daniel Kressner 14+0、Carlotta
  Guiducci 11+1、Vincenzo Savona 12+0、Alexandre Alahi 10+1、
  Oleg Yazyev 7+1、Romain Fleury 7+1、Amir Zamir 5+1、Giuseppe
  Carleo 6+0、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0、
  Nicolas Flammarion 5+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Karl Aberer 44 + László
  Forró 44 + Carlotta Guiducci 12；Rachid Guerraoui 46 + Paul
  Dyson 40 + Daniel Kressner 14；Hervé Bourlard 79 + Alireza
  Karimi 15 + Giuseppe Carleo 6。
  已入边勿重取：expand55 清单所列各导师，及本批 Jean-Pierre
  Hubaux、Bart Deplancke、Alfio Quarteroni；另 expand54 实测整表
  已全部在既有边、勿重取：Andreas Peter Burg 17+8、Anja
  Skrivervik 21+0、Babak Falsafi 19+3、David Atienza Alonso
  38+2、Elison Matioli 15+1、Giovanni De Micheli 35+6、Michael
  Gastpar 9+0、Paolo Ienne 17+2。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand55 余量恰 100 组合（三整表）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
