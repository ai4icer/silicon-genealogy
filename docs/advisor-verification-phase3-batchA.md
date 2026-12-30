# 三期批次 A 核查日志：数字 / VLSI 线扩边

日期：2026-12-30。存量基线：`data/advisor_edges.csv` 1,107 条（commit 65d2d9f）。
产出：`data/advisor_edges_phase3_batchA.csv`（195 条）、
`data/name_zh_phase3_batchA.csv`（9 条）、
`data/field_tags_phase3_batchA.csv`（198 人，field=digital 新标签）。
每条边均亲自打开公开页面核措辞；年份无原文留空（postdoc 一律留空）；
中文名无公开证据不填、不按拼音猜。只写本批四个文件，未合并主表、未推送、
未改 STATE/README。

## 各组入边（共 195）

| 课题组 | 新增 | 证据源 |
|---|---|---|
| Berkeley John Wawrzynek | 25（phd 21 + co-advised 4） | EECS faculty 页「Ph.D. Dissertations - John Wawrzynek」整表 1992–2026（姓名+年份）；共导据年份页/学位论文原文：Joshua Adkins 与 Prabal Dutta、Terry Esther Filiba 与 Daniel Werthimer（论文 co-chair/coadvisor 原文）、Gino T. Cheng 与 Alvin M. Despain、Thorsten H. von Eicken 与 David E. Culler。含 Krste Asanović 1998 本人边 |
| Berkeley Krste Asanović | 23（phd 6 + co-advised 17） | EECS faculty 页「Ph.D. Dissertations - Krste Asanović」整表 2013–2025；共导关系逐条对年份页 `[advisor: X and Y]` 原文（Nikolic/Bachrach/Patterson/Stoica/Kubiatowicz），单独指导 6 人（Karandikar、Genc、Dayeol Lee、Colin Schmidt、Eric Love、Yunsup Lee）年份页为 `[advisor: Krste Asanović]` 单名 |
| Berkeley Robert K. Brayton | 41（phd） | EECS faculty 页「Ph.D. Dissertations - Robert K. Brayton」整表 1969–2017，逻辑综合/EDA 线；1969 年 Mehdi B. Kermani 一条经学位记录页复核（Advisors: Robert K. Brayton）后入。共导检索 `[advisor: Robert K. Brayton and …]` 无命中，按单独指导入 |
| Stanford William J. Dally（CVA） | 30（phd 29 + co-advised 1） | Stanford CVA people 页：Faculty 栏「Professor William J. Dally」+ Recent Alumni 整表（姓名/Degree Year/论文题）2003–2019；Song Han 记 co-advised（见下） |
| Stanford Mark Horowitz | 1（co-advised） | Song Han 博士论文 Stanford Digital Repository 记录：Primary advisor 并列 Dally 与 Horowitz，签名页「Bill Dally, Primary Adviser / Mark Horowitz, Co-Adviser」。Horowitz 本人无公开 alumni 整表（VLSI Group people 页只有在读学生），其余学生未凑入 |
| UCLA Jason Cong（VAST） | 32（phd 29 + ms 2 + postdoc 1） | VAST Lab Alumni 整表（姓名·年份·PhD/MS/Postdoc）1998–2021 + 实验室主任页「Director of VAST Laboratory…has graduated 50 PhD students」组合证据，evidence_note 逐条写明。含 Sung Kyu Lim 2000、Lei He 1999、David Z. Pan 2000、Deming Chen 2005、Zhiru Zhang 2006 |
| Georgia Tech Sung Kyu Lim | 35（phd 23 + ms 8 + postdoc 4） | Lim 实验室 People 页整表：PhD Alumni (from Georgia Tech) 23 人（姓名+年份+论文题，Da Eun Shim 原文标注 co-advised with Azad Naeemi，记 co-advised）、MS Alumni 8 人、Postdoc 4 人（年份留空）。在读学生与 visiting 学生未入 |
| 清华 NICS-EFC（汪玉一脉） | 8 | 汪玉本人 co-advised 2（杨华中+谢源，2007，IT之家报道原文「博士阶段师从杨华中教授和谢源教授」）；单羿 phd 2014（腾讯新闻「2008年起在汪玉门下读博士…2014年博士毕业」）；夏立雪 co-advised 2（本人主页「导师：汪玉，罗嵘」，2018）；戴国浩 phd 2019（凤凰网「汪玉为其博士毕业论文指导老师」）；宁雪妃 co-advised 2（CCF「师从杨华中教授和汪玉教授」，2021）。无公开整表，逐人原文核 |

