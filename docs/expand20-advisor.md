# 扩批20 师承边（+108 边，未合并）

日期：2027-01-01。产出 `data/advisor_edges_expand20.csv`（108 边，列同
`advisor_edges_expand19.csv`），只写新文件与本说明，未改主表/graph/site，
未 build、未 commit/push。仓库并行改动（bios 线
`data/bios_expand20.csv`、`docs/expand20-bios.md`）未触碰。

口径：沿用 expand7–19——每条须公开整表明文（学位论文库导师页），
evidence_url 均亲自打开核措辞（curl 抓页逐条核对标题行、论文题、
姓名、年份），evidence_note 逐条引原文（整表标题 + 论文题 +
姓名 [年份]）；合著不作证据；争议/存疑不入（本批争议隐藏 0 条，
无条目因争议剔除）。Berkeley 导师页不区分共同指导，relation_type
一律记 phd（不主张唯一导师）。导师名按整表页名入：Charles A.
Desoer、Theodore Van Duzer、David G. Messerschmitt（三位此前在
全部批次中作导师均为 0 边）。页上原文照引未改：Messerschmitt
整表 Yuanqi Zhang 1998 条目题中「Delay Cognizant Video
Codding」、Desoer 整表 Sumasu Yamada 1974 条目题中
「Existence of  Oscillations」双空格。

取表说明：自 expand19「留后续」清单（Berkeley EECS 学位论文
Faculty 索引 216 张中已定位、此前未整表入过、作导师 0 边的整表）
取三张 EE 方向整表整表全入：Charles A. Desoer 42 条（电路与
系统/控制）、Theodore Van Duzer 36 条（超导电子/Josephson
器件）、David G. Messerschmitt 30 条（信号处理/通信），条目数
与 expand19 留置数字逐一相符，合计 108 条全入、无剔除。

## 来源整表

| 来源整表 | URL | 整表规模 | 入边 | 备注 |
|---|---|---|---|---|
| UC Berkeley EECS「Ph.D. Dissertations - Charles A. Desoer」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/desoer.html | 42 条（1960–1991） | 42 | expand19 留置表；此前 0 边；电路理论/非线性系统与控制，含 Stephen P. Boyd、Venkatachalam Anantharam、Felix F. Wu、Elijah Polak |
| UC Berkeley EECS「Ph.D. Dissertations - Theodore Van Duzer」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/vanduzer.html | 36 条（1957–2007） | 36 | expand19 留置表；此前 0 边；超导/Josephson 器件与 ADC，含 Howard C. Luong、Richard C. Ruby、Ilesanmi Adesida。slug 为 vanduzer（van-duzer 为 404，已核） |
| UC Berkeley EECS「Ph.D. Dissertations - David G. Messerschmitt」 | https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/messerschmitt.html | 30 条（1981–2001） | 30 | expand19 留置表；此前 0 边；DSP/通信/多媒体网络，含 Teresa H.-Y. Meng、Keshab K. Parhi、Shih-Fu Chang、Edward A. Lee |

合计整表 108 条、入边 108 条，全部 phd，年份 1957–2007，学位
机构均为 University of California, Berkeley。

避开已覆盖整表：expand5–19 已覆盖的 Berkeley 导师整表（索引
216 张中已有 77 张 slug 见于既有边 evidence_url，含 expand19
新入 trevisan/cheung/poolla/fateman/hodges/muller/lau）及
Michigan、Texas A&M AMSC、Pileggi、EPFL Enz、Steyaert、
刘深渊、HKUST ICDC、Caltech Hajimiri/Emami 等均未再用；本批
三张整表此前均未整表入过（desoer/vanduzer/messerschmitt 三个
slug 均不在已覆盖 77 张内，已脚本核）。

## 查重结果

- 与全部现有 `data/advisor_edges*.csv`（主表 + 各批次，不含本批
  文件，归一化后既有学生-导师对 5,004 个）按学生-导师对
  （归一化去标点/大小写/重音）去重：本批 108 边重复 0，内部
  重复 0。
