# 扩批65 师承边（+100 边）

日期：2027-01-02。产出 `data/advisor_edges_expand65.csv`（100 边，列同
`advisor_edges_expand64.csv`）；本草稿与 CSV 由子任务产出，待合并时
追加到主表 `data/advisor_edges.csv`（现 9,654 行边，追加后应为
9,754）；未改 graph/site，未 build、未 commit/push。开工基线 HEAD
98824f1（Expand64 已入主表）；并行批次文件未触碰。

口径：沿用 expand7–64——整表优先、每条须公开整表明文，evidence_url
亲自打开核措辞（curl 抓页逐条核对名单姓名、年份、论文 DOI 链接），
evidence_note 逐条引原文并标注导师全名核名依据；合著不作证据；
争议/存疑不入（本批新增争议隐藏 0 条，expand38 的 Rebeiz 争议边
仍留置、未补入，见下）。共同指导各边都入并在 note 标注
codirector (companion)、不主张唯一导师；relation_type 全记 phd。

取表说明：expand64「EPFL people 整表余量」4 表（Nicolai Cramer
30+0、Henrik M. Rønnow 25+2、Fabrizio Carbone 15+3、Lenka
Zdeborová 6+0，合计 81）本批全取，本批重抓实测规模与 expand64
记录一致；余 19 边由本批新发现整表 Clémence Corminboeuf
「Past EPFL PhD Students」19+0 补齐，81+19=恰 100 边；五整表
全取、不拆表凑数。EPFL 名单年份照页原文记（含记 2026 的 10 条：
Bram Van Den Bossche、Seongmin Jeon、Vitalii Smal、Mikhail
Batov、Paolo Cattaneo、Rémi Claude、Odilon Duranthon、
Emanuele Troiani、Yuri Cho、Alexandre Alain Schöpfer）。100 条论文链接全部带编号
（dx.doi.org/10.5075/epfl-thesis-*），无无编号链接。共同指导
codirector 名单 5 条（Henrik M. Rønnow 页 2 条：Mikhail Batov
2026、Lin Yang 2017；Fabrizio Carbone 页 3 条：Edoardo Baldini
2017、Lukas Jürgen Hellbrück 2025、Thomas Schönenberger
2022），note 均已标注 companion、不主张唯一导师。批内同论文
双边 2 例：Lukas Jürgen Hellbrück（epfl-thesis-11124，Rønnow
主名单 + Carbone codirector 名单）与 Thomas Schönenberger
（epfl-thesis-9196，Rønnow 主名单 + Carbone codirector
名单），四条边 note 均已互相注明、合并时挂同一学生节点。
同论文另一导师边已在既有边内 3 条：Arash Alahgholipour Omrani
（2013，epfl-thesis-5682，既有 Andras Kis 边）、Lin Yang
（2017，epfl-thesis-7547，既有 László Forró 边）、Alexandre
Alain Schöpfer（2026，epfl-thesis-11571，既有 Jérôme Waser
边），note 已注明 same-thesis 边已存在、合并时挂同一学生节点，
且 Arash 与 Alexandre 两条主名单边亦标注不主张唯一导师。

