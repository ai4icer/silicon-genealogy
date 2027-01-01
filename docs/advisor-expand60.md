# 扩批60 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand60.csv`（100 边，列同
`advisor_edges_expand59.csv`），并已追加到主表 `data/advisor_edges.csv`
（9,154 → 9,254 行边，追加前备份存私有工作目录）；未改 graph/site，
未 build、未 commit/push。开工基线 HEAD aed3eb1（Expand59）；并行批次
文件未触碰。

口径：沿用 expand7–59——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand59「EPFL people 整表余量」恰 100 组合示例第一组
（取时重抓三页核规模与名单原文，实测与 expand59 记录一致：Hubert
Girault 62+0=62 边、Colin Jones 23+0=23 边、Willy Zwaenepoel
14+1=15 边，合计恰 100 边）；三整表全取、不拆表凑数。三页同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按先例入边并在 note 标注 codirector/companion、不主张
唯一导师。三位导师全名以 people 页 og:title/页内原文为准。名单年份照
页原文记（含 Colin Jones 主名单记 2026 的 3 条）。本批 99 条论文链接
带编号（dx.doi.org/10.5075/epfl-thesis-*），1 条无编号链接（Alfio
Tamburello-Luca 1996，页上链接原文即 `epfl-thesis-` 无编号，note 已
注明，沿既有无编号链接先例照录）。codirector 名单 1 条（Zwaenepoel
1）note 已标注 companion、不主张唯一导师；该条 Mihai Dobrescu
（2015，epfl-thesis-6721）既有边为 expand46 入图的 Katerina
Argyraki 主名单边，本批 Zwaenepoel codirector 边为其 companion 边、
note 已互标，非重复、非争议。批内共同指导 0 例。本批 100 条论文
DOI 与全部既有边 note 逐条核对，仅上条 Mihai Dobrescu 1 例同论文
既有边（无编号链接除外）。

同名身份核查：图内同名节点（graph persons 22,871 条按姓名归一化
精确匹配）学生命中 2 名——Mihai Dobrescu，即上条同人（已有
Argyraki 主名单学生边），合并时挂同一节点；Yu Lu（2012，
epfl-thesis-5432）图内同名节点为 2023–2026 年 ADC 论文作者、判为
不同人，note 已锚定论文 DOI 并注明勿合并。常见名 Hongyan Bi
（2010，epfl-thesis-4741）、Haiqiang Deng（2014，epfl-thesis-6428）、
Zhifeng Ding（1999，epfl-thesis-1968）、Peiyu Ge（2013，
epfl-thesis-5765）、Hye Jin Lee（1999，epfl-thesis-2098）、Tzu-En Lin
（2017，epfl-thesis-8024）、Liang Qiao（2013，epfl-thesis-5771）、
Bin Su（2006，epfl-thesis-3535）、Xiaoqin Zhong（2017，
epfl-thesis-8273）、Yingdi Zhu（2019，epfl-thesis-9322）、Yingzhao
Lian（2023，epfl-thesis-9798）、Ye Pu（2016，epfl-thesis-7041）、
Jicheng Shi（2026，epfl-thesis-11692）、Wenjie Xu（2025，
epfl-thesis-11166）、Jiaqing Du（2014，epfl-thesis-6318）、Pamela
Delgado（2018，epfl-thesis-8892）、Aravind Menon（2009，
epfl-thesis-4267）、Andrzej Nowak（2017，epfl-thesis-7917）图内无
同名节点，note 已锚定论文 DOI 并注明勿直接挂同名节点。别名候选
核查（同首名+同姓、中间名不同）：Hye Jin Lee 与图内 Hye Ryoung Lee
中间名不同、判为不同人，note 已注明、合并时新建节点；Joël Stéphane
Rossier（2000，epfl-thesis-2102）与图内 Joël Rossier（2008 年
Auke Ijspeert 学生边）年份/导师均不同、判为不同人，note 已注明、
合并时新建节点。其余学生无图内同名节点。导师侧：Hubert Girault、
Colin Jones、Willy Zwaenepoel 图内均无同名节点、无既有边（导师边/
学生边均 0），合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Hubert Girault「Past EPFL PhD Students」 | https://people.epfl.ch/hubert.girault?lang=en | 62 人（1996–2022） | 62 | expand59 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（Alfio Tamburello-Luca 1 条无编号、note 已注明）；Yu Lu 与图内同名节点判为不同人、note 已注明勿合并；Hye Jin Lee/Joël Stéphane Rossier 别名候选 note 已注明不同人；常见名 note 已锚定核身份；无 codirector 名单 |
| EPFL people 页 Colin Jones「Past EPFL PhD Students」 | https://people.epfl.ch/colin.jones?lang=en | 23 人（2016–2026） | 23 | expand59 余量整表，本批重抓实测规模一致；同上；Ye Pu/Jicheng Shi/Wenjie Xu 等常见名 note 已锚定核身份；无 codirector 名单 |
| EPFL people 页 Willy Zwaenepoel「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/willy.zwaenepoel?lang=en | 14 + 1 人（2007–2020） | 15 | expand59 余量整表，本批重抓实测规模一致；同上；Mihai Dobrescu codirector 边与既有 Argyraki 主名单边 note 已互标；Jiaqing Du/Pamela Delgado/Aravind Menon/Andrzej Nowak 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion |

