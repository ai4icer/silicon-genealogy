# 三期批次 B（EDA 线）师承边核查日志

日期：2026-12-30。范围：EDA 课题组 alumni 整表扩边。EDA Family Tree 仅作线索，
每条边均回原始公开页（大学学位论文档案 / faculty alumni 页 / CV / 课题组页）亲自打开核措辞；
无原始页者不入边，只记本日志待补。

产出（未合并主表、未推送、未改 STATE/README）：

- `data/advisor_edges_phase3_batchB.csv`：285 条（phd 195 / co-advised 53 / ms 26 / postdoc 11）
- `data/name_zh_phase3_batchB.csv`：34 条
- `data/field_tags_phase3_batchB.csv`：262 条（field=eda）
- 本日志

## 与三期其他批次的边界（重要）

开工后发现三期 batchA 已落盘且与本批范围部分重叠：Brayton 41 条、Jason Cong 32 条、
Sung Kyu Lim 35 条已在 `advisor_edges_phase3_batchA.csv`。故本批查重范围除主表
`advisor_edges.csv`（1,107 条）外，扩到三期 A/C/D 三批边表、中文名表与 field_tags 表，
避免合并时重复。Brayton / Cong alumni 表 / Lim 整表本批入边 0（已在 batchA），
只补 batchA 未覆盖者（见下）。batchA 的 field 标签为 digital，本批对已在任一
field_tags 文件中的人物不重复打 eda 标签。

## 各组入边

| 组 | 导师边数 | 说明 |
|---|---|---|
| Berkeley Sangiovanni-Vincentelli | 85（+共导 Henzinger 1、Rabaey 1） | EECS 学位论文 by-faculty 整表 |
| UCLA Jason Cong（补充） | 25（+共导 Frank Chang 1） | alumni 表 32 条已在 batchA，本批补表外/空白条目 |
| Georgia Tech Sung Kyu Lim（补充） | 共导 Azad Naeemi 1 | Lim 整表 35 条已在 batchA，只补共导侧 |
| UT Austin David Z. Pan / UTDA | 72（+共导 Ray Chen 6、Gharpurey 2；Nan Sun 3 条存量已有） | UTDA people 页 PhD/MS/Postdoc alumni 整表 |
| Kahng（UCLA/UCSD） | 35 | Kahng CV 35 名 PhD 整表 |
| Michigan Igor L. Markov | 12（+共导 Bertacco 1） | Markov CV 12 名 PhD 整表 |
| 清华喻文健 | 31（+共导王泽毅 11、洪先龙 1） | 课题组已毕业学生整表 |
| Berkeley Brayton | 0 | 40 条已在 batchA（见下异常条） |
| UIUC EDA | 0 | 无公开整表（见下） |
| 复旦 EDA | 0 | 无整表且措辞非学位关系（见下） |

合计 285 条。degree_year 空白 64 条（Kahng 34、Markov 11、Cong 新闻条目 6、postdoc 11、
UTDA MS 2），均为原文未载年份，按纪律不填。degree_institution 无空白
（Kahng 34 条为合并写法，见边界披露）。

## 逐组核查与措辞

### Berkeley Sangiovanni-Vincentelli（87 条含共导侧）

证据页：EECS 学位论文按导师整表
`https://www2.eecs.berkeley.edu/Pubs/Dissertations/Faculty/sangiovanni-vicentelli.html`
（与逐年页同源，本批用 Faculty 页整表取 1982–2026 共 85 人，日志在此披露）。
共导 3 人记 co-advised 并补共导侧边：Arkadeb Ghosal（2008 年份页原文
`[advisor: Alberto L. Sangiovanni-Vincentelli and Thomas A. Henzinger]`，补 Henzinger 边）、
Yanmei Li（`[advisor: Jan M. Rabaey and Alberto L. Sangiovanni-Vincentelli]`，补 Rabaey 边）、
Alberto Puggelli（2014，共导 Elad Alon 边存量已有，本批补 Sangiovanni 侧）。
其个人 students 页另有 Nikunj Bajaj、John Finn、Mehdi Maasoumy、Kelvin Lwin、
Alessanda Nardi 5 人，学位类型/年份未明，未入，待补；该页 Postdocs 段多为
Visiting/Associate，未入 postdoc 边。拼写差异（students 页 Mireille E. Brouck、
Tammy T.-C. Wang）以学位论文页 Broucke / Huang 为准。

### Berkeley Brayton（0 条，已在 batchA）

本批独立核到同一整表 40 人（1989–2017），与 batchA 41 条重合，未重复入。
异常条披露：Mehdi B. Kermani [1969] 一条 batchA 已入；Brayton 1987 年才入 Berkeley，
该条年代/归属可疑，本批意见为争议即隐藏，建议合并时复核该条去留。

