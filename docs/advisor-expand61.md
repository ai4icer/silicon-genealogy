# 扩批61 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand61.csv`（100 边，列同
`advisor_edges_expand60.csv`）；本草稿与 CSV 由子任务产出于私有工作
目录，待合并时追加到主表 `data/advisor_edges.csv`（现 9,254 行边，
追加后应为 9,354）；未改 graph/site，未 build、未 commit/push。
开工基线 HEAD 4209c3b（Expand60）；并行批次文件未触碰。

口径：沿用 expand7–60——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；争议/
存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、
未补入，见下）。共同指导各边都入并在 note 标注 codirector (companion
co-direction edge)、不主张唯一导师；relation_type 全记 phd（EPFL
「Past EPFL PhD Students」名单）。

取表说明：取 expand60「EPFL people 整表余量」恰 100 组合示例第一组
（取时重抓四页核规模与名单原文，实测与 expand60 记录一致：Michael
Graetzel 70+8=78 边、Alexandre Alahi 10+1=11 边、Amir Zamir
5+1=6 边、Nicolas Flammarion 5+0=5 边，合计恰 100 边）；四整表
全取、不拆表凑数。四页同源同口径（people.epfl.ch，Past EPFL PhD
Students 名单带论文 DOI 链接）；codirector 名单按先例入边并在 note
标注 codirector/companion、不主张唯一导师。四位导师全名以 people 页
og:title/页内原文为准。名单年份照页原文记（含 Alahi 主名单记 2026
的 1 条、Zamir 主名单记 2026 的 3 条、Flammarion 主名单记 2026 的
2 条）。本批 91 条论文链接带编号（dx.doi.org/10.5075/epfl-thesis-*），
9 条无编号链接（均在 Graetzel 主名单：Ulrika Bjorksten 1995、Frank
Nüesch 1995、Oliver Kohle 1996、Tobias Meyer 1996、Conradin Von
Planta 1996、Fabrice Campus 1997、Martin Eschle 1997、Stefan Ruile
1997、Sylvie Widmer 1997，页上链接原文即 `epfl-thesis-` 无编号，
note 已注明，沿既有无编号链接先例照录）。codirector 名单 10 条
（Graetzel 8、Alahi 1、Zamir 1）note 已标注 companion、不主张唯一
导师；本批 91 条带编号论文 DOI 与全部既有边 note 逐条核对，0 例
同论文既有边（无编号链接除外），即 10 条 codirector 边的 companion
主导边均不在既有边内。批内共同指导 0 例。

同名身份核查：图内同名节点（graph persons 23,012 条按姓名归一化
精确匹配）学生命中 0 名。别名候选核查（同首名+同姓、中间名不同）：
Peter Chen（2009，epfl-thesis-4263）与图内 Peter Ming-Chien Chen
中间名不同、判为不同人，note 已注明、合并时新建节点。常见名 Peter
Chen（2009，epfl-thesis-4263）、Yelin Hu（2017，epfl-thesis-7566）、
Meng Xia（2024，epfl-thesis-10160）、Zhipan Zhang（2008，
epfl-thesis-4066）、Teng Xue（2026，epfl-thesis-11466）、Yuejiang
Liu（2023，epfl-thesis-9863）、Marcus Wolf（1998，epfl-thesis-1873）、
Anthony Burke（2006，epfl-thesis-3563）、Tobias Meyer（1996，无编号
链接）、Jiyoun Seo（2018，epfl-thesis-8625）、Kyung Taek Cho（2018
codirector，epfl-thesis-9071）、Marko Stojanovic（2021，
epfl-thesis-8402）图内无同名节点，note 已锚定论文 DOI（Tobias Meyer
锚定 people 页名单）并注明勿直接挂同名节点。其余学生无图内同名
节点。导师侧：Alexandre Alahi 图内有同名节点、且已有既有学生边
（导师 Pierre Vandergheynst），合并时挂同一节点；Michael Graetzel、
Amir Zamir、Nicolas Flammarion 图内均无同名节点、无既有边（导师边/
学生边均 0），合并时新建节点。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Michael Graetzel「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/michael.graetzel?lang=en | 70 + 8 人（1995–2025） | 78 | expand60 余量整表，本批重抓实测规模一致；名单逐人带 EPFL 论文 DOI 链接（9 条无编号、note 已注明）；Peter Chen 别名候选 note 已注明不同人；常见名 note 已锚定核身份；codirector 8 人 note 已标注 companion |
| EPFL people 页 Alexandre Alahi「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/alexandre.alahi?lang=en | 10 + 1 人（2022–2026） | 11 | expand60 余量整表，本批重抓实测规模一致；同上；Yuejiang Liu 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion；导师本人已有既有学生边（Pierre Vandergheynst） |
| EPFL people 页 Amir Zamir「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/amir.zamir?lang=en | 5 + 1 人（2023–2026） | 6 | expand60 余量整表，本批重抓实测规模一致；同上；Teng Xue 常见名 note 已锚定核身份；codirector 1 人 note 已标注 companion |
| EPFL people 页 Nicolas Flammarion「Past EPFL PhD Students」 | https://people.epfl.ch/nicolas.flammarion?lang=en | 5 人（2024–2026） | 5 | expand60 余量整表，本批重抓实测规模一致；同上；无 codirector 名单 |

