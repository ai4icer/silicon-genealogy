# 扩批73 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand73.csv`（100 边，列同
`advisor_edges_expand72.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 10,454 行边，追加后应为
10,554）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
30f6af7（Expand72 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–72——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。
本批三表每条均记年份与论文链接，年份/机构留空 0 条。

取表说明：本批采用 expand72 文档预留的恰 100 组合——Pascal Fua 61
（60+1）+ Martin Odersky 31（30+1）+ Carmela Troncoso 8（8+0）
= 恰 100 边；三整表全取、不拆表凑数，本批重抓实测规模与 expand72
记录一致。三位导师均无既有导师边、无既有学生边（与全部既有边表
核对为 0）。共同指导 codirector 名单 2 条（Fua 1：Chen Zhao；
Odersky 1：Sébastien Briais），note 均已标注 companion、不主张
唯一导师。批内同论文双边 0 例，100 边对应 100 名学生。同论文
另一导师边已在既有边内 14 条：Fua 主名单 10 人同论文既有 Mathieu
Salzmann codirector 边（Jan Bednarík 2022 epfl-thesis-7974、Deblina
Bhattacharjee 2023 epfl-thesis-10212、Andrey Davydov 2025
epfl-thesis-10577、Shuxuan Guo 2022 epfl-thesis-9061、Isinsu
Katircioglu 2022 epfl-thesis-8036、Sena Kiciroglu 2023
epfl-thesis-8976、Krzysztof Maciej Lis 2023 epfl-thesis-8972、
Krishna Kanth Nakka 2022 epfl-thesis-9259、Vidit Vidit 2023
epfl-thesis-9805、Kaicheng Yu 2021 epfl-thesis-8035，均 expand72
入边）、Chen Zhao（2025，epfl-thesis-11262，既有 Mathieu Salzmann
主边）、Troncoso 名单 3 人同论文既有 Jean-Pierre Hubaux 边
（Sylvain Chatel 2023 epfl-thesis-9845、Christian Vincent Mouchet
2023 epfl-thesis-8846、Sinem Sav 2023 epfl-thesis-9802，均
expand56 入边），note 已注明 same-thesis 边已存在、合并时挂同一
学生节点。另 Fua 学生 Mathieu Salzmann（2009，epfl-thesis-4270）
即 expand72 的导师本人，图内已有 stub 节点，note 已标注合并时
挂同一节点（其学生边此前为 0，本批补上）。

年份/机构口径：三表条目均为「姓名 (年份)」加论文 DOI 链接
（dx.doi.org/10.5075/epfl-thesis-*，100 条全带编号），年份照页
原文（2000–2026；Fua 表含 2026 年 2 条 Nicolas Talabot、Zhen
Wei，照页记）；学位机构全记 École Polytechnique Fédérale de
Lausanne。

同名身份核查：图内同名节点（graph persons 25,335 条按姓名归一化
精确匹配）学生命中 17 名：上述 14 名为同论文既有 stub 节点、
Mathieu Salzmann 为 expand72 导师 stub 节点，合并时挂同一节点；
Tien Dat Ngo（EPFL 2016，epfl-thesis-6891；图内同名学者节点有
EDL 2025 二维 WSe2 pFET 掺杂论文）、Engin Türetken（EPFL 2013，
epfl-thesis-5933；图内同名学者节点有 VLSI 2021 人脸分析 SoC
论文）2 名与本批学生是否同一人未核实，note 已锚定整表名单与
论文链接并注明身份核实前勿合并（不判同、不判异）。别名候选核查
（同首名+同姓、中间名不同）：0 例。导师侧：Pascal Fua、Martin
Odersky、Carmela Troncoso 图内均无同名节点、无既有边（导师边/
学生边均 0），合并时新建节点。导师全名核名依据：三位均以 people
页 og:title 原文为准，note 已逐条标注。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Pascal Fua「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/pascal.fua?lang=en | 60 + 1 人（2001–2026） | 61 | expand72 预留整表，本批重抓实测一致；10 名主名单学生同论文 Salzmann codirector 边、Chen Zhao 同论文 Salzmann 主边均已在既有边内；Mathieu Salzmann 本人亦在主名单（2009） |
| EPFL people 页 Martin Odersky「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/martin.odersky?lang=en | 30 + 1 人（2000–2024） | 31 | expand72 预留整表，本批重抓实测一致 |
| EPFL people 页 Carmela Troncoso「Past EPFL PhD Students」 | https://people.epfl.ch/carmela.troncoso?lang=en | 8 人（2022–2025） | 8 | expand72 预留整表，本批重抓实测 8+0 一致；3 名学生同论文 Hubaux 边已在既有边内 |

合计入边 100 条（phd 100，其中共同指导 codirector/companion 标注
2 条），年份 2000–2026（未记年份 0 条），导师 3 位，学生 100 名
（批内双边 0 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 10,455 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 10,455 比主表 10,454 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–72 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Pascal Fua、Martin Odersky、Carmela Troncoso 均无
  既有导师边、无既有学生边。
- 学生中 14 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 86 名无既有学生边。100 条带编号论文 DOI 与既有边 note 重叠
  14 例（即上述 14 条同论文边），批内同论文双边 0 例。图内同名
  核查（graph persons 25,335 条按姓名归一化精确匹配）：学生命中
  17 名（15 名既有节点合并挂同一节点、2 名同名身份未核实）；别名
  候选 0 例。端点入图：学生端 17/100 条边命中图内同名节点（其中
  15 条应挂同一节点、2 条同名身份未核实应先核身份再决定挂接/
  新建），导师端 0/3 入图、合并时新建。

## 抽检说明

- 三页 curl 抓取 HTTP 200（Pascal Fua 45,601、Martin Odersky
  36,332、Carmela Troncoso 32,486 字节），导师全名与名单逐人核对
  （60+1、30+1、8+0），原始抓页存私有工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目原文（姓名+年份）、论文 DOI 链接与名单分区
  （主名单/codirector）在对应页逐字命中、codirector 标注与页上
  名单分区 2/2 一致、三整表全覆盖无缺漏无多余、列名与 expand72
  一致、与既有边重叠 0、内部重复对 0、排除名单 0 命中、Rebeiz
  不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **下轮预留恰 100 组合（本批重抓 expand72 余量候选池实测，主导+
  codirector，均主表无其导师边，下轮开工须重抓复核规模）**：
  Daniel Thalmann 51+0（https://people.epfl.ch/daniel.thalmann?lang=en）+
  Matthias Finger 24+1（https://people.epfl.ch/matthias.finger?lang=en）+
  Jamie Paik 11+0（https://people.epfl.ch/jamie.paik?lang=en）+
  Wenzel Jakob 5+0（https://people.epfl.ch/wenzel.jakob?lang=en）+
  Olga Fink 4+0（https://people.epfl.ch/olga.fink?lang=en）+
  Anne-Marie Kermarrec 4+0
  （https://people.epfl.ch/anne-marie.kermarrec?lang=en）
  = 51+25+11+5+4+4 = 恰 100 边，整表全取、不拆表。
- **EPFL people 整表余量候选池（本批重抓实测，均主表无其导师边，
  供再下轮组合）**：Selman Sakar 8+2、Bryan Alexander Ford 7+3
  （URL 为 https://people.epfl.ch/bryan.ford?lang=en）、Matthias
  Grossglauser 12+3（本批新探，URL 为
  https://people.epfl.ch/matthias.grossglauser?lang=en；同批新探
  James Larus、Willy Zwaenepoel、George Candea、Katerina
  Argyraki、Patrick Thiran、Alcherio Martinoli、Auke Ijspeert、
  Dario Floreano、Hannes Bleuler 均已在既有边为导师，勿重取）。
  下轮取用前重抓核规模与查重。查核已入边勿重取：expand72 清单
  所列各导师与本批三位。Berkeley EECS Faculty 整表索引余量已
  全部在既有边（见 expand43），勿重取。

## Magpie 使用

未用 Magpie：三整表为 expand72 已定位的预留组合，逐页亲自核措辞
已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
