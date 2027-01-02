# 扩批71 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand71.csv`（100 边，列同
`advisor_edges_expand70.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 10,254 行边，追加后应为
10,354）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
2fe499d（Expand70 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–70——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。
本批四表每条均记年份与论文链接，年份/机构留空 0 条。

取表说明：expand70 预留仅剩 Alfred Rufer 34 条，凑不出恰 100，
本批新查 EPFL 其他教授 people 页整表补充候选池后重新组合——
Alfred Rufer 34（34+0）+ Harald Brune 33（28+5）+ François
Gallaire 18（15+3）+ Georg Fantner 15（14+1）= 恰 100 边；四整表
全取、不拆表凑数。四位导师均无既有导师边、无既有学生边（与全部
既有边表核对为 0）。共同指导 codirector 名单 9 条（Brune 5、
Gallaire 3、Fantner 1），note 均已标注 companion、不主张唯一导师。
批内同论文双边 1 例：Mahbod Heidari（2015，
epfl-thesis-6738）同时列于 Rufer 主名单与 Gallaire codirector
名单，两边都入、note 互注、合并时挂同一学生节点，故本批 100 边
对应 99 名学生。同论文另一导师边已在既有边内 3 条：Gina Kristin
Steinke（2017，epfl-thesis-7361，既有 Mario Paolone codirector
边）、Simone Borroni（2018，epfl-thesis-8496，既有 Fabrizio
Carbone 边；本批 Brune 为 codirector 名单）、Navid Asmari
Saadabad（2024，epfl-thesis-10016，既有 Alireza Karimi
codirector 边），note 已注明 same-thesis 边已存在、合并时挂同一
学生节点。

年份/机构口径：四表条目均为「姓名 (年份)」加论文 DOI 链接
（dx.doi.org/10.5075/epfl-thesis-*，100 条全带编号），年份照页
原文（1998–2026；Brune 表含 2026 年 2 条、Fantner 表含 2026 年
1 条，照页记）；学位机构全记 École Polytechnique Fédérale de
Lausanne。

同名身份核查：图内同名节点（graph persons 24,954 条按姓名归一化
精确匹配）学生命中 3 名，即上述 Gina Kristin Steinke、Simone
Borroni、Navid Asmari Saadabad，均为同论文既有 stub 节点，合并时
挂同一节点；同名身份未核实者 0 名。别名候选核查（同首名+同姓、
中间名不同）：0 例。导师侧：Alfred Rufer、Harald Brune、François
Gallaire、Georg Fantner 图内均无同名节点、无既有边（导师边/学生
边均 0），合并时新建节点。导师全名核名依据：四位均以 people 页
og:title 原文为准，note 已逐条标注。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Alfred Rufer「Past EPFL PhD Students」 | https://people.epfl.ch/alfred.rufer?lang=en | 34 人（1998–2017） | 34 | expand70 预留整表，本批重抓实测 34+0 一致；Mahbod Heidari 与 Gallaire codirector 表同论文双边，note 已互注；Gina Kristin Steinke 同论文 codirector 边（Mario Paolone）已在既有边内 |
| EPFL people 页 Harald Brune「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/harald.brune?lang=en | 28 + 5 人（2004–2026） | 33 | 本批新查整表；Simone Borroni 同论文边（Fabrizio Carbone）已在既有边内 |
| EPFL people 页 François Gallaire「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/francois.gallaire?lang=en | 15 + 3 人（2014–2025） | 18 | 本批新查整表；codirector 名单含 Mahbod Heidari，与 Rufer 主名单同论文 |
| EPFL people 页 Georg Fantner「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/georg.fantner?lang=en | 14 + 1 人（2016–2026） | 15 | 本批新查整表；Navid Asmari Saadabad 同论文 codirector 边（Alireza Karimi）已在既有边内 |

合计入边 100 条（phd 100，其中共同指导 codirector/companion 标注
9 条），年份 1998–2026（未记年份 0 条），导师 4 位，学生 99 名
（批内同论文双边 1 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 10,255 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 10,255 比主表 10,254 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–70 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Alfred Rufer、Harald Brune、François Gallaire、
  Georg Fantner 均无既有导师边、无既有学生边。
- 学生中 3 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 96 名无既有学生边（按学生计；Mahbod Heidari 本批内双边）。
  100 条带编号论文 DOI 与既有边 note 重叠 3 例（即上述 3 条同论文
  边），批内同论文双边 1 例。图内同名核查（graph persons 24,954
  条按姓名归一化精确匹配）：学生命中 3 名（均为同论文既有 stub
  节点，合并挂同一节点）、同名身份未核实 0 名；别名候选 0 例。
  端点入图：学生端 3/100 条边命中图内同名节点（均应挂同一节点），
  导师端 0/4 入图、合并时新建。

## 抽检说明

- 四页 curl 抓取 HTTP 200（Alfred Rufer 32,948、Harald Brune
  41,721、François Gallaire 66,057、Georg Fantner 34,569 字节），
  导师全名与名单逐人核对（34、28+5、15+3、14+1），原始抓页存私有
  工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目原文（姓名+年份）、论文 DOI 链接与名单分区
  （主名单/codirector）在对应页逐字命中、codirector 标注与页上
  名单分区 9/9 一致、四整表全覆盖无缺漏无多余、列名与 expand70
  一致、与既有边重叠 0、内部重复对 0、排除名单 0 命中、Rebeiz
  不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **下轮预留恰 100 组合（本批新查 EPFL people 整表实测，主导+
  codirector，均主表无其导师边，下轮开工须重抓复核规模）**：
  Martinus Adela Maria Gijs 38+0
  （https://people.epfl.ch/martin.gijs?lang=en）+ Viktor Kuncak
  17+1（https://people.epfl.ch/viktor.kuncak?lang=en）+ Hans
  Peter Herzig 20+0（https://people.epfl.ch/hanspeter.herzig?lang=en）
  + Mathieu Salzmann 1+11
  （https://people.epfl.ch/mathieu.salzmann?lang=en）+ Nicolas
  Macris 6+6（https://people.epfl.ch/nicolas.macris?lang=en）
  = 38+18+20+12+12 = 恰 100 边，整表全取、不拆表。
- **EPFL people 整表余量候选池（本批查核实测，均主表无其导师边，
  供再下轮组合）**：Pascal Fua 60+1、Daniel Thalmann 51+0、
  Martin Odersky 30+1、Matthias Finger 24+1、Jamie Paik 11+0、
  Selman Sakar 8+2、Bryan Alexander Ford 7+3、Carmela Troncoso
  8+0、Wenzel Jakob 5+0、Olga Fink 4+0、Anne-Marie Kermarrec
  4+0（URL 均为 https://people.epfl.ch/<名.姓>?lang=en 形式，
  下轮取用前重抓核规模与查重）。Juan Ramon Mosig people 页无
  「Past EPFL PhD Students」名单（0 条），不入候选。查核已入边勿
  重取：expand70 清单所列各导师与本批四位。Berkeley EECS Faculty
  整表索引余量已全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：整表候选为 EPFL people 页公开名单，逐页亲自核措辞
已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
