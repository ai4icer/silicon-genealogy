# 扩批41 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand41.csv`（100 边，列同
`advisor_edges_expand40.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD b80e452；并行批次文件
（bios/name_zh/papers/corresponding/institutions 等 expand41 文件）未触碰。

口径：沿用 expand7–40——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导组各边都入并在 note 标注 companion edge(s)、不主张唯一导师；
relation_type 按 Thesis Type 记（phd 98 条、masters 2 条记 ms）。

取表说明与 expand40 留置计数更正：expand40 留置清单称 Caltech EE
Alumni 余部「41 行/41 组、均为 1 行组、全取展开 71 边」，本批整表
复核发现其中 'Cuk, Middlebrook'（15 行）与 Middlebrook（13 行）两组
已在 expand37 整组取过（学生-导师对与既有边逐对重复），留置清单
误按各 1 行计入。真实余部为 39 组/39 行学生、展开 68 边。本批按
留置清单顺序整组全取这 39 组（未拆组、无整组跳过），Caltech 整表
可续取部分至此取尽；不足的 32 边另找公开整表续足：EPFL people
官方页「Teaching & PhD / Past EPFL PhD Students」整表两张——
Maher Kayal 页 27 人 + 同页「as codirector」1 人 = 28 边，
Raphaël Butté 页「as codirector」4 人 = 4 边，合计恰 32 边，
整表全取、未拆表。EPFL 页式与既有 Christian Enz 边同源同口径
（people.epfl.ch，Past EPFL PhD Students 名单带论文 DOI 链接）；
codirector 名单按 Enz 先例入边并在 note 标注 codirector、
不主张唯一导师。姓氏→全名逐组以该生论文的 CaltechTHESIS 官方
记录 Advisor/Advisors 字段消歧（见下表）；EPFL 两位导师全名
（Maher Kayal、Raphaël Butté）以 people 页原文为准。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表余部 39 整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批 39 组 39 行学生 | 68 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；39 行 Institution 均为 California Institute of Technology，Thesis Type phd 37 行 + masters 2 行（Knapp 组 Harold Leon Levinton 1937、Millikan 组 Francis William Maxstadt 1925，记 ms）；共同指导 26 组各边都入（其中 3 导师组 3 组） |
| EPFL people 页 Maher Kayal「Past EPFL PhD Students」+「as codirector」 | https://people.epfl.ch/maher.kayal?lang=en | 27 + 1 人（2005–2020） | 28 | 名单逐人带 EPFL 论文 DOI 链接（dx.doi.org/10.5075/epfl-thesis-*），note 逐条引名单原文与 DOI；codirector 1 人（Camillo Stefanucci，2016）note 已标注 |
| EPFL people 页 Raphaël Butté「Past EPFL PhD Students as codirector」 | https://people.epfl.ch/raphael.butte?lang=en | 4 人（2014–2018） | 4 | 该页无主导名单、仅 codirector 名单 4 人，整表全取，note 逐条标注 codirector、不主张唯一导师 |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Edward C. Posner + Palghat P. Vaidyanathan（'Posner, Vaidyanathan'，共同指导） | 2 | 1990 | CaltechTHESIS https://thesis.caltech.edu/806/ 明文「Advisors: Posner, Edward C.; Vaidyanathan, P. P.」（Anamitra Makur，1990） |
| John C. Doyle + Hardy Cross Martel（'Doyle, Martel'，共同指导） | 2 | 1990 | CaltechTHESIS https://thesis.caltech.edu/4244/ 明文「Advisors: Doyle, John Comstock; Martel, Hardy Cross」（Roy S.R. Smith，1990） |
| Hardy Cross Martel + Demetri Psaltis（'Martel, Psaltis'，共同指导） | 2 | 1989 | CaltechTHESIS https://thesis.caltech.edu/555/ 明文「Advisors: Psaltis, Demetri; Martel, Hardy Cross」（Fai Ho Mok，1989） |
| Hardy Cross Martel + Athanasios Sideris（'Martel, Sideris'，共同指导） | 2 | 1989 | CaltechTHESIS https://thesis.caltech.edu/425/ 明文「Advisors: Sideris, Athanasios; Martel, Hardy Cross」（Ricardo Salvador Sánchez Peña，1989） |
| Hardy Cross Martel + David B. Rutledge（'Martel, Rutledge'，共同指导） | 2 | 1989 | CaltechTHESIS https://thesis.caltech.edu/646/ 明文「Advisors: Rutledge, David B.; Martel, Hardy Cross」（Wyman Lee Williams，1989） |
| Rodney M. Goodman + Hardy Cross Martel（'Goodman, Martel'，共同指导） | 2 | 1988 | CaltechTHESIS https://thesis.caltech.edu/462/ 明文「Advisors: Goodman, Rodney M.; Martel, Hardy Cross」（Padhraic Smyth，1988） |
| Hardy Cross Martel + Marc-Aurele Nicolet（'Martel, Nicolet'，共同指导） | 2 | 1988 | CaltechTHESIS https://thesis.caltech.edu/439/ 明文「Advisors: Nicolet, Marc-Aurele; Martel, Hardy Cross」（Frank Cheung Tao So，1988） |
| Thomas Kirk Caughey + Marc-Aurele Nicolet（'Caughey, Nicolet'，共同指导） | 2 | 1985 | CaltechTHESIS https://thesis.caltech.edu/1178/ 明文「Advisors: Nicolet, Marc-Aurele; Caughey, Thomas Kirk」（Chuen-Der Lien，1985） |
| Hardy Cross Martel + John Robinson Pierce（'Martel, Pierce'，共同指导） | 2 | 1977 | CaltechTHESIS https://thesis.caltech.edu/17806/ 明文「Advisors: Pierce, John Robinson; Martel, Hardy Cross」（Craig McClain Cheetham，1977） |
| Thomas Conley, Jr. McGill（'McGill'） | 1 | 1975 | CaltechTHESIS https://thesis.caltech.edu/14519/ 明文「Advisor: McGill, Thomas C.」（Yoshiaki Daimon-Hagihara，1975） |
| James Oeland McCaldin（'McCaldin'） | 1 | 1975 | CaltechTHESIS https://thesis.caltech.edu/14410/ 明文「Advisor: McCaldin, James Oeland」（Haluk Sankur，1975） |
| John H. Seinfeld（'Seinfeld'） | 1 | 1973 | CaltechTHESIS https://thesis.caltech.edu/10534/ 明文「Advisor: Seinfeld, John H.」（Thomas King Lin Yu，1973） |
| Thomas Kirk Caughey + Hardy Cross Martel（'Caughey, Martel'，共同指导） | 2 | 1971 | CaltechTHESIS https://thesis.caltech.edu/10504/ 明文「Advisors: Martel, Hardy Cross; Caughey, Thomas Kirk」（Mashood Olayide Adegbola，1971） |
| Roy W. Gould + Robert V. Langmuir（'Gould, Langmuir'，共同指导） | 2 | 1965 | CaltechTHESIS https://thesis.caltech.edu/3775/ 明文「Advisors: Langmuir, Robert V.; Gould, Roy Walter」（Robert Harold Bond，1965） |
| David J. Braverman（'Braverman'） | 1 | 1965 | CaltechTHESIS https://thesis.caltech.edu/8789/ 明文「Advisor: Braverman, David J.」（Robert Francis Pawula，1965） |
| Floyd Bernard Humphrey + Gilbert D. McCann（'Humphrey, McCann'，共同指导） | 2 | 1964 | CaltechTHESIS https://thesis.caltech.edu/4311/ 明文「Advisors: McCann, Gilbert Donald; Humphrey, Floyd Bernard」（Bernard Charles Reardon，1964） |
| Francis J. Mullin（'Mullin'） | 1 | 1963 | CaltechTHESIS https://thesis.caltech.edu/6892/ 明文「Advisor: Mullin, Francis J.」（Jacques J. de Barbeyrac Saint-Maurice，1963） |
| Daniel G. Dow + Roy W. Gould（'Dow, Gould'，共同指导） | 2 | 1962 | CaltechTHESIS https://thesis.caltech.edu/6588/ 明文「Advisors: Dow, Daniel G.; Gould, Roy Walter」（Fred Ichiro Shimabukuro，1962） |
| Daniel G. Dow（'Dow'） | 1 | 1961 | CaltechTHESIS https://thesis.caltech.edu/1071/ 明文「Advisor: Dow, Daniel G.」（Richard Michael Aron，1961） |
| Francis J. Mullin + Charles H. Wilts（'Mullin, Wilts'，共同指导） | 2 | 1961 | CaltechTHESIS https://thesis.caltech.edu/6312/ 明文「Advisors: Mullin, Francis J.; Wilts, Charles H.」（Elliot Neil Pinson，1961） |
| Robert V. Langmuir + R. David Middlebrook（'Langmuir, Middlebrook'，共同指导） | 2 | 1960 | CaltechTHESIS https://thesis.caltech.edu/1859/ 明文「Advisors: Middlebrook, Robert David; Langmuir, Robert V.」（Carver A. Mead，1960） |
| Robert Smith MacMillan（'MacMillan'） | 1 | 1959 | CaltechTHESIS https://thesis.caltech.edu/655/ 明文「Advisor: MacMillan, Robert Smith」（Willard Van Tuyl Rusch，1959） |
| Richard Phillips Feynman（'Feynman'） | 1 | 1959 | CaltechTHESIS https://thesis.caltech.edu/737/ 明文「Advisor: Feynman, Richard Phillips」（Frank Lee Vernon，1959） |
| Stanley P. Frankel + Gilbert D. McCann（'Frankel, McCann'，共同指导） | 2 | 1956 | CaltechTHESIS https://thesis.caltech.edu/1092/ 明文「Advisors: Frankel, Stanley P.; McCann, Gilbert Donald」（Robert Royce Johnson，1956） |
| Richard H. MacNeal + Gilbert D. McCann（'MacNeal, McCann'，共同指导） | 2 | 1955 | CaltechTHESIS https://thesis.caltech.edu/4767/ 明文「Advisors: McCann, Gilbert Donald; MacNeal, Richard H.」（Stephen Franklin Crumb，1955） |
| Milton S. Plesset（'Plesset'） | 1 | 1954 | CaltechTHESIS https://thesis.caltech.edu/4954/ 明文「Advisor: Plesset, Milton S.」（John Albert Stallkamp，1954） |
| Gilbert D. McCann + William Hayward Pickering + Charles H. Wilts（'McCann, Pickering, Wilts'，共同指导） | 3 | 1953 | CaltechTHESIS https://thesis.caltech.edu/1431/ 明文「Advisors: McCann, Gilbert Donald; Pickering, William Hayward; Wilts, Charles H.」（Jack Steele Anderson，1953） |
| William Hayward Pickering + Robert P. Sharp（'Pickering, Sharp'，共同指导） | 2 | 1951 | CaltechTHESIS https://thesis.caltech.edu/8684/ 明文「Advisors: Pickering, William Hayward; Sharp, Robert P.」（Bernard Owen Steenson，1951） |
| Samuel Stuart Mackeown + William Hayward Pickering（'Mackeown, Pickering'，共同指导） | 2 | 1950 | CaltechTHESIS https://thesis.caltech.edu/10644/ 明文「Advisors: Pickering, William Hayward; Mackeown, Samuel Stuart」（Fred Peter Adler，1950） |
| Frederick C. Lindvall + Gilbert D. McCann（'Lindvall, McCann'，共同指导） | 2 | 1949 | CaltechTHESIS https://thesis.caltech.edu/17418/ 明文「Advisors: McCann, Gilbert Donald; Lindvall, Frederick C.」（Robert Royce Bennett，1949） |
| Henry Victor Neher + William Hayward Pickering（'Neher, Pickering'，共同指导） | 2 | 1949 | CaltechTHESIS https://thesis.caltech.edu/17433/ 明文「Advisors: Neher, Henry Victor; Pickering, William Hayward」（Arthur Trew Biehl，1949） |
| Hans Wolfgang Liepmann + Frederick C. Lindvall（'Liepmann, Lindvall'，共同指导） | 2 | 1949 | CaltechTHESIS https://thesis.caltech.edu/4383/ 明文「Advisors: Lindvall, Frederick C.; Liepmann, Hans Wolfgang」（Ruben Fred Mettler，1949） |
| Henry Victor Neher（'Neher'） | 1 | 1948 | CaltechTHESIS https://thesis.caltech.edu/16321/ 明文「Advisor: Neher, Henry Victor」（Nicholas Anthony Begovich，1948） |
| William Ralph Smythe（'Smythe'） | 1 | 1948 | CaltechTHESIS https://thesis.caltech.edu/4612/ 明文「Advisor: Smythe, William Ralph」（Charles Harold Wilts，1948） |
| David Hagelbarger + Samuel Stuart Mackeown + William Hayward Pickering（'Hagelbarger, Mackeown, Pickering'，共同指导） | 3 | 1946 | CaltechTHESIS https://thesis.caltech.edu/17199/ 明文「Advisors: Mackeown, Samuel Stuart; Pickering, William Hayward; Hagelbarger, David」（Howard Baller，1946） |
| Donald S. Clark + Frederick C. Lindvall + Royal Wasson Sorensen（'Clark, Lindvall, Sorensen'，共同指导） | 3 | 1944 | CaltechTHESIS https://thesis.caltech.edu/17646/ 明文「Advisors: Lindvall, Frederick C.; Sorensen, Royal Wasson; Clark, Donald S.」（Robert Charles McMaster，1944） |
| Robert T. Knapp（'Knapp'） | 1 | 1937 | CaltechTHESIS https://thesis.caltech.edu/16873/ 明文「Advisor: Knapp, Robert T.」（Harold Leon Levinton，1937） |
| Frederick C. Lindvall + Samuel Stuart Mackeown（'Lindvall, Mackeown'，共同指导） | 2 | 1935 | CaltechTHESIS https://thesis.caltech.edu/16790/ 明文「Advisors: Lindvall, Frederick C.; Mackeown, Samuel Stuart」（Paul Frank Genachte，1935） |
| Robert Andrews Millikan（'Millikan'） | 1 | 1925 | CaltechTHESIS https://thesis.caltech.edu/2532/ 明文「Advisor: Millikan, Robert Andrews」（Francis William Maxstadt，1925） |
合计入边 100 条（phd 98 + ms 2），年份 1925–2020，导师 42 位，
学生 71 名（Caltech 39 名 + EPFL 32 名）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件）按学生-导师对（归一化去标点/大小写/重音）去重：
  重复既有边 0 条；本批内部重复 0 条。
- 导师既有情况：21 位已有既有导师边与图内节点（Edward C. Posner、
  Palghat P. Vaidyanathan、John C. Doyle、Hardy Cross Martel、
  Demetri Psaltis、Athanasios Sideris、David B. Rutledge、
  Marc-Aurele Nicolet、John Robinson Pierce、Thomas Conley, Jr. McGill、
  Roy W. Gould、Robert V. Langmuir、Floyd Bernard Humphrey、
  Gilbert D. McCann、Charles H. Wilts、R. David Middlebrook、
  Richard H. MacNeal、William Hayward Pickering、Samuel Stuart Mackeown、
  Frederick C. Lindvall、Royal Wasson Sorensen，其中 6 位取既有边/
  图内名合并、note 已标注）；1 位图内已有同名节点、无既有导师边
  （Robert Smith MacMillan）；其余 20 位图内无同名记录（合并时新建，
  含 Maher Kayal、Raphaël Butté、Richard Phillips Feynman、
  Robert Andrews Millikan 等）。
- 图内同名核查（graph persons 19,557 条按姓名归一化精确匹配）：
  学生中 4 名有同名节点——Carver A. Mead（Caltech 1960，判定同一人，
  合并时并入既有节点，note 已标注）；Charles Harold Wilts 与
  Francis William Maxstadt 分别为既有导师 Charles H. Wilts 与
  expand40 导师 Francis W. Maxstadt 本人（note 已标注）；
  Mathieu Coustans（Kayal 组，2019）图内有同名节点，note 已标注
  合并前核身份；Georgios Lilis（Kayal 组，EPFL 2017）另有同名
  既有学生边（Ehsan Afshari，Cornell University，2008），身份
  未假定同一，note 已标注 homonym check、合并须谨慎。其余学生
  无同名节点、无既有导师边。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节，与
  expand36–40 同规模）解析 818 行，表头 Year/First Name/Last Name/
  Thesis Type/Title/Institution/Doi/Option/Advisors 逐字核对；39 组
  39 行逐行核 Year/姓名/Thesis Type/Title/Institution/Advisors。
  余部对账更正见上：expand40 留置的 'Cuk, Middlebrook' 15 行与
  Middlebrook 13 行已在 expand37 入边，本批未重取。
- 39 组各取该生论文的 CaltechTHESIS 官方记录（经表内标题链接
  resolver 解析）亲自 curl 打开，39/39 HTTP 200，Advisor/Advisors
  字段逐字核对并引入 note；39 组表内姓氏与记录导师姓氏逐组一致，
  无消歧失败、无整组跳过。
- EPFL 两页 curl 抓取 HTTP 200，导师全名与名单逐人核对
  （Maher Kayal 27+1、Raphaël Butté codirector 4）。
- 写出 CSV 后独立复核：68/68 条 Caltech note 所引论文题在来源页
  原文（HTML 反转义后）逐字命中、39/39 条 Advisor/Advisors 字段
  在对应 CaltechTHESIS 记录页逐字命中、32/32 条 EPFL 名单条目
  （姓名+年份）在对应 people 页逐字命中、与既有边重叠 0、
  内部重复 0、Rebeiz 不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **Caltech EE Alumni 整表已取尽**：可续取组本批全取；余
  Advisors='Unknown' 39 行与空值 12 行不可入；Hajimiri 组
  Edward Arthur Keehr（2011）1 行仍未入既有边（沿 expand40
  留置口径排除）、Emami 12 行已全部在既有边，勿整组重取。
- **EPFL people 整表余量（后续批次可用，2027-01-01 实测名单规模，
  主导+codirector）**：Giovanni De Micheli 35+6、Edoardo Charbon
  34+1、David Atienza 38+2、Sandro Carrara 14+10、Andreas Burg
  17+8、Paolo Ienne 17+2、Michael Gastpar 9、Elison Matioli 15+1、
  Babak Falsafi 19+3 等（people.epfl.ch/<slug>?lang=en 同页式；
  取前逐对查重，codirector 标注同本批口径）。Berkeley EECS
  Faculty 整表索引余 5 张（Elad Alon/Bernhard Boser/Rikky Muller/
  Clark Nguyen/Borivoje Nikolic）学生边已全部在既有边（经年份页
  入过），勿重取。

## Magpie 使用

未用 Magpie：Caltech 取表顺序由 expand40 留置清单直接给出（计数
更正经整表复核），补表为 EPFL 官方 people 页整表（与既有 Enz 边
同源），导师全名逐组核 CaltechTHESIS 官方记录、逐行亲自核措辞
已达标，事实逐页核、模型线索不作证据，故无需 research 组找线索
（实际模型/token：无）。
