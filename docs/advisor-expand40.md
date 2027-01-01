# 扩批40 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand40.csv`（100 边，列同
`advisor_edges_expand39.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD d990879；并行批次文件未触碰。

口径：沿用 expand7–39——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
新增争议隐藏 0 条，expand38 的 Rebeiz 争议边仍留置、未补入，见下）。
共同指导组各边都入并在 note 标注 companion edge(s)、不主张唯一导师；
relation_type 按 Thesis Type 记（phd 99 条、masters 1 条记 ms）。

取表说明：按 expand39 留置清单顺序续取 Caltech EE Alumni 整表余部
（可续取 106 行/100 组）：先取 2 行整组 6 组 Golomb + Langmuir +
'McCann, Wilts' + MacNeal + Lindvall + Maxstadt = 12 行学生（展开
14 边），再按整表出现顺序续取 1 行整组 53 组 Mirhosseini、Greer、
Cvitanić、Van Valen、'Hallinan, Padin'、Yue、Kostina、Anandkumar、
'Effros, Kostina'、Yeh、'Choo, Gharib'、van Zyl、Painter、Minnich、
Hallinan、'Chandy, Ledyard, Low, Wierman'、'Hassibi, Low'、Golwala、
'Abu-Mostafa, Perona'、'Chandy, Hassibi, Low, Wierman'、Hoffmann、
'Hassibi, Wierman'、'Adolphs, Koch'、Heath、'Low, Wierman'、Schulman、
'Kim, Rutledge, van Zyl'、'Bossaerts, Quartz'、Avouac、Quartz、
'Crosignani, Yariv'、Roukes、'Hassibi, Murray'、'Doyle, Low'、
'Hoffmann, van Zyl'、'Burdick, Martinoli'、Quake、Janda、Readhead、
'Bossaerts, Psaltis'、Koch、Neugebauer、Goldsmith、'Quake, Scherer'、
'Goldsmith, Vaidyanathan'、Bower、'Psaltis, Scherer'、'Scherer, Yariv'、
'Doyle, Murray'、'McEliece, Posner, Zimmerman'、'Drever, Raab, Yariv'、
Hopfield、'Fox, Posner' = 53 行学生（展开 86 边），入边恰达 100，
未拆组、无整组跳过。姓氏→全名逐组以该组最早一篇学生论文的
CaltechTHESIS 官方记录 Advisor/Advisors 字段消歧（见下表）；
Kim（Yunjin Kim）、Yue（Yisong Yue）、Heath（James R. Heath）、
Fox（Geoffrey C. Fox）、Koch（Christof Koch）等有歧义姓氏均由官方
记录唯一确定。

争议隐藏：本批 0 条新增。expand38 留置的 Gabriel M. Rebeiz→Martel
（1988）争议边本批未补入（CSV 内无 Rebeiz），仍待裁定。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表上述 59 整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批 59 组 65 行学生 | 100 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；65 行 Institution 均为 California Institute of Technology，Thesis Type phd 64 行 + masters 1 行（Maxstadt 组 Lloyd Edward Swedlund，1928，记 ms）；共同指导 27 组各边都入（其中 3 导师组 3 组、4 导师组 2 组） |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Solomon W. Golomb（'Golomb'） | 2 | 1962–1963 | CaltechTHESIS https://thesis.caltech.edu/5432/ 明文「Golomb, Solomon W.」（Jack Justin Stiffler，1962） |
| Robert V. Langmuir（'Langmuir'） | 2 | 1956–1959 | CaltechTHESIS https://thesis.caltech.edu/2490/ 明文「Langmuir, Robert V.」（Hardy Cross Martel，1956） |
| Gilbert D. McCann + Charles H. Wilts（'McCann, Wilts'，共同指导） | 4 | 1954–1958 | CaltechTHESIS https://thesis.caltech.edu/159/ 明文「McCann, Gilbert Donald; Wilts, Charles H.」（Harry Nelson Upthegrove，1954） |
| Richard H. MacNeal（'MacNeal'） | 2 | 1953–1955 | CaltechTHESIS https://thesis.caltech.edu/1448/ 明文「MacNeal, Richard H.」（Jerome King Delson，1953） |
| Frederick C. Lindvall（'Lindvall'） | 2 | 1937–1950 | CaltechTHESIS https://thesis.caltech.edu/16421/ 明文「Lindvall, Frederick C.」（Paul Frederick Hawley，1937） |
| Francis W. Maxstadt（'Maxstadt'） | 2 | 1928–1936 | CaltechTHESIS https://thesis.caltech.edu/760/ 明文「Maxstadt, Francis W.」（Lloyd Edward Swedlund，1928） |
| Mohammad Mirhosseini（'Mirhosseini'） | 1 | 2026 | CaltechTHESIS https://thesis.caltech.edu/17837/ 明文「Mirhosseini, Mohammad」（Alkım Berke Bozkurt，2026） |
| Julia R. Greer（'Greer'） | 1 | 2026 | CaltechTHESIS https://thesis.caltech.edu/17874/ 明文「Greer, Julia R.」（Wenyuan Chen，2026） |
| Jakša Cvitanić（'Cvitanić'） | 1 | 2026 | CaltechTHESIS https://thesis.caltech.edu/18609/ 明文「Cvitanić, Jakša」（Harshkooshal Kamlesh Gandhi，2026） |
| David A. Van Valen（'Van Valen'） | 1 | 2026 | CaltechTHESIS https://thesis.caltech.edu/18651/ 明文「Van Valen, David A.」（Qilin Li，2026） |
| Gregg W. Hallinan + Stephen Padin（'Hallinan, Padin'，共同指导） | 2 | 2025 | CaltechTHESIS https://thesis.caltech.edu/17366/ 明文「Hallinan, Gregg W.; Padin, Stephen」（Kiran Arik Shila，2025） |
| Yisong Yue（'Yue'） | 1 | 2024 | CaltechTHESIS https://thesis.caltech.edu/16314/ 明文「Yue, Yisong」（Yujia Huang，2024） |
| Victoria Kostina（'Kostina'） | 1 | 2023 | CaltechTHESIS https://thesis.caltech.edu/15004/ 明文「Kostina, Victoria」（Nian Guo，2023） |
| Anima Anandkumar（'Anandkumar'） | 1 | 2023 | CaltechTHESIS https://thesis.caltech.edu/15219/ 明文「Anandkumar, Anima」（Ali Sahin Lale，2023） |
| Michelle Effros + Victoria Kostina（'Effros, Kostina'，共同指导） | 2 | 2023 | CaltechTHESIS https://thesis.caltech.edu/15253/ 明文「Effros, Michelle; Kostina, Victoria」（Recep Can Yavas，2023） |
| Nai-Chang Yeh（'Yeh'） | 1 | 2021 | CaltechTHESIS https://thesis.caltech.edu/14193/ 明文「Yeh, Nai-Chang」（Deepan Kishore Kumar，2021） |
| Hyuck Choo + Morteza Gharib（'Choo, Gharib'，共同指导） | 2 | 2020 | CaltechTHESIS https://thesis.caltech.edu/11754/ 明文「Choo, Hyuck; Gharib, Morteza」（Hyunjun Cho，2020） |
| Jakob Johannes van Zyl（'van Zyl'） | 1 | 2020 | CaltechTHESIS https://thesis.caltech.edu/11755/ 明文「van Zyl, Jakob J.」（Yu Xian Lim，2020） |
| Oskar Jon Painter（'Painter'） | 1 | 2020 | CaltechTHESIS https://thesis.caltech.edu/13798/ 明文「Painter, Oskar J.」（Hengjiang Ren，2020） |
| Austin J. Minnich（'Minnich'） | 1 | 2019 | CaltechTHESIS https://thesis.caltech.edu/11578/ 明文「Minnich, Austin J.」（Junlong Kou，2019） |
| Gregg W. Hallinan（'Hallinan'） | 1 | 2018 | CaltechTHESIS https://thesis.caltech.edu/11016/ 明文「Hallinan, Gregg W.」（Ryan McKay Monroe，2018） |
| K. Mani Chandy + John O. Ledyard + Steven Low + Adam C. Wierman（'Chandy, Ledyard, Low, Wierman'，共同指导） | 4 | 2016 | CaltechTHESIS https://thesis.caltech.edu/9765/ 明文「Low, Steven H.; Wierman, Adam C.; Chandy, K. Mani; Ledyard, John O.」（Wuhan Desmond Cai，2016） |
| Babak Hassibi + Steven Low（'Hassibi, Low'，共同指导） | 2 | 2016 | CaltechTHESIS https://thesis.caltech.edu/9317/ 明文「Hassibi, Babak; Low, Steven H.」（Masoud Farivar，2016） |
| Sunil Golwala（'Golwala'） | 1 | 2015 | CaltechTHESIS https://thesis.caltech.edu/8898/ 明文「Golwala, Sunil」（Ran Duan，2015） |
| Yaser Said Abu-Mostafa + Pietro Perona（'Abu-Mostafa, Perona'，共同指导） | 2 | 2015 | CaltechTHESIS https://thesis.caltech.edu/8888/ 明文「Abu-Mostafa, Yaser S.; Perona, Pietro」（Carlos Roberto González Palacios，2015） |
| K. Mani Chandy + Babak Hassibi + Steven Low + Adam C. Wierman（'Chandy, Hassibi, Low, Wierman'，共同指导） | 4 | 2014 | CaltechTHESIS https://thesis.caltech.edu/8458/ 明文「Low, Steven H.; Wierman, Adam C.; Chandy, K. Mani; Hassibi, Babak」（Subhonmesh Bose，2014） |
| Michael R. Hoffmann（'Hoffmann'） | 1 | 2014 | CaltechTHESIS https://thesis.caltech.edu/8456/ 明文「Hoffmann, Michael R.」（Penvipha Satsanarukkit，2014） |
| Babak Hassibi + Adam C. Wierman（'Hassibi, Wierman'，共同指导） | 2 | 2012 | CaltechTHESIS https://thesis.caltech.edu/7064/ 明文「Hassibi, Babak; Wierman, Adam C.」（Elizabeth Anne Bodine-Baron，2012） |
| Ralph Adolphs + Christof Koch（'Adolphs, Koch'，共同指导） | 2 | 2012 | CaltechTHESIS https://thesis.caltech.edu/7105/ 明文「Koch, Christof; Adolphs, Ralph」（Jonathan Harel，2012） |
| James R. Heath（'Heath'） | 1 | 2012 | CaltechTHESIS https://thesis.caltech.edu/6750/ 明文「Heath, James R.」（Ruo-Gu Huang，2012） |
| Steven Low + Adam C. Wierman（'Low, Wierman'，共同指导） | 2 | 2012 | CaltechTHESIS https://thesis.caltech.edu/7121/ 明文「Low, Steven H.; Wierman, Adam C.」（Jayakrishnan U. Nair，2012） |
| Leonard J. Schulman（'Schulman'） | 1 | 2010 | CaltechTHESIS https://thesis.caltech.edu/5763/ 明文「Schulman, Leonard J.」（Chih-Kai Ko，2010） |
| Yunjin Kim + David B. Rutledge + Jakob Johannes van Zyl（'Kim, Rutledge, van Zyl'，共同指导） | 3 | 2009 | CaltechTHESIS https://thesis.caltech.edu/1684/ 明文「Rutledge, David B.; van Zyl, Jakob J.; Kim, Yunjin」（Motofumi Arii，2009） |
| Peter L. Bossaerts + Steven R. Quartz（'Bossaerts, Quartz'，共同指导） | 2 | 2008 | CaltechTHESIS https://thesis.caltech.edu/4273/ 明文「Bossaerts, Peter L.; Quartz, Steven R.」（Antoine Jean Bruguier，2008） |
| Jean-Philippe Avouac（'Avouac'） | 1 | 2008 | CaltechTHESIS https://thesis.caltech.edu/1881/ 明文「Avouac, Jean-Philippe」（Sebastien Leprince，2008） |
| Steven R. Quartz（'Quartz'） | 1 | 2007 | CaltechTHESIS https://thesis.caltech.edu/1561/ 明文「Quartz, Steven R.」（Cédric Robert Anen，2007） |
| Bruno Crosignani + Amnon Yariv（'Crosignani, Yariv'，共同指导） | 2 | 2007 | CaltechTHESIS https://thesis.caltech.edu/636/ 明文「Yariv, Amnon; Crosignani, Bruno」（John Myun Choi，2007） |
| Michael Lee Roukes（'Roukes'） | 1 | 2007 | CaltechTHESIS https://thesis.caltech.edu/5213/ 明文「Roukes, Michael Lee」（Philip Xiao-Li Feng，2007） |
| Babak Hassibi + Richard M. Murray（'Hassibi, Murray'，共同指导） | 2 | 2007 | CaltechTHESIS https://thesis.caltech.edu/3157/ 明文「Murray, Richard M.; Hassibi, Babak」（Vijay Gupta，2007） |
| John C. Doyle + Steven Low（'Doyle, Low'，共同指导） | 2 | 2007 | CaltechTHESIS https://thesis.caltech.edu/2204/ 明文「Doyle, John Comstock; Low, Steven H.」（Lun Li，2007） |
| Michael R. Hoffmann + Jakob Johannes van Zyl（'Hoffmann, van Zyl'，共同指导） | 2 | 2006 | CaltechTHESIS https://thesis.caltech.edu/4499/ 明文「Hoffmann, Michael R.; van Zyl, Jakob J.」（Shervin Taghavi Larigani，2006） |
| Joel Wakeman Burdick + Alcherio Martinoli（'Burdick, Martinoli'，共同指导） | 2 | 2006 | CaltechTHESIS https://thesis.caltech.edu/1876/ 明文「Burdick, Joel Wakeman; Martinoli, Alcherio」（Kjerstin Irja Williams，2006） |
| Stephen R. Quake（'Quake'） | 1 | 2003 | CaltechTHESIS https://thesis.caltech.edu/2294/ 明文「Quake, Stephen R.」（Guillaume Lessard，2003） |
| Kenneth C. Janda（'Janda'） | 1 | 2002 | CaltechTHESIS https://thesis.caltech.edu/2129/ 明文「Janda, Kenneth C.」（Ichiro Aoki，2002） |
| Anthony C. S. Readhead（'Readhead'） | 1 | 2002 | CaltechTHESIS https://thesis.caltech.edu/1512/ 明文「Readhead, Anthony C. S.」（Scott David Kee，2002） |
| Peter L. Bossaerts + Demetri Psaltis（'Bossaerts, Psaltis'，共同指导） | 2 | 2002 | CaltechTHESIS https://thesis.caltech.edu/6372/ 明文「Psaltis, Demetri; Bossaerts, Peter L.」（José Mumbrú，2002） |
| Christof Koch（'Koch'） | 1 | 2002 | CaltechTHESIS https://thesis.caltech.edu/6262/ 明文「Koch, Christof」（Alberto Pesavento，2002） |
| Gerry Neugebauer（'Neugebauer'） | 1 | 2002 | CaltechTHESIS https://thesis.caltech.edu/3564/ 明文「Neugebauer, Gerry」（Teerachai Nicholas Pornsinsirirak，2002） |
| Andrea J. Goldsmith（'Goldsmith'） | 1 | 2001 | CaltechTHESIS https://thesis.caltech.edu/6190/ 明文「Goldsmith, Andrea Jo」（Neelesh B. Mehta，2001） |
| Stephen R. Quake + Axel Scherer（'Quake, Scherer'，共同指导） | 2 | 2000 | CaltechTHESIS https://thesis.caltech.edu/6082/ 明文「Scherer, Axel; Quake, Stephen R.」（Hou-Pu Chou，2000） |
| Andrea J. Goldsmith + Palghat P. Vaidyanathan（'Goldsmith, Vaidyanathan'，共同指导） | 2 | 1998 | CaltechTHESIS https://thesis.caltech.edu/3429/ 明文「Goldsmith, Andrea Jo; Vaidyanathan, P. P.」（Mohamed-Slim Alouini，1998） |
| James M. Bower（'Bower'） | 1 | 1997 | CaltechTHESIS https://thesis.caltech.edu/2131/ 明文「Bower, James M.」（Christopher Assad，1997） |
| Demetri Psaltis + Axel Scherer（'Psaltis, Scherer'，共同指导） | 2 | 1997 | CaltechTHESIS https://thesis.caltech.edu/110/ 明文「Psaltis, Demetri; Scherer, Axel」（Jean-Jacques P. Drolet，1997） |
| Axel Scherer + Amnon Yariv（'Scherer, Yariv'，共同指导） | 2 | 1996 | CaltechTHESIS https://thesis.caltech.edu/55/ 明文「Yariv, Amnon; Scherer, Axel」（Randal A. Salvatore，1996） |
| John C. Doyle + Richard M. Murray（'Doyle, Murray'，共同指导） | 2 | 1996 | CaltechTHESIS https://thesis.caltech.edu/54/ 明文「Doyle, John Comstock; Murray, Richard M.」（Jorge E. Tierno，1996） |
| Robert McEliece + Edward C. Posner + George Allan Zimmerman（'McEliece, Posner, Zimmerman'，共同指导） | 3 | 1995 | CaltechTHESIS https://thesis.caltech.edu/3869/ 明文「Posner, Edward C.; McEliece, Robert J.; Zimmerman, G. A.」（Michael J. Flanagan，1995） |
| Ronald W. P. Drever + Frederick J. Raab + Amnon Yariv（'Drever, Raab, Yariv'，共同指导） | 3 | 1995 | CaltechTHESIS https://thesis.caltech.edu/4180/ 明文「Drever, Ronald W. P.; Raab, Frederick J.; Yariv, Amnon」（Martin W. Regehr，1995） |
| John J. Hopfield（'Hopfield'） | 1 | 1993 | CaltechTHESIS https://thesis.caltech.edu/3269/ 明文「Hopfield, John J.」（Douglas A. Kerns，1993） |
| Geoffrey C. Fox + Edward C. Posner（'Fox, Posner'，共同指导） | 2 | 1991 | CaltechTHESIS https://thesis.caltech.edu/2858/ 明文「Fox, Geoffrey C.; Posner, Edward C.」（Kenneth Rose，1991） |

合计入边 100 条（phd 99 + ms 1），年份 1928–2026，导师 64 位，
学生 65 名，整组 59 组。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 7,155 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。本批学生此前均无另一导师边。
- 导师既有情况：17 位已有既有导师边与图内节点（Charles H. Wilts、
  Michelle Effros、Babak Hassibi、Pietro Perona、David B. Rutledge、
  Amnon Yariv、Richard M. Murray、Joel Wakeman Burdick、
  Demetri Psaltis、Axel Scherer、Edward C. Posner，以及按既有边名
  合并的 Gilbert D. McCann、Steven Low、John C. Doyle、
  Palghat P. Vaidyanathan、Robert McEliece、Yaser Said Abu-Mostafa，
  note 已标注）；5 位图内已有同名/全名节点、无既有导师边
  （Hyuck Choo 精确同名；Jakob Johannes van Zyl、Oskar Jon Painter、
  Andrea J. Goldsmith、George Allan Zimmerman 取图内名合并，
  note 已标注）；其余 42 位图内无同名记录（合并时新建），其中
  Michael R. Hoffmann 图内有较短同名节点 Michael Hoffmann
  （2022 器件论文），未合并、note 已标注。
- 图内同名核查（graph persons 19,419 人按姓名归一化精确匹配，另做
  名+姓变体扫描）：学生中 3 名有同名节点——Hardy Cross Martel
  （Langmuir 组，图内节点无论文记录，判定同一人，合并时可并入
  既有节点，note 已标注）；John Robinson Pierce（Maxstadt 组，
  expand39 导师节点，判定同一人，note 已标注）；Lun Li
  （'Doyle, Low' 组，Caltech 2007 控制/网络论文；图内节点为 2021
  数字/EDA 论文，方向不合，判定同名异人，合并须分节点，note 已
  标注 homonym split）。其余 62 名无同名节点（名+姓变体扫描仅
  Chih-Kai Ko 与图内 Chih-Hsiang Ko 名不同，非同一人）。
- 姓名规范化 1 处（note 标注表内原文）：表内 First Name
  'George Jay, Jr.' 记 George Jay Gleghorn Jr.。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节，与
  expand36–39 同规模）解析 818 行，表头 Year/First Name/Last Name/
  Thesis Type/Title/Institution/Doi/Option/Advisors 逐字核对；59 组
  65 行逐行核 Year/姓名/Thesis Type/Title/Institution/Advisors。
  余部对账：全表 818 行 = expand33–39 已取组 + Hajimiri 35 行 +
  Emami 12 行 + Unknown 39 行 + 空值 12 行 + 可续取 106 行
  （2 行组 6 组 + 1 行组 94 组，与 expand39 留置清单一致；学生级
  复核另有 Hajimiri 组 Edward Arthur Keehr 1 行与 Rebeiz 争议行
  未入既有边，均按留置口径排除在可续取之外）。
- 59 组各取最早一篇学生论文的 CaltechTHESIS 官方记录（经表内
  标题链接 resolver 解析）亲自 curl 打开，59/59 HTTP 200，
  Advisor/Advisors 字段逐字核对并引入 note；59 组表内姓氏与记录
  导师姓氏逐组一致，无消歧失败、无整组跳过。
- 写出 CSV 后独立复核：100/100 条 note 所引论文题在来源页原文
  （HTML 反转义后）逐字命中、100/100 条 note 所引 Advisor/Advisors
  字段在对应 CaltechTHESIS 记录页逐字命中、与既有边重叠 0、
  内部重复 0、Rebeiz 不在表内。抽检准确率自查：100/100 无误。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条（沿 expand38）**：Gabriel M. Rebeiz→Martel
  （1988），官方记载冲突（CaltechTHESIS/Alumni 记 Martel，UCSD
  官方新闻记 Rutledge 为 Ph.D. advisor），待裁定，勿自动补入。
- **Caltech EE Alumni 余部**：可续取余 41 行/41 组（均为 1 行组，
  按整表出现顺序）：'Posner, Vaidyanathan'、'Doyle, Martel'、'Martel, Psaltis'、'Martel, Sideris'、'Martel, Rutledge'、'Goodman, Martel'、'Martel, Nicolet'、'Caughey, Nicolet'、'Cuk, Middlebrook'、'Martel, Pierce'、Middlebrook、McGill、McCaldin、Seinfeld、'Caughey, Martel'、'Gould, Langmuir'、Braverman、'Humphrey, McCann'、Mullin、'Dow, Gould'、Dow、'Mullin, Wilts'、'Langmuir, Middlebrook'、MacMillan、Feynman、'Frankel, McCann'、'MacNeal, McCann'、Plesset、'McCann, Pickering, Wilts'、'Pickering, Sharp'、'Mackeown, Pickering'、'Lindvall, McCann'、'Neher, Pickering'、'Liepmann, Lindvall'、Neher、Smythe、'Hagelbarger, Mackeown, Pickering'、'Clark, Lindvall, Sorensen'、Knapp、'Lindvall, Mackeown'、Millikan。全取展开 71 边；姓氏→全名须
  逐组核官方页（CaltechTHESIS Advisor/Advisors 字段可用）后才可
  入边，消歧不了整组跳过并披露。余部 masters 2 行（Knapp 组
  Harold Leon Levinton 1937、Millikan 组 Francis William Maxstadt
  1925），后续取组时 relation_type 记 ms。
- 已大部入既有边、勿整组重取：Hajimiri 35 行（学生级仅
  Edward Arthur Keehr 2011 一行未入既有边）、Emami 12 行
  （续取前逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。

## Magpie 使用

未用 Magpie：取表顺序由 expand39 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名（含 Kim/Yue/Heath/Fox/Koch 消歧）逐组核
CaltechTHESIS 官方记录、逐行亲自核措辞已达标，事实逐页核、
模型线索不作证据，故无需 research 组找线索（实际模型/token：无）。
