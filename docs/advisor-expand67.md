# 扩批67 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand67.csv`（100 边，列同
`advisor_edges_expand66.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,854 行边，追加后应为
9,954）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
36bc33a（Expand66 已入主表）；并行批次文件（bios/institutions/
name_zh/papers-recheck 等 expand67 文件）未触碰。

口径：沿用 expand7–66——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。

取表说明：expand66「查核未入」余量给出的两组恰 100 组合中取第一组
整组：Hannes Bleuler 43+3、Majed Chergui 34+2、Jürg Alexander
Schiffmann 18+0，46+36+18=恰 100 边；三整表全取、不拆表凑数，
本批重抓实测规模与 expand66 记录一致。EPFL 名单年份照页原文记
（含记 2026 的 1 条：Phillip Huwiler）。100 条论文链接全部带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。共同指导
codirector 名单 5 条（Hannes Bleuler 页 3 条：Atena Fadaeijouybari
2021、Jemina Fasola 2020、Tomohiro Nakade 2023；Majed Chergui 页
2 条：Arno Pino Bouwens 2013、Hui-Yuan Daniel Chen 2024），note
均已标注 companion、不主张唯一导师。批内同论文双边 1 例：Tomohiro
Nakade（2023，epfl-thesis-10237）同在本批 Bleuler codirector 名单
与 Schiffmann 主名单，两边 note 互注、合并时挂同一学生节点，
Schiffmann 主名单边亦标注不主张唯一导师。同论文另一导师边已在
既有边内 2 条：Edoardo Baldini（2017，epfl-thesis-7432，既有
Fabrizio Carbone codirector 边）、Hui-Yuan Daniel Chen（2024，
epfl-thesis-10669，既有 Fabrizio Carbone 主名单边），note 已注明
same-thesis 边已存在、合并时挂同一学生节点，且 Baldini 主名单边
亦标注不主张唯一导师。

同名身份核查：图内同名节点（graph persons 24,072 条按姓名归一化
精确匹配）学生命中 3 名：Edoardo Baldini、Hui-Yuan Daniel Chen
为上述同论文既有 stub 节点，合并时挂同一节点；Fei Wang（Bleuler
表 2009，epfl-thesis-4319）与图内同名节点（mm-Wave PA / 逻辑综合
论文 2021–2026）判为不同人，note 已锚定并注明勿合并。别名候选
核查（同首名+同姓、中间名不同）：Hui-Yuan Daniel Chen 与图内
Hui Chen 判为不同人、Van Thai Pham（2010，epfl-thesis-4607）与
图内 stub 节点 Van Manh Pham 判为不同人，note 已注明、合并时
新建节点（Chen 挂同论文 stub）。常见名另有 Jinquan Liu（2007，
epfl-thesis-3893）、Lijie Wang（2022，epfl-thesis-8867）、
Benjamin Bauer（2021，epfl-thesis-10694）、Ahmad Odeh（2013，
epfl-thesis-5849）、Victoria He（2025，epfl-thesis-10683）、
David Schmid（2022，epfl-thesis-8930）、Markus Diehl（2019，
epfl-thesis-9720）图内无同名节点，note 已锚定论文 DOI 并注明勿
直接挂同名节点；Fei Wang、Hui-Yuan Daniel Chen、Van Thai Pham
亦同标常见名/别名锚定。导师侧：Hannes Bleuler、Majed Chergui、
Jürg Alexander Schiffmann 图内均无同名节点、无既有边（导师边/
学生边均 0），合并时新建节点。导师全名核名依据：三位均以 people
页 og:title/页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Hannes Bleuler「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/hannes.bleuler?lang=en | 43 + 3 人（1998–2023） | 46 | expand66 余量整表，本批重抓实测规模一致；codirector Tomohiro Nakade 同论文 Schiffmann 主名单边同在本批，note 已互注；Fei Wang 图内同名判不同人 |
| EPFL people 页 Majed Chergui「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/majed.chergui?lang=en | 34 + 2 人（2004–2024） | 36 | expand66 余量整表，本批重抓实测规模一致；Edoardo Baldini 同论文 Fabrizio Carbone codirector 边、Hui-Yuan Daniel Chen（codirector）同论文 Fabrizio Carbone 边已在既有边内，note 已注明；Van Thai Pham 与图内 Van Manh Pham 判不同人，Jinquan Liu、Lijie Wang、Benjamin Bauer、Ahmad Odeh 常见名 note 已锚定核身份 |
| EPFL people 页 Jürg Alexander Schiffmann「Past EPFL PhD Students」 | https://people.epfl.ch/jurg.schiffmann?lang=en | 18 人（2018–2026） | 18 | expand66 余量整表，本批重抓实测规模一致；无 codirector 名单；Tomohiro Nakade 同论文 Bleuler codirector 边同在本批，note 已互注；Victoria He、David Schmid、Markus Diehl 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导 codirector 名单 5 条、
companion 标注 5 条，另同论文主名单 2 条标注不主张唯一导师），
年份 1998–2026，导师 3 位，学生 99 名（批内双边 1 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,855 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,855 比主表 9,854 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–66 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Hannes Bleuler、Majed Chergui、Jürg Alexander
  Schiffmann 均无既有导师边、无既有学生边。
- 学生中 2 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 97 名无既有学生边。100 条带编号论文 DOI 与既有边 note
  重叠 2 例（即上述 2 条同论文边），批内同论文双边 1 例
  （Tomohiro Nakade）。图内同名核查（graph persons 24,072 条按
  姓名归一化精确匹配）：学生命中 3 名（2 名同论文既有 stub 节点
  合并挂同一节点、1 名判不同人）；别名候选 2 例（Hui-Yuan Daniel
  Chen、Van Thai Pham，均判不同人、note 已注明）。端点入图：
  学生端 3/100 条边命中图内同名节点（其中 2 条为同论文 stub 应
  挂同一节点、1 条为同名不同人应新建），导师端 0/3 入图、合并时
  新建。

## 抽检说明

- 三页 curl 抓取 HTTP 200（Hannes Bleuler 40,895、Majed Chergui
  32,641、Jürg Alexander Schiffmann 39,581 字节），导师全名与名单
  逐人核对（43+3、34+2、18+0），原始抓页存私有工作目录（不进
  公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接在对应页原文
  对应分区（主导/codirector）逐字命中、导师全名在页 og:title
  命中、codirector 标注与页上名单分区 100/100 一致、三整表全
  覆盖无缺漏无多余、列名与 expand66 一致、与既有边重叠 0、
  内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（expand66 第一组三表本批已取完，以下为
  余量整表，规模为本批重抓实测、与 expand66 记录一致，主导+
  codirector，均主表无其导师边）**：Nicola Marzari 26+1
  （https://people.epfl.ch/nicola.marzari?lang=en）、Mario
  Paolone 24+9（https://people.epfl.ch/mario.paolone?lang=en）、
  Drazen Dujic 22+0（https://people.epfl.ch/drazen.dujic?lang=en）、
  Alfred Rufer 34+0（https://people.epfl.ch/alfred.rufer?lang=en）、
  Rachid Cherkaoui 11+9
  （https://people.epfl.ch/rachid.cherkaoui?lang=en）、Francesco
  Mondada 16+1（https://people.epfl.ch/francesco.mondada?lang=en）、
  Arjen Lenstra 11+2
  （https://people.epfl.ch/arjen.lenstra?lang=en）、Mohamed Bouri
  3+9（https://people.epfl.ch/mohamed.bouri?lang=en）、Giulia
  Tagliabue 5+0（https://people.epfl.ch/giulia.tagliabue?lang=en）。
  恰 100 组合（任选一组、不得拆表凑数）：Marzari 27+Paolone 33+
  Dujic 22+Lenstra 13+Tagliabue 5=100；或 Rufer 34+Marzari 27+
  Dujic 22+Mondada 17=100；或 Paolone 33+Rufer 34+Cherkaoui 20+
  Lenstra 13=100。查核已入边勿重取：Dario Floreano（43+0 已全在
  主表），及 expand66 清单所列各导师与本批三位。Berkeley EECS
  Faculty 整表索引余 5 张学生边已全部在既有边（见 expand43），
  勿重取。
- **新发现候选整表（未入本批，供下轮组合，沿 expand65/66 记录）**：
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

未用 Magpie：整表由 expand66 余量第一组（46+36+18）整组取用、
逐页亲自核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
