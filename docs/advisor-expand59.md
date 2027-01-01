# 扩批59 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand59.csv`（100 边，列同
`advisor_edges_expand58.csv`），并已追加到主表 `data/advisor_edges.csv`
（9,054 → 9,154 行边，追加前备份存私有工作目录）；未改 graph/site，
未 build、未 commit/push。开工基线 HEAD 61fd0b4；并行批次文件未触碰。

口径：沿用 expand7–58——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand58「EPFL people 整表余量」恰 100 组合示例第一组
（取时重抓三页核规模与名单原文，实测与 expand58 记录一致：Hervé
Bourlard 78+1=79 边、Alireza Karimi 8+7=15 边、Giuseppe Carleo
6+0=6 边，合计恰 100 边）；三整表全取、不拆表凑数。三页同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector/companion、不主张
唯一导师。三位导师全名以 people 页标题/页内原文为准。名单年份照页
原文记（含 Karimi、Carleo 主名单记 2026 的条目）。本批 100 条论文
链接全带编号（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。
codirector 名单 8 条（Bourlard 1、Karimi 7）note 已标注 companion、
不主张唯一导师；其中 Datong Chen（2003，epfl-thesis-2863）既有边为
expand47 入图的 Jean-Philippe Thiran 主名单边，本批 Bourlard
codirector 边为其 companion 边、note 已互标，非重复、非争议；其余
7 条 codirector 边主导师边不在既有边内、待后续批次整表取到时互标。
批内共同指导 0 例。本批 100 条论文 DOI 与全部既有边 note 逐条核对，
仅上条 Datong Chen 1 例同论文既有边。

同名身份核查：图内同名节点（graph persons 22,694 条按姓名归一化
精确匹配）学生命中 1 名——Datong Chen，即上条同人（已有 Thiran
主名单学生边），合并时挂同一节点。常见名 Dong Zhang（2006，
epfl-thesis-3709）、Hui Liang（2012，epfl-thesis-5576）、Jie Luo
（2011，epfl-thesis-5233）、Xiao Pu（2018，epfl-thesis-8743）、
Dian Wu（2024，epfl-thesis-11052）、Kevin Smith（2007，
epfl-thesis-3745）、Thomas Meyer（2015，epfl-thesis-6501）、
Daniel Garcia（2006，epfl-thesis-3520，codirector 名单）图内无同名
节点，note 已锚定论文 DOI 并注明勿直接挂同名节点。别名候选核查
（同首名+同姓、中间名不同）：Daniel Garcia 与图内 Daniel D. Garcia
中间名不同、判为不同人，note 已注明、合并时新建节点。其余学生无
图内同名节点。导师侧：Hervé Bourlard、Alireza Karimi、Giuseppe
Carleo 图内均无同名节点、无既有边（导师边/学生边均 0），合并时
新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Hervé Bourlard「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/herve.bourlard?lang=en | 78 + 1 人（2001–2023） | 79 | expand58 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接；Datong Chen codirector 边与既有 Thiran 主名单边 note 已互标；Dong Zhang/Hui Liang/Jie Luo/Xiao Pu/Kevin Smith/Thomas Meyer 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion |
| EPFL people 页 Alireza Karimi「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/alireza.karimi?lang=en | 8 + 7 人（2006–2026） | 15 | expand58 余量整表，本批重抓实测规模一致；同上；Daniel Garcia 常见名 note 已锚定核身份并注明与图内 Daniel D. Garcia 不同人；codirector 7 人 note 已标注 companion |
| EPFL people 页 Giuseppe Carleo「Past EPFL PhD Students」 | https://people.epfl.ch/giuseppe.carleo?lang=en | 6 人（2024–2026） | 6 | expand58 余量整表，本批重抓实测规模一致；同上；Dian Wu 常见名 note 已锚定核身份；无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector 名单 8 条、companion
标注 8 条），年份 2001–2026，导师 3 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表追加前备份 + 各批次 +
  slice 文件，不含本批文件，共 9,055 个唯一学生-导师对）按学生-导师
  对（归一化去标点/大小写/重音）去重：重复既有边 0 条（查重剔除
  0 条）；本批内部重复对 0 条。追加后主表 9,154 行边、内部重复对
  0 条。附注：既有唯一对 9,055 比追加前主表 9,054 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，本批未擅自补，待合并时裁定）。
- 导师既有边：Hervé Bourlard、Alireza Karimi、Giuseppe Carleo 均无
  既有导师边、无既有学生边。
- 学生中 1 名已有既有学生边（Datong Chen，Thiran 主名单边，与本批
  Bourlard codirector companion 边互补，见上）；其余 99 名无既有
  学生边。100 条论文 DOI 与既有边 note 重叠仅 Datong Chen 1 例
  （同论文 companion 互标）。图内同名核查（graph persons 22,694 条
  按姓名归一化精确匹配）：命中 1 名（Datong Chen，同人），其余学生
  无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（34,604 / 39,999 / 46,840 字节），
  导师全名与名单逐人核对（Bourlard 78+1、Karimi 8+7、Carleo 6+0），
  原始抓页存私有工作目录（不进公开仓）。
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
- **EPFL people 整表余量（沿 expand58 本批已取三表后更新，规模为
  expand58 记录、取时重抓核规模，主导+codirector；下列均已与既有边
  查重、整表重复边 0 条）**：
  Michael Graetzel 70+8、Hubert Girault 62+0、Xile Hu 31+0、
  Serge Vaudenay 30+0、Nicolai Cramer 30+0、Francesco Stellacci
  27+1、Kevin Sivula 23+5、Dimitri Van De Ville 22+5、Henrik M.
  Rønnow 25+2、Andras Kis 23+1、Patrick Thiran 16+7、Colin Jones
  23+0、Denis Gillet 18+1、Esther Amstad 18+0、Fabrizio Carbone
  15+3、Willy Zwaenepoel 14+1、Vincenzo Savona 12+0、Alexandre
  Alahi 10+1、Oleg Yazyev 7+1、Romain Fleury 7+1、Amir Zamir
  5+1、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0、Nicolas
  Flammarion 5+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Hubert Girault 62 +
  Colin Jones 23 + Willy Zwaenepoel 15；Michael Graetzel 78 +
  Alexandre Alahi 11 + Amir Zamir 6 + Nicolas Flammarion 5
  （四表）；Serge Vaudenay 30 + Andras Kis 24 + Patrick Thiran
  23 + Colin Jones 23（四表）。
  已入边勿重取：expand58 清单所列各导师，及本批 Hervé Bourlard、
  Alireza Karimi、Giuseppe Carleo。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand58 余量恰 100 组合（三整表）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
