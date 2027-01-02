# 扩批66 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand66.csv`（100 边，列同
`advisor_edges_expand65.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,754 行边，追加后应为
9,854）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
73d6ee2（Expand65 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–65——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。

取表说明：expand65「查核未入」余量整表 Herbert Shea 26+1、Luc
Thévenaz 18+0 本批全取（合计 45），本批重抓实测规模与 expand65
记录一致；余 55 边由本批新查核整表 Yves Perriard 44+0、Bixio
Rimoldi 9+2 补齐，45+44+11=恰 100 边；四整表全取、不拆表凑数。
EPFL 名单年份照页原文记（含记 2026 的 4 条：Huapeng Zhang、
Yuting Yang、Simon Holzer、Quentin Philippe Mario De Menech）。
100 条论文链接全部带编号（dx.doi.org/10.5075/epfl-thesis-*），
无无编号链接。共同指导 codirector 名单 3 条（Herbert Shea 页
1 条：Jun Shintake 2016；Bixio Rimoldi 页 2 条：Michael Gastpar
2002、Tarik Tabet 2007），note 均已标注 companion、不主张唯一
导师。批内同论文双边 0 例。同论文另一导师边已在既有边内 4 条：
Jun Shintake（2016，epfl-thesis-6855，既有 Dario Floreano 边）、
Yuting Yang（2026，epfl-thesis-11528，既有 Christophe Moser
codirector 边）、Prasenjit Dey（2004，epfl-thesis-2995，既有
Emre Telatar codirector 边）、Michael Gastpar（2002，
epfl-thesis-2687，既有 Martin Vetterli 边），note 已注明
same-thesis 边已存在、合并时挂同一学生节点，且 Yuting Yang 与
Prasenjit Dey 两条主名单边亦标注不主张唯一导师。

同名身份核查：图内同名节点（graph persons 23,914 条按姓名归一化
精确匹配）学生命中 7 名：Jun Shintake、Yuting Yang、Prasenjit
Dey、Michael Gastpar 为上述同论文既有 stub 节点，合并时挂同一
节点；Xin Lu（Thévenaz 表 2016，epfl-thesis-7104）与图内同名
节点（ADC/DAC 论文 2024）、Li Zhang（Thévenaz 表 2020，
epfl-thesis-8419）与图内同名节点（清华微电子所、PLL 论文）、
Dan Shi（Perriard 表 2016，epfl-thesis-7124）与图内同名节点
（PLL/VCO 论文 2013–2026）均判为不同人，note 已锚定并注明勿
合并。别名候选核查（同首名+同姓、中间名不同）：Hans Bernhard
（2011，epfl-thesis-4946）与图内 Hans-Peter Bernhard 判为不同
人，note 已注明、合并时新建节点。常见名另有 Xiaobin Ji（2019，
epfl-thesis-9533）、Huapeng Zhang（2026，epfl-thesis-12173）、
Sang Hoon Chin（2009，epfl-thesis-4459）、Desmond Chow（2018，
epfl-thesis-9022）、Xinchang Liu（2017，epfl-thesis-7752）、
John Murphy（2007，epfl-thesis-3756）、Jan Persson（2005，
epfl-thesis-3221）、Pascal Meyer（2012，epfl-thesis-5486）、
Sean Thomas（2022，epfl-thesis-9184）图内无同名节点，note 已
锚定论文 DOI 并注明勿直接挂同名节点；Xin Lu、Li Zhang、Dan
Shi、Hans Bernhard 亦同标常见名/别名锚定。导师侧：Herbert
Shea、Luc Thévenaz、Yves Perriard、Bixio Rimoldi 图内均无同名
节点、无既有边（导师边/学生边均 0），合并时新建节点。导师全名
核名依据：四位均以 people 页 og:title/页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Herbert Shea「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/herbert.shea?lang=en | 26 + 1 人（2008–2026） | 27 | expand65 余量整表，本批重抓实测规模一致；codirector Jun Shintake 同论文 Dario Floreano 边已在既有边内，note 已注明；Xiaobin Ji、Huapeng Zhang 常见名 note 已锚定核身份 |
| EPFL people 页 Luc Thévenaz「Past EPFL PhD Students」 | https://people.epfl.ch/luc.thevenaz?lang=en | 18 人（2002–2026） | 18 | expand65 余量整表，本批重抓实测规模一致；无 codirector 名单；Yuting Yang 同论文 Christophe Moser codirector 边已在既有边内，note 已注明；Xin Lu、Li Zhang 图内同名判不同人，Sang Hoon Chin、Desmond Chow 常见名 note 已锚定核身份 |
| EPFL people 页 Yves Perriard「Past EPFL PhD Students」 | https://people.epfl.ch/yves.perriard?lang=en | 44 人（2001–2026） | 44 | 本批新查核整表（抓页实测 44 人、主表无其导师边）；无 codirector 名单；Dan Shi 图内同名判不同人，Hans Bernhard 与图内 Hans-Peter Bernhard 判不同人，Xinchang Liu、John Murphy、Jan Persson、Pascal Meyer、Sean Thomas 常见名 note 已锚定核身份 |
| EPFL people 页 Bixio Rimoldi「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/bixio.rimoldi?lang=en | 9 + 2 人（2002–2015） | 11 | 本批新查核整表（抓页实测 9+2 人、主表无其导师边），与 expand65 余量 45 及 Perriard 44 恰凑 100；Prasenjit Dey 同论文 Emre Telatar codirector 边、Michael Gastpar（codirector）同论文 Martin Vetterli 边已在既有边内，note 已注明 |

合计入边 100 条（phd 100，其中共同指导 codirector 名单 3 条、
companion 标注 3 条，另同论文既有边主名单 2 条标注不主张唯一
导师），年份 2001–2026，导师 4 位，学生 100 名（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,755 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,755 比主表 9,754 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–65 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Herbert Shea、Luc Thévenaz、Yves Perriard、Bixio
  Rimoldi 均无既有导师边、无既有学生边。
- 学生中 4 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 96 名无既有学生边。100 条带编号论文 DOI 与既有边 note
  重叠 4 例（即上述 4 条同论文边）。图内同名核查（graph persons
  23,914 条按姓名归一化精确匹配）：学生命中 7 名（4 名同论文既有
  stub 节点合并挂同一节点、3 名判不同人）；别名候选 1 例
  （Hans Bernhard，判不同人、note 已注明）。端点入图：学生端
  7/100 条边命中图内同名节点（其中 4 条为同论文 stub 应挂同一
  节点、3 条为同名不同人应新建），导师端 0/4 入图、合并时新建。

## 抽检说明

- 四页 curl 抓取 HTTP 200（Herbert Shea 42,463、Luc Thévenaz
  49,818、Yves Perriard 50,454、Bixio Rimoldi 31,400 字节），
  导师全名与名单逐人核对（26+1、18+0、44+0、9+2），原始抓页存
  私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接在对应页原文
  对应分区（主导/codirector）逐字命中、导师全名在页 og:title
  命中、codirector 标注与页上名单分区 100/100 一致、四整表全
  覆盖无缺漏无多余、列名与 expand65 一致、与既有边重叠 0、
  内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（expand65 两表本批已取完，以下为本批
  新查核的未入整表，规模为本批抓页实测，主导+codirector，均
  主表无其导师边）**：Hannes Bleuler 43+3
  （https://people.epfl.ch/hannes.bleuler?lang=en）、Majed
  Chergui 34+2（https://people.epfl.ch/majed.chergui?lang=en）、
  Jürg Alexander Schiffmann 18+0
  （https://people.epfl.ch/jurg.schiffmann?lang=en）三表合计
  46+36+18=恰 100，可整组取下一轮；或 Nicola Marzari 26+1
  （https://people.epfl.ch/nicola.marzari?lang=en）、Mario
  Paolone 24+9（https://people.epfl.ch/mario.paolone?lang=en）、
  Drazen Dujic 22+0（https://people.epfl.ch/drazen.dujic?lang=en）、
  Jürg Alexander Schiffmann 18+0 合计 27+33+22+18=恰 100，
  二选一、不得拆表凑数。其他已查核余量：Alfred Rufer 34+0
  （https://people.epfl.ch/alfred.rufer?lang=en）、Rachid
  Cherkaoui 11+9
  （https://people.epfl.ch/rachid.cherkaoui?lang=en）、Francesco
  Mondada 16+1（https://people.epfl.ch/francesco.mondada?lang=en）、
  Arjen Lenstra 11+2
  （https://people.epfl.ch/arjen.lenstra?lang=en）、Mohamed Bouri
  3+9（https://people.epfl.ch/mohamed.bouri?lang=en）、Giulia
  Tagliabue 5+0（https://people.epfl.ch/giulia.tagliabue?lang=en）。
  查核已入边勿重取：Dario Floreano（43+0 已全在主表），及
  expand65 清单所列各导师与本批四位。Berkeley EECS Faculty
  整表索引余 5 张学生边已全部在既有边（见 expand43），勿重取。
- **新发现候选整表（未入本批，供下轮组合，沿 expand65 记录）**：
  Emmanuel Boutillon（Université Bretagne Sud / Lab-STICC）
  个人页「Former PhD-Students」整表 23 人
  （http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html，
  本批重抓 HTTP 200、多条记共同指导机构、个别条目年份/学位
  机构须逐条另核）；Edwin K. P. Chong（Colorado State
  University）页「Past PhD Students」整表 39 人
  （https://www.engr.colostate.edu/~echong/gradstudents.shtml，
  本批重抓 HTTP 200，其中 Sanjiv Bavishi 一条未记 PhD 年份、
  取时须另核，Bowen Li 记 Ph.D. November 2026）。取时重抓核
  规模与措辞后再用。

## Magpie 使用

未用 Magpie：整表由 expand65 余量（45）加本批 EPFL people 页
批量查核新发现整表（44+11）组合、逐页亲自核措辞已达标，事实
逐页核、模型线索不作证据，故无需 research 组找线索（实际
模型/token：无）。
