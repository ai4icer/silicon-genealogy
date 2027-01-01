# 扩批58 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand58.csv`（100 边，列同
`advisor_edges_expand57.csv`），并已追加到主表 `data/advisor_edges.csv`
（8,954 → 9,054 行边，追加前备份存私有工作目录）；未改 graph/site，
未 build、未 commit/push。开工基线 HEAD 2e811d0；并行批次文件未触碰。

口径：沿用 expand7–57——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand57「EPFL people 整表余量」恰 100 组合示例第一组
（取时重抓三页核规模与名单原文，实测与 expand57 记录一致：Rachid
Guerraoui 43+3=46 边、Paul Dyson 37+3=40 边、Daniel Kressner
14+0=14 边，合计恰 100 边）；三整表全取、不拆表凑数。三页同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector/companion、不主张
唯一导师。三位导师全名以 people 页标题/页内原文为准。名单年份照页
原文记（含 Guerraoui 主名单与 codirector 名单、Dyson 主名单、Kressner
主名单记 2026 的条目）。本批 100 条论文链接全带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。codirector 名单
6 条（Guerraoui 3、Dyson 3）note 已标注 companion、不主张唯一导师，
其主导师边不在既有边内、待后续批次整表取到时互标。批内共同指导
0 例。本批 100 条论文 DOI 与全部既有边 note 逐条核对，仅 1 例同论文
既有边：Radu Banabic（2015，epfl-thesis-6735）既有边为 expand54
入图的 George Candea codirector companion 边，本批 Guerraoui 主名单
边为其主导师边、note 已互标，非重复、非争议。

同名身份核查：图内同名节点（graph persons 22,583 条按姓名归一化
精确匹配）学生命中 1 名——Radu Banabic，即上条同人（已有 Candea
companion 学生边），合并时挂同一节点。常见名 Jingjing Wang（2018，
epfl-thesis-8761）与 Lu Chen（2021，epfl-thesis-8262，codirector
名单）图内无同名节点，note 已锚定论文 DOI 并注明勿直接挂同名节点。
别名候选核查（同首名+同姓、中间名不同）：Wei-Tse Lee（2022，
epfl-thesis-9979）与图内 Wei Chun Lee、Wei-En Lee 中间名不同、
判为不同人，合并时新建节点。其余学生无图内同名节点。导师侧：
Rachid Guerraoui、Paul Dyson、Daniel Kressner 图内均无同名节点、
无既有边（导师边/学生边均 0），合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Rachid Guerraoui「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/rachid.guerraoui?lang=en | 43 + 3 人（2000–2026） | 46 | expand57 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接；Radu Banabic 主名单边与既有 Candea companion 边 note 已互标；Jingjing Wang 常见名 note 已锚定核身份；codirector 3 人 note 已标注 companion |
| EPFL people 页 Paul Dyson「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/paul.dyson?lang=en | 37 + 3 人（2006–2026） | 40 | expand57 余量整表，本批重抓实测规模一致；同上；Lu Chen 常见名 note 已锚定核身份；codirector 3 人 note 已标注 companion |
| EPFL people 页 Daniel Kressner「Past EPFL PhD Students」 | https://people.epfl.ch/daniel.kressner?lang=en | 14 人（2013–2026） | 14 | expand57 余量整表，本批重抓实测规模一致；同上；无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector 名单 6 条、companion
标注 6 条），年份 2000–2026，导师 3 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表追加前备份 + 各批次 +
  slice 文件，不含本批文件，共 8,955 个唯一学生-导师对）按学生-导师
  对（归一化去标点/大小写/重音）去重：重复既有边 0 条（查重剔除
  0 条）；本批内部重复对 0 条。追加后主表 9,054 行边、内部重复对
  0 条。附注：既有唯一对 8,955 比追加前主表 8,954 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，本批未擅自补，待合并时裁定）。
- 导师既有边：Rachid Guerraoui、Paul Dyson、Daniel Kressner 均无
  既有导师边、无既有学生边。
- 学生中 1 名已有既有学生边（Radu Banabic，Candea codirector
  companion 边，与本批主名单边互补，见上）；其余 99 名无既有学生边。
  100 条论文 DOI 与既有边 note 重叠仅 Banabic 1 例（同论文 companion
  互标）。图内同名核查（graph persons 22,583 条按姓名归一化精确
  匹配）：命中 1 名（Radu Banabic，同人），其余学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（39,006 / 41,724 / 32,279 字节），
  导师全名与名单逐人核对（Guerraoui 43+3、Dyson 37+3、Kressner
  14+0），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页标题命中、codirector 标注与页上名单分区
  位置 100/100 一致、三整表全覆盖无缺漏无多余、与既有边重叠 0、
  内部重复对 0、Rebeiz 不在表内、主表尾部 100 行与本批 CSV 逐行
  一致。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand57 本批已取三表后更新，规模为
  2027-01-02 实测、取时重抓核规模，主导+codirector；下列均已与
  既有边查重、整表重复边 0 条）**：
  Hervé Bourlard 78+1、Michael Graetzel 70+8、Hubert Girault
  62+0、Serge Vaudenay 30+0、Nicolai Cramer 30+0、Xile Hu 31+0、
  Francesco Stellacci 27+1、Kevin Sivula 23+5、Dimitri Van De
  Ville 22+5、Henrik M. Rønnow 25+2、Andras Kis 23+1、Patrick
  Thiran 16+7、Colin Jones 23+0、Denis Gillet 18+1、Esther
  Amstad 18+0、Fabrizio Carbone 15+3、Alireza Karimi 8+7、Willy
  Zwaenepoel 14+1、Vincenzo Savona 12+0、Alexandre Alahi 10+1、
  Oleg Yazyev 7+1、Romain Fleury 7+1、Amir Zamir 5+1、Giuseppe
  Carleo 6+0、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0、
  Nicolas Flammarion 5+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Hervé Bourlard 79 +
  Alireza Karimi 15 + Giuseppe Carleo 6；Hubert Girault 62 +
  Colin Jones 23 + Alireza Karimi 15；Michael Graetzel 78 +
  Alexandre Alahi 11 + Giuseppe Carleo 6 + Nicolas Flammarion 5
  （四表）。
  已入边勿重取：expand57 清单所列各导师，及本批 Rachid
  Guerraoui、Paul Dyson、Daniel Kressner；另 expand54 实测整表已
  全部在既有边、勿重取：Andreas Peter Burg 17+8、Anja
  Skrivervik 21+0、Babak Falsafi 19+3、David Atienza Alonso
  38+2、Elison Matioli 15+1、Giovanni De Micheli 35+6、Michael
  Gastpar 9+0、Paolo Ienne 17+2。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand57 余量恰 100 组合（三整表）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
