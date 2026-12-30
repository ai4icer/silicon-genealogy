# 扩批 D 日志 — 美国整表缺口（2026-12-30）

范围：UCSD Drew Hall、Cornell Alyssa Apsel、Michigan Michael Flynn、UIUC Hanumolu 余者、UCSD Gabriel Rebeiz 余者。
只写批次文件，未合并、未改主表、未 commit。与主表 `advisor_edges.csv` 及同名其他 batchD 边文件查重：零重叠。

## 产出

| 文件 | 行数（不含表头） |
|---|---|
| data/advisor_edges_expand_batchD.csv | 36 |
| data/bios_expand_batchD.csv | 35 |
| data/name_zh_expand_batchD.csv | 0（无公开中文名证据，不猜汉字） |
| data/field_tags_expand_batchD.csv | 41 |

边分布：Flynn 15、Hanumolu 11、Apsel 4（+Apsel 本人导师边 1）、Hall 2（+Hall 本人导师边 1）、Rebeiz 2。
relation_type：phd 23、ms 9、co-advised 4（与主表口径一致）。confidence 全 L1、status 全 verified。
年份留空 2 条（无据不编造）：Jorge Pernillo（仅知 2013-14 学年授学位）、Chunyang Zhai（JSSC bio 未标年份）。

## 各组结果

### Drew Hall（UCSD）+2，另补本人导师边 1
- 入边：Rui Tang（co-advised，eScholarship committee 页 Co-Chair 明文，2022）、Tyler Hack（组新闻 2026 答辩 + CWC 页 Advisor 明文）。
- 补边：Drew Hall → Shan X. Wang（co-advised，Stanford 2011；Hall CV 明文 Advisors: Shan X. Wang and Boris Murmann，主表此前只有 Murmann）。
- 查无：Hall 组无公开 alumni 整表；eScholarship 搜 Chair 只返回库内已知 Pochet/Sun。覆盖仍为子集。

### Alyssa Apsel（Cornell）+4，另补本人导师边 1
- 入边（eCommons Committee Chair 字段）：Emory T. Enroth MS 2018、Anthony Kopa PhD 2011、Mustansir Mukadam PhD 2012；Xiao-Yu Wang PhD 2012（论文致谢「my advisor Alyssa Apsel」明文，与批次 A 排除的合著者 Xiao Wang 为不同人，已在 note 标注）。
- 补边：Alyssa Apsel → Andreas Andreou（PhD，Johns Hopkins；Apsel CV 载 Advisor 且年份 2002，JHU 另一页称 2003，note 已注明、取 CV）。
- 补年份线索（不重复入边）：库内 Olalekan Afuye 年份空，eCommons 载 Date Issued 2022-08、Committee Chair Apsel；Rajeev Dokania 论文载 PhD 2011。合并时可回填。
- 排除：Robin Ying、Shimin Huang、Edward Szoka、Joseph Lakeman——Apsel 仅 committee member（Ying 导师为 Alyosha Molnar），不入。

### Michael P. Flynn（Michigan）+15
一手源：Flynn 组官网 Past Members 整表（33 人，不标学位）+ 组 News + Michigan ECE 答辩列表/校方新闻组合。组级归属入边者 note 均明写「Group-level attribution」（沿 UCD Zhu 先例）。
- 入边：Matthew R. Belz 2025、Seungheun Song 2025、Rundao Lu 2022、Boyi Zheng 2022、Justin Correll 2022（组 News commencement 明文）、John Bell 2020、Fred Buhler 2019（组 News 答辩 + ECE 新闻称 Flynn 为其 advisor）、Nicholas Collins 2017（答辩公告 Chair 明文，最硬）、Yong Lim 2017、Seungjong Lee 2022（ECE 答辩列表 + Past Members）、Hyungil Chae 2013（JSSC bio 学位 + Past Members）、Jorge Pernillo（CoE 授学位页 + Past Members，年份留空）、Chunyang Zhai（组 News 答辩完成，年份留空）、Hsiang-Wen Chen 2023（ORCID 自填记录 + Past Members，note 注明证据较弱）、Mohammad Mahdi Ghahramani 2015。
- 暂缓 2 条复查结论：Ghahramani 已入——依据 Past Members + Michigan ECE 答辩列表（2015-04-13）一手组合，docslib 转载论文前置页未用作证据（note 明写）。Jeffrey Alan Fredenburg 仍暂缓：只有 Past Members 名单与合著/专利，无任何学位一手证据，不入。
- 查无（Past Members 中未核到 Michigan PhD 学位证据，不入）：Aramis Alvarez、Peter Brown、Kyojin Choo、Zeke Dalisky、Batu Dayanik、Jaehun Jeong、Li Li、David Lin、Steven Mikes、Ben (Hyo Gyuem) Rhew、Yuguo Sheng 等。David T. Lin / Li Li 仅有 2011 DAC 校方新闻（graduate students + Prof. Flynn），无学位类型，不入。
- 库内 Flynn 学生 7 → 22（自述指导 26 博士，仍差约 4）。

### Pavan Kumar Hanumolu（UIUC）+11
UIUC IDEALS Director of Research/Adviser 字段明文。
- PhD：Da Wei（co-advised，与 Schutt-Aine 共同指导，2019）、Seong Joong Kim 2016。
- MS 9：Dong Joon Lee 2016、Makrand Bhagwat Mahalley 2016、Chetna Malhotra 2019、Yi Zhu 2019、Sergio Silva 2020、Ducheng Qian 2020、Jimmy Jieming Zhang 2022（co-advised，Rakesh Kumar + Hanumolu）、Ji Shi 2025、Shuozhen Liu 2025。
- 线索未核：Hanumolu 本人导师 Un-Ku Moon 仅见个人 genealogy 网页，非一手，不入、待核。

### Gabriel Rebeiz（UCSD）+2
- 入边：Omar El-Aassar PhD 2020（UCSD ECE 手册「his student」+ IEEE MTT bio 学位/年份）、Abdurrahman H. Aljuhani PhD 2020（eScholarship 学位论文 + IMS 2020 Advisor 明文）。
- 排除/暂缓：Bhaskara Rupakula（UCSD PhD 2019 有据，但无 advisor 明文，仅合著获奖——合著不入）；Ahmed Nafe（IMS Advisor 明文，但毕业学位/年份未核实到，暂缓）；Umut Kodak、Samet Zihir、Bon-Hyun Ku、Donghyup Shin 等仅见他人论文致谢的 TICS 组成员名单，无本人学位/Chair 明文，不入。
- 查无整表：eScholarship 多轮搜 Chair 只返回库内已有 32 人论文；自述约 130 PhD，库内 32 → 34，覆盖仍为小子集，余者需 ProQuest 元数据或组方整表再扩。

## 纪律执行
- 合著不入（Rupakula、Fredenburg）；转载不用（Ghahramani docslib 未用）；争议项未触及（Zhao Zhang→Yue、Edgar Garay/Sanghoon Lee 均不在本批）。
- 中文名：Xiao-Yu Wang、Da Wei、Ji Shi、Rundao Lu、Boyi Zheng 等均未找到公开中文名证据，name_zh 0 条，不猜汉字。
- 同名标注：Xiao-Yu Wang ≠ Xiao Wang（note+bio 明写）；Matthew R. Belz = 组 News 的 Matt Belz；Nicholas Collins = Nick Collins。
- bios 35 条只写主表缺失者（Apsel、Seong Joong Kim、Drew Hall 已有简介未重复）；field_tags 41 条已与主表去重。
