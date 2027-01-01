# 扩批38 师承边（+100 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand38.csv`（100 边，列同
`advisor_edges_expand37.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。开工基线 HEAD 1e8f22c；并行批次文件
（bios_expand38 等）未触碰。

口径：沿用 expand7–37——每条须公开整表明文，evidence_url 亲自打开核
措辞（curl 抓页逐条核对表头、论文题、姓名、年份），evidence_note 逐条
引原文并标注导师全名核名依据；合著不作证据；争议/存疑不入（本批
争议隐藏 1 条，见下）。Caltech Alumni 表不区分共同指导，
relation_type 按 Thesis Type 记（本批 100 条均为 phd，不主张唯一
导师）；本批无共同指导组。

取表说明：按 expand37 留置清单顺序续取 Caltech EE Alumni 整表
Gould 11 + Posner 11 + McCann 11 + Effros 10 + Martel 10 + Low 8 +
Bridges 8 + Faraon 7 + Nicolet 7 + Marandi 6 + Sridhar 6 +
Grettenberg 6 = 101 行（整表实测行数与留置清单逐组一致）。其中
Martel 组 Gabriel M. Rebeiz（1988）1 条因导师记载冲突按争议隐藏
剔除（见下），入边恰 100，未顺延 Atwater 组。姓氏有歧义的
Gould/Low/Bridges/Martel 已逐组以论文题方向+在职年份唯一消歧
（见下表），无整组跳过。

争议隐藏 1 条：Gabriel M. Rebeiz（1988，「Monolithic Millimeter-Wave
Two-Dimensional Horn Imaging Arrays」）Alumni 表 Advisors 记
'Martel'，CaltechTHESIS 官方记录（https://thesis.caltech.edu/4464/）
Advisor 亦记 'Martel, Hardy Cross'、Rutledge 列 Committee Members；
但 UCSD Jacobs School 官方新闻明文 Dave Rutledge「was Rebeiz's
Ph.D. advisor at Caltech」。官方记载冲突，按争议/存疑不入，本边
留置待裁定（合并时勿自动补入）。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| Caltech EE「Alumni」表 Advisors='Gould' / 'Posner' / 'McCann' / 'Effros' / 'Martel' / 'Low' / 'Bridges' / 'Faraon' / 'Nicolet' / 'Marandi' / 'Sridhar' / 'Grettenberg' 十二整组 | https://ee.divisions.caltech.edu/people/graduate-students/alumni | 全表 818 行，本批十二组 101 行学生 | 100 | 列 Year/First Name/Last Name/Thesis Type/Title/Institution/Doi/Option/Advisors；101 行 Thesis Type 均为 phd、Institution 均为 California Institute of Technology；Rebeiz 1 行争议隐藏 |

| 导师（表内姓氏） | 入边 | 年份 | 全名核名依据（官方页，亲自打开核） |
|---|---|---|---|
| Roy W. Gould（Gould） | 11 | 1960–1995 | Caltech HR 官方页 https://hr.caltech.edu/news/roy-w-gould-19272022 明文「Roy W. Gould (1927–2022)」「Gould started as an assistant professor of electrical engineering」「Gould's research focused on plasma physics and thermonuclear fusion」「He became a professor emeritus in 1996」。**姓氏消歧**：11 篇论文题全为等离子体/电子束/tokamak 方向，与 Roy W. Gould 方向及 1955–1996 在职年份唯一吻合 |
| Edward C. Posner（Posner） | 11 | 1978–1993 | Caltech Library 官方页 https://feeds.library.caltech.edu/people/Posner-E-C/combined_committee.html 标题明文「Posner, Edward C.」。11 篇论文题为通信流量/排队/信息论/神经网络方向，与 Edward C. Posner（JPL/Caltech 通信与信息论）吻合，该时期 Caltech EE 无另一 Posner |
| Gilbert D. McCann（McCann） | 11 | 1950–1964 | Caltech 官方页 https://me100.caltech.edu/history/nastran.htm 明文「Gilbert D. McCann, who had studied electrical engineering at Caltech (BS, 1934, MS, 1935, and PhD, 1939)」「McCann started as an associate professor of electrical engineering in 1946」及 direct analog computer；EE 系史页（engenious.caltech.edu）补「In 1946, McCann left Westinghouse to join Caltech's EE faculty」。模拟计算机/功率电弧/早期计算方向与 1946 年起在职吻合 |
| Michelle Effros（Effros） | 10 | 2002–2026 | Caltech EE 官方页 https://www.ee.caltech.edu/people/effros 明文「Michelle Effros」「George Van Osdol Professor of Electrical Engineering; Vice Provost」「Assistant Professor, Caltech, 1994-2000」「research interests include information theory, data compression, and network communications」；网络信源编码方向与 1994 年起在职吻合 |
| Hardy Cross Martel（Martel） | 9（整组 10，Rebeiz 争议隐藏） | 1962–1974 | CaltechTHESIS 官方记录 https://thesis.caltech.edu/4464/ 明文「Advisor: Martel, Hardy Cross」（Electrical Engineering）；1982–83 Caltech Catalog 载 Hardy C. Martel 为 EE Executive Officer。**姓氏消歧**：谱估计/噪声/估计方向论文题与 Hardy Cross Martel 吻合，CaltechTHESIS 导师字段直接给出全名 |
| Steven Low（Low） | 8 | 2006–2022 | Caltech EAS 官方页 https://www.eas.caltech.edu/news/steven-low-receives-the-ieee-koji-kobayashi-computers-and-communications-award 明文「Steven Low, the Frank J. Gilloon Professor of Computing and Mathematical Sciences and Electrical Engineering」及「contributions to the theoretical foundation and practical implementation of Internet congestion control」。**姓氏消歧**：论文题由拥塞控制（2006–2007）转电力系统优化（2015–2022），与 Steven Low 在 Caltech 的方向轨迹唯一吻合 |
| William B. Bridges（Bridges） | 8 | 1982–2005 | Caltech EAS 官方页 https://www.eas.caltech.edu/news/caltech-mourns-the-death-of-william-bridges-19342024 明文「William B. Bridges, Carl F Braun Professor of Engineering, Emeritus」「In 1977, Bridges … joined the Caltech faculty as a professor of electrical engineering and applied physics」。**姓氏消歧**：激光/介质波导/电光调制器方向与 1977–2002 在职年份唯一吻合。图内已有 William B. Bridges 节点（学生边入既有导师节点，note 已标注） |
| Andrei Faraon（Faraon） | 7 | 2018–2022 | Caltech EAS 官方页 https://www.eas.caltech.edu/people/faraon 明文「Andrei Faraon」「William L. Valentine Professor of Applied Physics and Electrical Engineering」「Assistant Professor, 2012-18」「research interests are in solid state quantum optics and nano-photonics」；超表面/纳米光子方向与 2012 年起在职吻合 |
| Marc-Aurele Nicolet（Nicolet） | 7 | 1964–1996 | Caltech HR 官方页 https://hr.caltech.edu/news/marc-aurele-nicolet-19292022 明文「Marc-Aurele Nicolet, professor of electrical engineering and applied physics, emeritus」「His research focused on solid-state device technology and thin-film processes」；半导体/硅化物/离子注入方向与 1959–1998 在职年份吻合 |
| Alireza Marandi（Marandi） | 6 | 2023–2025 | Caltech 官方页 https://www.aphms.caltech.edu/people/amarandi 明文「Alireza Marandi」「Professor of Electrical Engineering and Applied Physics」「Assistant Professor, 2018-24」「research is focused on … Nonlinear Photonics」；非线性光子/参量振荡方向与 2018 年起在职吻合 |
| Rangasami Sridhar（Sridhar） | 6 | 1969–1970 | CaltechTHESIS 官方记录 https://thesis.caltech.edu/10457/ 明文「Advisor: Sridhar, Rangasami」（Electrical Engineering, 1969）；最优/随机控制方向论文题与年份吻合 |
| Thomas L. Grettenberg（Grettenberg） | 6 | 1967–1969 | CaltechTHESIS 官方记录 https://thesis.caltech.edu/9336/ 明文「Advisor: Grettenberg, Thomas L.」（Electrical Engineering, 1968）；反馈通信/编码方向论文题与年份吻合 |

合计入边 100 条，全部 phd，年份 1950–2026，导师 12 位，学生 100 名。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次 + slice 文件，
  不含本批文件，归一化后既有学生-导师对 6,955 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：重复既有边 0 条；本批内部重复
  0 条。12 位导师此前均无既有导师边；本批学生此前均无另一导师边。
- 图内同名核查（graph persons 19,116 人按姓名归一化精确匹配）：
  学生中 3 名有同名节点——Ian Galton（Posner 组，Caltech 1992
  delta-sigma 论文；图内节点 UC San Diego、delta-sigma/数字 PLL
  论文，方向吻合，判定同一人，合并时可并入既有节点，note 已
  标注）；Qiuyu Peng（Low 组，Caltech 2016 电力系统论文；图内
  节点为 2023–2026 mmWave/RF 收发论文，方向不合，判定同名异人，
  合并须分节点，note 已标注 homonym split）；Sung Joon Kim
  （Nicolet 组，Caltech 1988 硅化物论文；图内 Sungjoon Kim 节点
  为 2007 年 PLL 论文，方向与年代不合，判定同名异人，合并须分
  节点，note 已标注 homonym split）。其余 97 名无同名节点。
  导师中 William B. Bridges 图内已有节点；其余 11 位图内无同名
  记录（合并时新建）。
- 姓名规范化 1 处（note 标注表内原文）：表内 First Name
  'Jason Niles, Jr.' / Last Name 'Puckett' 记 Jason Niles Puckett Jr.。

## 抽检说明

- Caltech Alumni 表整表抓取（curl，HTTP 200，1,290,022 字节，与
  expand36/37 同规模）解析 818 行，表头 Year/First Name/Last Name/
  Thesis Type/Title/Institution/Doi/Option/Advisors 逐字核对；十二组
  101 行逐行核 Year/姓名/Thesis Type/Title/Institution/Advisors。
- 写出 CSV 后独立复核：100/100 条 note 所引论文题在来源页原文
  （HTML 反转义后）逐字命中、与既有边重叠 0、内部重复 0。
  抽检准确率自查：100/100 无误。
- 12 位导师核名页均亲自 curl 打开（HTTP 200）核原文措辞；Posner
  的 Caltech CMS PDF（tensorlab.cms.caltech.edu，http）curl 返回
  000，改用 Caltech Library feeds 官方页，未绕过。Rebeiz 争议
  另核 UCSD Jacobs School 官方新闻与 CaltechTHESIS 记录。

## 查核未入 / 留后续批次（不凑数）

- **争议留置 1 条**：Gabriel M. Rebeiz→Martel（1988），官方记载
  冲突（CaltechTHESIS/Alumni 记 Martel，UCSD 官方新闻记 Rutledge
  为 Ph.D. advisor），待裁定，勿自动补入。
- **Caltech EE Alumni 余部**：全表 818 行除 expand33 Cuk 组（9 行）、
  expand34 三组（116 行）、expand35 四组（109 行）、expand36 五组
  （104 行）、expand37 七组（95 行）与本批十二组（101 行）外余
  284 行、130 个 Advisors 取值（含 Unknown 与空值）。可按导师整组
  续取（行数 / 年份）：Atwater 5（2010–2025）、Abu-Mostafa 5
  （1991–2023）、'Humphrey, Wilts' 5（1967–1972，共同指导组）、
  Sorensen 5（1935–1952）、Mackeown 5（1933–1944，含 masters 1）、
  Vahala 4（2001–2018）、Weinreb 4（2009–2013）、Pierce 4
  （1975–1983）、'Field, Gould' 4（1956–1959，共同指导组）、
  Burdick 3、Murray 3、Ho 3、'McEliece, Posner' 3（共同指导组）、
  Humphrey 3 等；姓氏→全名须逐组核官方页后才可入边，共同指导组
  两边都入并标注。
- 已大部入既有边、勿整组重取：Hajimiri 35 行、Emami 12 行
  （expand35 实测学生大部已有同姓导师边，续取前逐对查重）。
- Advisors='Unknown' 39 行与空值 12 行不可入。余部 masters 共 14
  行，后续取组时 relation_type 记 ms。

## Magpie 使用

未用 Magpie：取表顺序由 expand37 留置清单直接给出，Caltech 整表为
既有来源续取，导师全名（含 Gould/Low/Bridges/Martel 消歧）逐组核
官方页、逐行亲自核措辞已达标，事实逐页核、模型线索不作证据，故
无需 research 组找线索（实际模型/token：无）。