### UCLA Jason Cong / VAST Lab（补充 26 条含共导侧）

alumni 表可读条目 32 条已在 batchA（Zhiru Zhang 年份 batchA 取表内 2006；
VAST 新闻曾称其 PhD 2007 under Cong，年份冲突在此披露，本批不另入）。
该表抽取有大量空白条目（2007–2008、2013、2015、2022 年后等），本批逐个打开
individual alumni 页与 VAST 新闻页补齐：PhD 21 人（Yuze Chi 2021、Weikang Qiao 2022
共导 Frank Chang 并补其边、Young-kyu Choi 2019、Jason Lau 2024、Atefeh Sohrabizadeh 2024、
Licheng Guo 2022、(Cody) Hao Yu 2019、Muhuan Huang 2017、Karthik Gururaj 2013、
Bingjun Xiao 2015、Yu-Ting Chen 年份未载、Kenton Sze 2006、Yizhou Lin 2006、
Michael Gang Chen 2005、Yeanyow Hwang 1999、Eugene Ding 1995，及新闻「five latest PhDs
advised by Prof. Jason Cong」Suhail Basalama / Michael Lo / Neha Prakriya /
Stéphane Pouget / Wan-Hsuan Lin 年份未载）、MS 1 人（Zhenyuan Ruan 2019）、
postdoc 3 人（Linghao Song、Zhenman Fang、Kelly Tsota，均新闻页明载 former postdoc/
postdoctoral researcher under Cong，期间未载年份留空）。
边界披露：VAST alumni 表与部分 individual 页本身不写 advisor 措辞，证据为
「VAST Lab 由 Cong 主持（lab director 页）+ alumni 页学位/年份」组合，
evidence_note 逐条注明；Jason Lau、Zhenyuan Ruan 两条即属此类弱证据组合。
Young-kyu Choi alumni 页 Degree 字段作 Postdoc、Year graduated 2019，
新闻页载其 2019 年答辩后留 lab 做 postdoc，本批按 phd 2019 入并在 note 披露矛盾。
未入：Chen Zhang（Visiting Scholar）、Lorenzo（无姓）、Karl Marrett（student 页，
无毕业证据）、Brian Hill / Peng Zhang（无学位信息）、Mohammadali Ghodrat /
Mrunal Patel / Louis-Noel Pouchet（页面无可抽取文本），待补。

### Georgia Tech Sung Kyu Lim / GTCAD（补充 1 条）

整表 23 PhD + 8 MS + 2 postdoc 已在 batchA（batchA 证据为 USC SCCAD 页，
另多 Junsik Yoon、Junjong Lee 两名 postdoc）。本批以 GTCAD people 页核到
Da Eun Shim 2023 原文 co-advised with Prof. Azad Naeemi，batchA 只有 Lim 侧，
本批补 Naeemi 共导边 1 条。

### UT Austin David Z. Pan / UTDA（80 条含共导侧）

证据页 UTDA people 页 PhD Alumni 编号整表 1–50、Postdoc Alumni、MS Alumni；
Pan 为 UTDA 主持人据其主页（My Research Group: UT Design Automation Laboratory）。
PhD 50 人，其中 11 人页面标注 co-supervised（Ray Chen 6、Nan Sun 3、
Ranjit Gharpurey 2）：Pan 侧记 co-advised 并补共导侧边；Nan Sun 3 条共导侧边
存量已有，查重剔除（见查重节）。Postdoc alumni 11 人中 Hyunsu Chae、Keren Zhu、
Yibo Lin、Bei Yu 已有同导师 PhD 边，按 student+advisor 唯一惯例不重复入 postdoc，
新增 7 人，期间写 evidence_note、年份留空。MS alumni 18 人中 Yilin Zhang、
Duo Ding、Ashutosh Chakraborty 已有同导师 PhD 边不重复，新增 15 人
（Suhail Ahmed、Kiwoon Kim 年份未载留空）。2026 年 PhD 3 人页面已列 alumni，照入。
共导者「Ray Chen」按页面写法，未扩写全名。

### Kahng（35 条）

证据：Kahng CV（2024-08）「Ph.D. Advising (35 Ph.D. graduates, listed in
chronological order of graduation)」整表。CV 不载逐人年份与学位机构
（Kahng 1989–2000 在 UCLA、2001 起 UCSD），不得凭年代猜机构：34 条
degree_institution 记合并写法 `University of California, Los Angeles / San Diego`、
年份留空，evidence_note 逐条披露，合并时可再逐人拆分。
Igor L. Markov 一条有其本人 CV 原文「Ph. D. in Computer Science, UCLA, 2001.
Advisor: Prof. Andrew B. Kahng.」，按 UCLA 2001 精确入。