合计入边 100 条（phd 100，其中 codirector 名单 1 条、companion
标注 1 条），年份 1996–2026，导师 3 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表追加前备份 + 各批次 +
  slice 文件，不含本批文件，共 9,155 个唯一学生-导师对）按学生-导师
  对（归一化去标点/大小写/重音）去重：重复既有边 0 条（查重剔除
  0 条）；本批内部重复对 0 条。追加后主表 9,254 行边、内部重复对
  0 条。附注：既有唯一对 9,155 比追加前主表 9,154 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，本批未擅自补，待合并时裁定）。
- 导师既有边：Hubert Girault、Colin Jones、Willy Zwaenepoel 均无
  既有导师边、无既有学生边。
- 学生中 1 名已有既有学生边（Mihai Dobrescu，Argyraki 主名单边，
  与本批 Zwaenepoel codirector companion 边互补，见上）；其余 99 名
  无既有学生边。100 条论文 DOI 与既有边 note 重叠仅 Mihai
  Dobrescu 1 例（同论文 companion 互标，无编号链接除外）。图内同名
  核查（graph persons 22,871 条按姓名归一化精确匹配）：命中 2 名
  （Mihai Dobrescu 同人、Yu Lu 不同人），其余学生无同名节点。

## 抽检说明

- EPFL 三页 curl 抓取 HTTP 200（37,756 / 38,934 / 33,641 字节），
  导师全名与名单逐人核对（Girault 62+0、Jones 23+0、Zwaenepoel
  14+1），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页 og:title 命中、codirector 标注与页上名单
  分区位置 100/100 一致、三整表全覆盖无缺漏无多余、与既有边重叠
  0、内部重复对 0、Rebeiz 不在表内、主表尾部 100 行与本批 CSV
  逐行一致、主表前缀与追加前备份逐行一致。抽检准确率自查：
  100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand59 本批已取三表后更新，规模为
  expand59 记录、取时重抓核规模，主导+codirector；下列均已与既有边
  查重、整表重复边 0 条）**：
  Michael Graetzel 70+8、Xile Hu 31+0、Serge Vaudenay 30+0、
  Nicolai Cramer 30+0、Francesco Stellacci 27+1、Kevin Sivula
  23+5、Dimitri Van De Ville 22+5、Henrik M. Rønnow 25+2、Andras
  Kis 23+1、Patrick Thiran 16+7、Denis Gillet 18+1、Esther Amstad
  18+0、Fabrizio Carbone 15+3、Vincenzo Savona 12+0、Alexandre
  Alahi 10+1、Oleg Yazyev 7+1、Romain Fleury 7+1、Amir Zamir
  5+1、Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0、Nicolas
  Flammarion 5+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Michael Graetzel 78 +
  Alexandre Alahi 11 + Amir Zamir 6 + Nicolas Flammarion 5
  （四表）；Francesco Stellacci 28 + Kevin Sivula 28 + Dimitri
  Van De Ville 27 + Alexandre Alahi 11 + Amir Zamir 6（五表）。
  已入边勿重取：expand59 清单所列各导师，及本批 Hubert Girault、
  Colin Jones、Willy Zwaenepoel。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand59 余量恰 100 组合（三整表）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