- 本批内共同指导（同一学生此前已有另一导师边、同年，属共同
  指导另一半边）：3 名——Stephen P. Boyd（既有 Leon O.
  Chua，1985）、John R. Barry（既有 Edward A. Lee，1992）、
  Oscar E. Agazzi（既有 David A. Hodges，1982）。其余 105 名
  学生此前无任何既有导师边（归一化精确匹配）。
- 本批学生中 Edward A. Lee 此前已作导师入图（既有边导师侧），
  本批补其作学生一边（Messerschmitt，1986）；三位导师此前均无
  作学生的既有边。
- 图内同名核查（graph persons 按姓名归一化精确 + 名-姓宽松
  匹配）：Stephen P. Boyd、John R. Barry、Edward A. Lee、
  Oscar E. Agazzi 图内已有同名 stub 节点（paper_count 0），
  合并时并该节点、勿新建；Howard C. Luong 图内同名
  paper_count 36、Emerson S. Fang paper_count 2、Richard C.
  Ruby paper_count 7，方向与年代疑同一人，合并前复核勿凭姓名
  直并；三位导师图内无同名记录。名-姓宽松近名（勿直并）：
  Ming-Jeh Chen ~ Ming-Shuan Chen、Felix F. Wu ~ Felix
  T.-S. Wu（stub）、Chi-Tsong Chen ~ Chi Chen、Wei-Yi
  William Li ~ Wei Li、Yuan-Chi Chang ~ Yuan Chang、
  Wen-Lung Chen ~ Wen Chen、Horng-Dar Lin ~ Horng-Chih
  Lin、Ming-Kang Liu ~ Ming Liu、Edward A. Lee ~ Edward
  Lee 等。
- 其余学生图内无同名记录。Qingguo Liu、Hong Xiao、Zhong
  Deng、Ching-An Lin、Thomas M. Chen、Chung-Sheng Li 等
  常见名合并时仍按本批 Berkeley 学位记录处理、勿凭姓名并入
  他校同名者。

## 抽检说明

- 3 张整表逐页亲自打开（curl 抓页），标题行「Ph.D.
  Dissertations - <导师>」均已核；条目数、论文题、学生名、
  年份与 CSV 逐条对照转录（42+36+30=108 条）；每页另核
  「[年份]」出现次数与解析条目数一致、无未解析条目段落
  （解析在整表末尾导航段前干净停止）。
- 查重脚本对全部 `advisor_edges*.csv` 与 `data/graph.json`
  persons 做归一化匹配，结果如上。

## 查核未入 / 留后续批次（不凑数）

- **Berkeley 已定位未取整表**（expand19 留置清单余部，标题行与
  条目数已于 expand19 curl 核，此前作导师均为 0 边，留
  expand21 起按整表取）：John F. Canny 40 条、Richard M.
  Karp 39 条、Dan Klein 30 条、Elijah Polak 30 条（注：Polak
  本批已作 Desoer 学生入边，其导师整表仍未取）、Michael
  Stonebraker 30 条、David Wagner 29 条、Manuel Blum
  28 条、Nelson Morgan 28 条、Susan L. Graham 27 条、
  Carlo H. Séquin 26 条、Eugene Wong 21 条、Avideh Zakhor
  20 条、Charles K. (Ned) Birdsall 16 条、Jerome A.
  Feldman 15 条、Martin Wainwright 14 条、Ren Ng 9 条、
  Vern Paxson 8 条、Yi Ma 5 条、William M. Kahan 4 条、
  Elwyn R. Berlekamp 3 条。索引 216 张中尚有百余张未逐张核
  条目数，后续批次可继续自索引定位（注意 Elad Alon、
  Bernhard Boser、Clark Nguyen、Borivoje Nikolic、Rikky
  Muller 等索引内导师此前已有散边，整表取时须逐对查重）。
- **Roger Howe（Berkeley）**（expand10–19 留置）：Faculty
  索引 216 张中无 howe 整表页，仍未定位其整表，未单独收边；
  留后续整表确认。
- **Caltech EE Alumni 整表余部**（expand5/7 留置）：本轮未动，
  仍留后续专批。

## Magpie 使用

未用 Magpie：三张整表由 expand19 留置清单直接定位，逐页亲自
打开核措辞已达标，事实逐页核、模型线索不作证据，故无需
research 组找线索（实际模型/token：无）。