### Michigan Igor L. Markov（13 条含共导侧）

证据：Markov CV（2018-03-30）「Graduated twelve Ph.D. students」整表，年份未载留空
（Math Genealogy 等二手年份未用）。Steve Plaza 以其学位论文原文核实：
Stephen M. Plaza，Michigan PhD 2008，Doctoral Committee 中 Markov 与
Valeria M. Bertacco 同为 Co-Chair，两侧各记 co-advised 2008。
Kai-hui Chang 共导 Bertacco 仅搜索摘要线索、未打开原文，本批按 CV 记 phd，
共导待补。Dongjin Lee 拼写从 CV（他页作 Dong-Jin）。

### 清华喻文健（43 条含共导侧，中文名同步）

证据页：课题组「更多喻文健指导过的学生与访问学者」整表
（`https://numbda.cs.tsinghua.edu.cn/team/more_alumni.html`），
按毕业年份列博士/硕士，脚注「* 与王泽毅教授合作指导；+ 与洪先龙教授合作指导；
- 其他高校联培」。入博士 12、硕士 18、博士后 1（申山 2022.1–2024.7）；
带 * / + 者喻文健侧记 co-advised 并补王泽毅 11 条、洪先龙 1 条共导边。
未入：标「- 其他高校联培」者（卢美娟、张伯龙、章涛、庄昊、张青青、公维冰及
博士后王国强、文豪，学位机构不明）、学士、访问学者。
英文名拼音转写姓后置；宋明烨、曾姗、巩方、严昌浩、喻文健、王泽毅、洪先龙
经期刊论文作者行核对（Song Mingye / Zeng Shan / Gong Fang / Yan Changhao /
Yu Wenjian / Wang Zeyi / Hong Xianlong）。严昌浩即复旦 EDA 团队成员，
本边为其清华博士共导关系。

## 查过无整表 / 未入

- UIUC EDA：Deming Chen 无公开 alumni 整表（查 Illinois bio、ADSC people 页，
  仅单点学生自述，未成表不凑）；Martin D. F. Wong 毕业 50+ PhD 无名单整表；
  Rob Rutenbar（CMU/UIUC/Pitt）无学生名单整表。本批入边 0。
- Michigan 其他：Dennis Sylvester 属低功耗电路非 EDA 主线，未展开；
  Valeria Bertacco / Karem Sakallah / Scott Mahlke 未查到整表
  （Bertacco 仅随 Plaza 共导补 1 边）。
- Georgia Tech 其他（Yiran Chen 在 Duke、Shimeng Yu 器件、Raychowdhury 电路）：
  无 EDA alumni 整表，未入。
- UT Austin 其他 EDA 组：未查到整表，本批只有 Pan/UTDA。
- 清华其他 EDA 导师（蔡懿慈、喻文健外之周强、姚海龙等）：未查到毕业生整表，未入；
  喻文健组有整表已入（见上）。
- 复旦曾璇组：复旦新闻原文载「曾璇师承唐璞山」「受业于曾璇的杨帆和陶俊」，
  师承/受业非学位关系措辞，学位类型与年份未明，且无 alumni 整表；
  按证据纪律不入边，记待补（曾璇/杨帆/陶俊/唐璞山中文名亦未入表，
  避免无边孤儿名）。严昌浩、朱可人等导师未明者不入。

## 中文名（34 条新增）

全部来自清华喻文健组整表原文中文名：导师 3（喻文健、王泽毅、洪先龙）+
博士 12 + 硕士 18 + 博士后 1。evidence_url 为课题组页，note 注明拼音转写与
论文核对者。Jason Cong 中文名丛京生已在 batchA，本批不重复；
David Z. Pan、Bei Yu、Yibo Lin、Meng Li、Guojie Luo、Deming Chen、Lei He 等
未找到打开原文核实的中文名证据，按纪律不猜汉字，未入。

## 查重脚本结果

归一化（去非字母数字、小写）比对 student+advisor：候选 288 条，
与主表 1,107 条 + 三期 A/C/D 边表比对后剔除 3 条（Wei Shi / Miguel Francisco
Gandara / Sungjin Hong 对 Nan Sun 的共导边，存量已有），入表 285 条，批内重复 0。
name_zh 候选 34 条与主表 385 条 + 三期 A/C/D 中文名表比对，剔除 0。
field_tags：本批人物 275 名中 13 名已在主表或三期 A/C/D field_tags 中
（如 Jan M. Rabaey、Mau-Chung Frank Chang 等已有其他标签），不重复打，
新增 eda 标签 262 条。