同名身份核查：图内同名节点（graph persons 23,740 条按姓名归一化
精确匹配）学生命中 5 名：Arash Alahgholipour Omrani、Lin Yang、
Alexandre Alain Schöpfer 为上述同论文既有 stub 节点，合并时挂
同一节点；Yang Sun（Cramer 表 2019，epfl-thesis-9324）与图内
同名节点（数字/EDA 论文 2024–2026）判为不同人，note 已锚定并
注明勿合并；Shuang Wang（Rønnow 表 2013，epfl-thesis-5891）
与图内同名节点（数字/EDA 论文 2024）判为不同人，note 已锚定并
注明勿合并。别名候选核查（同首名+同姓、中间名不同）：Sung Hwan
Park（2020，epfl-thesis-10126）与图内 Sung-Yun Park、Sung-Sik
Park、Sung Min Park，Ping Huang（2017，epfl-thesis-7719）与
图内 Ping-Chen Huang，Hui-Yuan Daniel Chen（2024，
epfl-thesis-10669）与图内 Hui Chen，Kun-Han Lin（2020，
epfl-thesis-8293）与图内 Kun-You Lin 均判为不同人，note 已
注明、合并时新建节点。常见名另有 Yixuan Cao（2024，
epfl-thesis-10529）、Yun-Suk Jang（2019，epfl-thesis-9612）、
Seongmin Jeon（2026，epfl-thesis-11434）、Baihua Ye（2015，
epfl-thesis-6584）、Jin Fay Tan（2021，epfl-thesis-9170）、
Youngro Lee（2025，epfl-thesis-11312）、Aman Sharma（2025，
epfl-thesis-11567）、Yi Tseng（2021，epfl-thesis-8718）、
Yikai Yang（2023，epfl-thesis-9915）、Andreas Mann（2015，
epfl-thesis-6671）、Annabell Martin（2024，epfl-thesis-10609）、
Hugo Chao Cui（2024，epfl-thesis-10948）、Yuri Cho（2026，
epfl-thesis-11698）图内无同名节点，note 已锚定论文 DOI 并注明
勿直接挂同名节点；Sung Hwan Park、Yang Sun、Ping Huang、
Shuang Wang、Lin Yang、Hui-Yuan Daniel Chen、Kun-Han Lin
亦同标常见名锚定。导师侧：Nicolai Cramer、Henrik M. Rønnow、
Fabrizio Carbone、Lenka Zdeborová、Clémence Corminboeuf 图内
均无同名节点、无既有边（导师边/学生边均 0），合并时新建节点。
导师全名核名依据：五位均以 people 页 og:title/页内原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| EPFL people 页 Nicolai Cramer「Past EPFL PhD Students」 | https://people.epfl.ch/nicolai.cramer?lang=en | 30 人（2015–2026） | 30 | expand64 余量整表，本批重抓实测规模一致；无 codirector 名单；Sung Hwan Park、Yang Sun 图内同名/别名判不同人，Yixuan Cao、Yun-Suk Jang、Seongmin Jeon、Baihua Ye、Jin Fay Tan 常见名 note 已锚定核身份 |
| EPFL people 页 Henrik M. Rønnow「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/henrik.ronnow?lang=en | 25 + 2 人（2011–2026） | 27 | expand64 余量整表，本批重抓实测规模一致；Arash Alahgholipour Omrani 同论文 Andras Kis 边、Lin Yang（codirector）同论文 László Forró 边已在既有边内，note 已注明；Shuang Wang 图内同名判不同人，Ping Huang、Youngro Lee、Aman Sharma、Yi Tseng、Yikai Yang 常见名 note 已锚定核身份；Lukas Jürgen Hellbrück、Thomas Schönenberger 与 Carbone codirector 名单同论文双边，note 已互注 |
| EPFL people 页 Fabrizio Carbone「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/fabrizio.carbone?lang=en | 15 + 3 人（2013–2026） | 18 | expand64 余量整表，本批重抓实测规模一致；codirector 3 人 note 已标注 companion，其中 Lukas Jürgen Hellbrück、Thomas Schönenberger 同论文主导边在本批 Rønnow 表内、note 已互注；Hui-Yuan Daniel Chen 与图内 Hui Chen 判不同人，Andreas Mann 常见名 note 已锚定核身份 |
| EPFL people 页 Lenka Zdeborová「Past EPFL PhD Students」 | https://people.epfl.ch/lenka.zdeborova?lang=en | 6 人（2024–2026） | 6 | expand64 余量整表，本批重抓实测规模一致；无 codirector 名单；Hugo Chao Cui 常见名 note 已锚定核身份 |
| EPFL people 页 Clémence Corminboeuf「Past EPFL PhD Students」 | https://people.epfl.ch/clemence.corminboeuf?lang=en | 19 人（2012–2026） | 19 | 本批新发现整表（公开搜索发现、抓页实测 19 人），与 expand64 余量 81 恰凑 100；无 codirector 名单；Alexandre Alain Schöpfer 同论文 Jérôme Waser 边已在既有边内，note 已注明；Kun-Han Lin 与图内 Kun-You Lin 判不同人，Annabell Martin、Yuri Cho 常见名 note 已锚定核身份 |

合计入边 100 条（phd 100，其中共同指导 codirector 名单 5 条、
companion 标注 5 条，另同论文既有边/批内双边主名单 5 条标注
不主张唯一导师），年份 2011–2026，导师 5 位，学生 98 名
（批内双边 2 例）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，共 9,655 个唯一学生-导师对）按学生-导师对（归一化
  去标点/大小写/重音）去重：重复既有边 0 条（查重剔除 0 条）；本批
  内部重复对 0 条。附注：既有唯一对 9,655 比主表 9,654 多 1 对——
  Zhao Zhang→C. Patrick Yue 只在 slice2/trx_batchC 批次文件、未进
  主表（既有缺口，expand60–64 已记录，本批未擅自补，待合并时裁定）。