合计入边 100 条（phd 100，其中 codirector 名单 10 条、companion
标注 10 条），年份 1995–2026，导师 4 位，学生 100 名（无批内双边）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,255 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,255 比主表 9,254 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60 已记录，本批未擅自补，待合并时裁定）。
- 导师既有边：Michael Graetzel、Amir Zamir、Nicolas Flammarion 均无
  既有导师边、无既有学生边；Alexandre Alahi 无既有导师边、有 1 条
  既有学生边（Pierre Vandergheynst）。
- 学生 100 名均无既有学生边。91 条带编号论文 DOI 与既有边 note
  重叠 0 例（无编号链接除外）。图内同名核查（graph persons 23,012
  条按姓名归一化精确匹配）：学生命中 0 名；别名候选 1 例（Peter
  Chen，判不同人、note 已注明）。

## 抽检说明

- EPFL 四页 curl 抓取 HTTP 200（48,751 / 39,592 / 36,329 / 35,699
  字节），导师全名与名单逐人核对（Graetzel 70+8、Alahi 10+1、Zamir
  5+1、Flammarion 5+0），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核：100/100 条 note 所引名单条目（姓名+年份）
  与论文 DOI 链接在对应 people 页原文对应分区（主导/codirector）
  逐字命中、导师全名在页 og:title 命中、codirector 标注与页上名单
  分区位置 100/100 一致、四整表全覆盖无缺漏无多余、与既有边重叠
  0、内部重复对 0、Rebeiz 不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（沿 expand60 本批已取四表后更新，规模为
  expand60 记录、取时重抓核规模，主导+codirector；下列均已与既有边
  查重、整表重复边 0 条）**：
  Xile Hu 31+0、Serge Vaudenay 30+0、Nicolai Cramer 30+0、
  Francesco Stellacci 27+1、Kevin Sivula 23+5、Dimitri Van De Ville
  22+5、Henrik M. Rønnow 25+2、Andras Kis 23+1、Patrick Thiran
  16+7、Esther Amstad 18+0、Denis Gillet 18+1、Fabrizio Carbone
  15+3、Vincenzo Savona 12+0、Oleg Yazyev 7+1、Romain Fleury 7+1、
  Jean-Philippe Brantut 6+0、Lenka Zdeborová 6+0。
  people.epfl.ch/<slug>?lang=en 同页式；codirector 标注同本批口径。
  恰 100 整表组合示例（取时重抓核规模）：Xile Hu 31 + Serge
  Vaudenay 30 + Dimitri Van De Ville 27 + Vincenzo Savona 12
  （四表）；Francesco Stellacci 28 + Kevin Sivula 28 + Andras Kis
  24 + Vincenzo Savona 12 + Oleg Yazyev 8（五表）。
  已入边勿重取：expand60 清单所列各导师，及本批 Michael Graetzel、
  Alexandre Alahi、Amir Zamir、Nicolas Flammarion。
  Berkeley EECS Faculty 整表索引余 5 张学生边已全部在既有边（见
  expand43），勿重取。

## Magpie 使用

未用 Magpie：取表由 expand60 余量恰 100 组合（四整表）直接取用、
逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