## 存量已有 / 未重复入

- 查重脚本归一化（去非字母数字、小写）比对 student+advisor：本批 195 条与存量
  1,107 条交集 0，批内重复 0。Berkeley Rabaey/Stojanovic、MIT Chandrakasan、
  Michigan Blaauw/Sylvester、Toronto Carusone、USC Mike Chen、UIUC Hanumolu
  存量整表未重查、未重复入；Asanović 共导学生中 Nikolic 一侧边存量已有，
  本批只补 Asanović 一侧。
- 中文名 Huazhong Yang 杨华中存量已有，未重复；field_tags 存量已有者未重复打标。

## 措辞核对要点 / 边界披露

- Berkeley faculty 页本身只列学生+年份，导师关系由页题「Ph.D. Dissertations -
  <导师>」确立，与存量 Gray/Meyer/Sanders/Pilawa 同口径；共导与单独指导的
  区分另查年份页 `[advisor: …]` 原文。
- VAST/CVA 两组为「实验室主任/Faculty 栏 + Alumni 整表」组合证据（同存量
  Carusone ISL、Mike Chen 口径），evidence_note 已逐条披露；VAST 表中
  Visiting Scholar（Chen Zhang）、姓名不全条目（Lorenzo, Postdoc）未入。
- 清华「首位博士生」说法冲突披露：单羿（2008 入学、2014 毕业）与夏立雪
  （2018 毕业）均有媒体称汪玉首位博士生，两说冲突；本批只入导师关系本身
  （各自有原文支持），不采信「首位」说法，日志在此标注。
- Song Han 本人简历/MIT 页只写 advised by Bill Dally，与学位论文记录
  （Dally Primary + Horowitz Co-Adviser）不冲突，属简略表述；按论文记录
  两边均记 co-advised。
- 2026 年 Berkeley 两条（Reais-Parsi、Josh Kang）为 EECS 官方学位论文
  名单已列条目，按存量 2026 年 Nikolic 条目同口径入。

## 查过无公开整表 / 未入及原因

- Stanford Horowitz（VLSI Group）：people 页只有在读学生，无 alumni 整表；
  除 Song Han 共导原文外未入。Olukotun：无 alumni 整表（Stanford Profiles
  只有在读 advisees，Mathematics Genealogy 仅 6 人且为二手汇编，不作证据），
  未入。Mitra（Robust Systems Group）：未找到 alumni 整表，未入。
- UCLA Ken Yang 组：people 页只有在读学生，无 alumni 名单，未入；
  Puneet Gupta/Lei He 组未找到带年份 alumni 整表，未展开。
- Georgia Tech Mukhopadhyay（GREEN Lab）/Raychowdhury/Shimeng Yu：
  未找到公开 alumni 整表（只有毕业生人数或单人新闻），不凑名单，未入。
- Berkeley Randy H. Katz：faculty 学位论文页存在，但学生以网络/存储/系统
  方向为主，不属本批数字/VLSI 范围，未入（留待系统线批次）。
  Jonathan Bachrach 无独立 faculty 学位论文页（学生多与 Asanović 共导，
  已在 Asanović 组以 co-advised 标注共导人，Bachrach 一侧边待后续批次）。
- 复旦数字组（曾璇 EDA 团队、童家榕、周电等）：查到团队/导师介绍页，
  未找到带导师字段的毕业生整表或学位论文导师字段公开源，未入。
- 东南大学数字组（单伟伟、张川 LEADS 等）：导师主页有「毕业生介绍」栏目
  但无公开名单内容，未找到整表，未入。
- 清华 NICS-EFC 团队页（已毕业研究生名单）为多导师混合名单、无逐人导师
  字段，未整表入；只入逐人有导师原文者 8 条（如上）。

## 中文名（9 条，均有公开证据）

Jason Cong 丛京生（新浪科技）、Song Han 韩松（澎湃新闻）、Yu Wang 汪玉
（清华电子系主页）、Yuan Xie 谢源（清华新闻网）、Yi Shan 单羿（腾讯新闻）、
Lixue Xia 夏立雪与 Rong Luo 罗嵘（夏立雪本人主页）、Guohao Dai 戴国浩
（凤凰网）、Xuefei Ning 宁雪妃（CCF）。其余本批人物未找到可确证公开
中文名证据，留空不猜。

## 查重

新边 195 条与存量 1,107 条交集 0、批内重复 0；name_zh 9 条与存量
385 条无重复；field_tags 198 人（本批新增人物，field=digital）与存量
field_tags.csv 无重复。只写本批四个文件，未改共享文件。