- 与 `data/person_exclusions.csv`（1 人）核对：学生/导师均 0 命中。
- 导师既有边：Nicolai Cramer、Henrik M. Rønnow、Fabrizio Carbone、
  Lenka Zdeborová、Clémence Corminboeuf 均无既有导师边、无既有
  学生边。
- 学生中 3 名已有既有学生边（均为同论文另一导师，见取表说明）；
  其余 95 名无既有学生边。100 条带编号论文 DOI 与既有边 note
  重叠 3 例（即上述 3 条同论文边）。图内同名核查（graph persons
  23,740 条按姓名归一化精确匹配）：学生命中 5 名（3 名同论文既有
  stub 节点合并挂同一节点、2 名判不同人）；别名候选 4 例
  （Sung Hwan Park、Ping Huang、Hui-Yuan Daniel Chen、Kun-Han
  Lin，均判不同人、note 已注明）。端点入图：学生端 5/100 条边
  命中图内同名节点（其中 3 条为同论文 stub 应挂同一节点、2 条
  为同名不同人应新建），导师端 0/5 入图、合并时新建。

## 抽检说明

- 五页 curl 抓取 HTTP 200（Nicolai Cramer 38,432、Henrik M.
  Rønnow 37,549、Fabrizio Carbone 34,931、Lenka Zdeborová
  41,809、Clémence Corminboeuf 32,381 字节），导师全名与名单
  逐人核对（30+0、25+2、15+3、6+0、19+0），原始抓页存私有
  工作目录（不进公开仓）。
- 写出 CSV 后独立复核（重解析原始抓页与 CSV 逐条比对）：100/100
  条 note 所引名单条目（姓名+年份）与论文 DOI 链接在对应页原文
  对应分区（主导/codirector）逐字命中、导师全名在页 og:title
  命中、codirector 标注与页上名单分区 100/100 一致、五整表全
  覆盖无缺漏无多余、列名与 expand64 一致、与既有边重叠 0、
  内部重复对 0、排除名单 0 命中、Rebeiz 不在表内。抽检准确率
  自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **EPFL people 整表余量（expand64 四表本批已取完，以下为本批
  新查核的未入整表，规模为本批抓页实测，主导+codirector）**：
  Herbert Shea 26+1（https://people.epfl.ch/herbert.shea?lang=en，
  主表无其导师边）、Luc Thévenaz 18+0
  （https://people.epfl.ch/luc.thevenaz?lang=en，主表无其导师边），
  合计 45 边，下一轮须再发现整表补齐组合（如 45 + 外源整表
  55，或单表 27/18 分别配 73/82），不得拆表凑数。查核已入边
  勿重取：Edoardo Charbon（34+1 已在主表）、Sabine Süsstrunk
  （23+4 已在主表）、Bart Deplancke（27+5 已在主表），及
  expand64 清单所列各导师与本批五位。Berkeley EECS Faculty
  整表索引余 5 张学生边已全部在既有边（见 expand43），勿重取。
- **新发现候选整表（未入本批，供下轮组合）**：Emmanuel Boutillon
  （Université Bretagne Sud / Lab-STICC）个人页「Former
  PhD-Students」整表 23 人
  （http://www-labsticc.univ-ubs.fr/~boutillon/anglais.html，
  expand64 记录、本批重抓实测仍 23 条；多条记共同指导机构、
  个别条目年份/学位机构须逐条另核）；Edwin K. P. Chong
  （Colorado State University）页「Past PhD Students」整表
  39 人（https://www.engr.colostate.edu/~echong/gradstudents.shtml，
  本批抓页实测 39 条，其中 Sanjiv Bavishi 一条未记 PhD 年份、
  取时须另核，Bowen Li 记 Ph.D. November 2026）。两表与
  Herbert Shea 27、Luc Thévenaz 18 任一子集均不恰凑 100，
  须再找整表组合；取时重抓核规模与措辞后再用。

## Magpie 使用

未用 Magpie：整表由 expand64 余量（81）加公开搜索新发现整表
（19）组合、逐页亲自核措辞已达标，事实逐页核、模型线索不作
证据，故无需 research 组找线索（实际模型/token：无）。
