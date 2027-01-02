# 扩批72 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand72.csv`（100 边，列同
`advisor_edges_expand71.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 10,354 行边，追加后应为
10,454）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
dca896b（Expand71 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–71——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。
本批五表每条均记年份与论文链接，年份/机构留空 0 条。

取表说明：本批采用 expand71 文档预留的恰 100 组合——Martinus
Adela Maria Gijs 38（38+0）+ Viktor Kuncak 18（17+1）+ Hans Peter
Herzig 20（20+0）+ Mathieu Salzmann 12（1+11）+ Nicolas Macris 12
（6+6）= 恰 100 边；五整表全取、不拆表凑数，本批重抓实测规模与
expand71 记录一致。五位导师均无既有导师边、无既有学生边（与全部
既有边表核对为 0）。共同指导 codirector 名单 18 条（Kuncak 1、
Salzmann 11、Macris 6），note 均已标注 companion、不主张唯一导师。
批内同论文双边 0 例，100 边对应 100 名学生。同论文另一导师边已在
既有边内 8 条：Giuliano Losa（2014，epfl-thesis-6085，既有 Rachid
Guerraoui 边）、Chen Liu（2022，epfl-thesis-9128，既有 Sabine
Süsstrunk 边）、Rafah El-Khatib（2016，epfl-thesis-7358）、Andrei
Giurgiu（2015，epfl-thesis-6625）、Seyed Hamed Hassani（2013，
epfl-thesis-5706）、Satish Babu Korada（2009，epfl-thesis-4461）、
Shrinivas Kudekar（2009，epfl-thesis-4442）、Marc Vuffray（2014，
epfl-thesis-6088）（后 6 条既有 Rüdiger Urbanke 边），note 已注明
same-thesis 边已存在、合并时挂同一学生节点。

年份/机构口径：五表条目均为「姓名 (年份)」加论文 DOI 链接
（dx.doi.org/10.5075/epfl-thesis-*，100 条全带编号），年份照页
原文（2002–2026；Kuncak 表含 2026 年 1 条 Simon Guilloud，照页
记）；学位机构全记 École Polytechnique Fédérale de Lausanne。

同名身份核查：图内同名节点（graph persons 25,181 条按姓名归一化
精确匹配）学生命中 10 名：上述 8 名为同论文既有节点（Giuliano
Losa、Rafah El-Khatib、Andrei Giurgiu、Seyed Hamed Hassani、Satish
Babu Korada、Shrinivas Kudekar、Marc Vuffray 为 stub 节点，Chen
Liu 为图内既有学者节点），合并时挂同一节点；Yang Liu（EPFL 2021，
epfl-thesis-8403；图内同名节点已有 Yu-Chong Tai 边、Caltech 2016
另一论文）、Hui Yang（EPFL 2014，epfl-thesis-6169；图内同名节点
机构记 East China Normal University）2 名与本批学生是否同一人未
核实，note 已锚定整表名单与论文链接并注明身份核实前勿合并（不判
同、不判异）。别名候选核查（同首名+同姓、中间名不同）：Meng Shen
与图内 Meng-Hung Shen、Yu-Chi Chang 与图内 Yu-I/Yu-Cheng/Yu-Chen/
Yu-Ming/Yu-Kai Chang、Chen Liu 与图内 Chen-Ching Liu，均为连字符
名拆分造成的首词相同、完整给定名不同，非真实别名候选，合并时按
整表姓名建/挂节点、不并入上述节点。导师侧：Martinus Adela Maria
Gijs、Viktor Kuncak、Hans Peter Herzig、Mathieu Salzmann、Nicolas
Macris 图内均无同名节点、无既有边（导师边/学生边均 0），合并时
新建节点。导师全名核名依据：五位均以 people 页 og:title 原文为
准，note 已逐条标注。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Martinus Adela Maria Gijs「Past EPFL PhD Students」 | https://people.epfl.ch/martin.gijs?lang=en | 38 人（2002–2023） | 38 | expand71 预留整表，本批重抓实测 38+0 一致；Yang Liu、Hui Yang 同名身份未核实，note 已锚定核身份 |
| EPFL people 页 Viktor Kuncak「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/viktor.kuncak?lang=en | 17 + 1 人（2011–2026） | 18 | expand71 预留整表，本批重抓实测一致；Giuliano Losa 同论文边（Rachid Guerraoui）已在既有边内 |
| EPFL people 页 Hans Peter Herzig「Past EPFL PhD Students」 | https://people.epfl.ch/hanspeter.herzig?lang=en | 20 人（2010–2018） | 20 | expand71 预留整表，本批重抓实测 20+0 一致 |
| EPFL people 页 Mathieu Salzmann「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/mathieu.salzmann?lang=en | 1 + 11 人（2021–2025） | 12 | expand71 预留整表，本批重抓实测一致；Chen Liu 同论文边（Sabine Süsstrunk）已在既有边内 |
| EPFL people 页 Nicolas Macris「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/nicolas.macris?lang=en | 6 + 6 人（2003–2024） | 12 | expand71 预留整表，本批重抓实测一致；codirector 6 人同论文边（Rüdiger Urbanke）均已在既有边内 |

合计入边 100 条（phd 100，其中共同指导 codirector/companion 标注
18 条），年份 2002–2026（未记年份 0 条），导师 5 位，学生 100 名
（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 10,355 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 10,355 比主表 10,354 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–71 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Martinus Adela Maria Gijs、Viktor Kuncak、Hans Peter
  Herzig、Mathieu Salzmann、Nicolas Macris 均无既有导师边、无既有
  学生边。
- 学生中 9 名已有既有学生边（8 名为同论文另一导师，见取表说明；
  Yang Liu 既有 Yu-Chong Tai 边为另一论文、同名身份未核实）；其余
  91 名无既有学生边。100 条带编号论文 DOI 与既有边 note 重叠 8 例
  （即上述 8 条同论文边），批内同论文双边 0 例。图内同名核查
  （graph persons 25,181 条按姓名归一化精确匹配）：学生命中 10 名
  （8 名同论文既有节点合并挂同一节点、2 名同名身份未核实）；别名
  候选均为连字符拆分假阳性（见上）。端点入图：学生端 10/100 条边
  命中图内同名节点（其中 8 条应挂同一节点、2 条同名身份未核实应
  先核身份再决定挂接/新建），导师端 0/5 入图、合并时新建。

## 抽检说明

- 五页 curl 抓取 HTTP 200（Martinus Adela Maria Gijs 42,552、Viktor
  Kuncak 40,849、Hans Peter Herzig 36,012、Mathieu Salzmann
  37,577、Nicolas Macris 54,326 字节），导师全名与名单逐人核对
  （38、17+1、20、1+11、6+6），原始抓页存私有工作目录（不进
  公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目原文（姓名+年份）、论文 DOI 链接与名单分区
  （主名单/codirector）在对应页逐字命中、codirector 标注与页上
  名单分区 18/18 一致、五整表全覆盖无缺漏无多余、列名与 expand71
  一致、与既有边重叠 0、内部重复对 0、排除名单 0 命中、Rebeiz
  不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **下轮预留恰 100 组合（本批重抓 expand71 余量候选池实测，主导+
  codirector，均主表无其导师边，下轮开工须重抓复核规模）**：
  Pascal Fua 60+1（https://people.epfl.ch/pascal.fua?lang=en）+
  Martin Odersky 30+1（https://people.epfl.ch/martin.odersky?lang=en）
  + Carmela Troncoso 8+0
  （https://people.epfl.ch/carmela.troncoso?lang=en）
  = 61+31+8 = 恰 100 边，整表全取、不拆表。
- **EPFL people 整表余量候选池（本批重抓实测，均主表无其导师边，
  供再下轮组合）**：Daniel Thalmann 51+0、Matthias Finger 24+1、
  Jamie Paik 11+0、Selman Sakar 8+2、Bryan Alexander Ford 7+3、
  Wenzel Jakob 5+0、Olga Fink 4+0、Anne-Marie Kermarrec 4+0
  （URL 均为 https://people.epfl.ch/<名.姓>?lang=en 形式，下轮取用
  前重抓核规模与查重）。查核已入边勿重取：expand71 清单所列各导师
  与本批五位。Berkeley EECS Faculty 整表索引余量已全部在既有边
  （见 expand43），勿重取。

## Magpie 使用

未用 Magpie：五整表为 expand71 已定位的预留组合，逐页亲自核措辞
已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
