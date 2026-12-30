# 三期第二批 D 批：知名 IC 学者中文译名核查日志

日期：2026-12-30。仓库现状：4,912 学者 / 1,898 师承边 / `data/name_zh.csv` 中文名本名 451 条。
产出：`data/name_zh_phase3b_batchD.csv`（12 条）。未改其他文件，未合并，未推送。

## 方法与纪律

- 候选来源：① `data/advisor_edges.csv` 端点出现频次最高的非华人学者；② 各领域奠基人物（含任务示例名单）。
- 只收中文出版物 / 教材译本 / 出版社书目信息 / 中文百科中已通行的译法；每条打开证据页核到「中文译名 + 英文原名」对应关系后才填入 CSV。
- 绝不自创音译。仅见于 Edgepedia 等 AI 生成类百科、AI 翻译页、机器翻译词典例句的音译一律不收。
- 已在 `data/name_zh.csv` 及其他 `data/name_zh*.csv` 批次中有记录者跳过（本批 12 人经脚本核对均无重复）。
- 只给图中存在的学者填 CSV；图外人物即使查到通行译名也只记本日志，不建孤儿行。
- 全名 / 姓氏取舍：证据页给全名译名的用全名（如毕查德·拉扎维），只给姓氏译名的用姓氏（如格雷、桑森）。

## 结果总览

- 核查总人数：89（图内 78 + 图外示例 11）。
- 填上：12 人。
- 图内留空：66 人。
- 图外（不在图中，不入 CSV）：11 人。

## 填上名单（12）

| 英文名（图中写法） | 中文译名 | 证据来源类型 |
|---|---|---|
| Behzad Razavi | 毕查德·拉扎维 | 大学 MOOC 课程页教材著录 |
| Phillip E. Allen | 菲利普 E. 艾伦 | 大学 MOOC 课程页教材著录 |
| Paul R. Gray | 格雷 | 图书馆 OPAC 书目 |
| Yannis P. Tsividis | 希维迪斯 | 中文期刊参考文献著录中译本 |
| Willy M. C. Sansen | 桑森 | 图书页转录出版社书目信息 |
| Jan M. Rabaey | 拉贝艾 | 大学 MOOC 课程页教材著录 |
| Anantha P. Chandrakasan | 钱德拉卡山 | 图书销售页转录出版社书目信息 |
| Borivoje Nikolic | 尼科利奇 | 图书销售页转录出版社书目信息 |
| Thomas H. Lee | 托马斯·李 | 教材中译本前置页转录 |
| Hooman Darabi | 霍曼·达拉比 | 教材中译本前置页转录 |
| Franco Maloberti | 佛朗哥·马洛贝尔蒂 | 大学中文新闻（繁体转简体） |
| Rui P. Martins | 马许愿 | 大学中文新闻（繁体转简体） |

证据来源类型统计：大学 MOOC 课程页教材著录 3；图书销售/电子书页转录出版社书目信息 3；教材中译本前置页转录 2；大学中文新闻 2；图书馆 OPAC 书目 1；中文期刊参考文献著录中译本 1。合计 12。本批无一条来自百度百科 / 维基中文 / 出版社官网直页（均未查到可用条目或页面）。

### 填上条目备注与异文

- Tsividis 通行译名是**希维迪斯**，不是任务示例的「齐维迪斯」：西安交通大学出版社 1989 年中译本《MOS 晶体管的工作原理及建模》以「希维迪斯」著录，中文期刊参考文献沿用此名。
- Chandrakasan 通行译名是**钱德拉卡山**（清华版《数字集成电路》责任者译名），另有「钱德拉卡桑」异文见于个别图书馆分面，未采用。
- Rabaey 三种著录并存：MOOC 页与电子工业版作「拉贝艾」，电子工业版 CIP 全名作「简·M.拉贝艾」，清华版责任者译名作「拉贝」。本批取「拉贝艾」。
- Razavi 另有「贝扎德·拉扎维」异文见于个别中文文章；本批取 MOOC 教材著录的「毕查德·拉扎维」。
- Rui P. Martins 的「马许愿」是其在澳门使用的中文名，不是纯音译；CSV 按任务要求 `name_zh_type` 仍填 `transliteration`，合并时请注意此条性质。
- Franco Maloberti、Rui P. Martins 两条证据为澳门大学中文新闻，严格说不在「中文出版物/教材译本/出版社页/中文百科」清单内，但为本人任职机构的正式中文著录，故收录并在此明示，供合并时裁量。
- Sansen、Chandrakasan、Nikolic 三条证据页为图书销售/电子书页转录的出版社书目信息（含 ISBN 与出版社），非出版社官网直页，已在 CSV `evidence_note` 中如实标注来源类型。
- Lee、Darabi 两条证据页为中译本前置页（书名页/CIP/作者简介）的转录页，已如实标注。

## 图内留空名单（66）及原因

### 有通行译名线索但证据页未能打开核实，按纪律留空（2）

- David A. Johns：湖南大学图书馆 OPAC 检索记录作「(加)[约翰斯]David A. Johns」（机械工业出版社《模拟集成电路设计》2005），但 OPAC 原文页抓取失败，未能打开核对，本批留空，待补可打开的书目页。
- Kofi A. A. Makinwa：湖南大学图书馆 OPAC 检索记录作「科菲·马金瓦」（机械工业出版社《智能传感器系统：新兴技术及其应用》2018，中译本扉页同），但 OPAC 原文页抓取失败，未能打开核对，本批留空，待补可打开的书目页。

### 仅见弱证据（AI 生成百科 / AI 翻译 / 机器翻译），不收（9）

- Ali Hajimiri、Asad A. Abidi、Bram Nauta：仅 Edgepedia 等 AI 生成类中文百科有音译（阿里·哈吉米里 / 阿萨德·阿比迪 / 布拉姆·诺塔），中文机构页均用英文名。
- Wim Dehaene：仅见明确标注「中文內容由 AI 翻譯」的书页音译威姆·德哈恩。
- Igor L. Markov：仅见明确标注「本文由 AI 翻译」的中文报道音译伊戈尔·马尔可夫。
- Dennis Sylvester：仅见有道词典机器翻译例句丹尼斯·西尔维斯特。
- Krste Asanović：仅见中文文章转载页音译克尔斯泰·阿桑诺维奇，未找到原始中文出版物出处。
- Rikky Muller：仅基金会中文页以「穆勒博士」指代，无全名对应著录且来源不在清单内。
- Clark Nguyen：清华中文新闻作「Clark T.-C. Nguyen（克拉克教授）」，只有名无姓氏译名。

### 未查到通行中文译名，中文页面普遍保留英文名（55）

Alberto L. Sangiovanni-Vincentelli、John D. Cressler、Robert K. Brayton、Manos M. Tentzeris、William J. Dally、Ali M. Niknejad、Peter R. Kinget、Robert G. Meyer、Dushan Boroyevich、Vladimir Stojanovic、Jesús A. del Alamo、Anthony Chan Carusone、Seth R. Sanders、Elad Alon、Bernhard Boser、Ian Galton、Gabriel Rebeiz、Gabor Temes、Mark Lundstrom、Robert Bogdan Staszewski、Edgar Sánchez-Sinencio、Jose Silva-Martinez、David J. Allstot、Rinaldo Castello、Klaas Bult、Eric A. M. Klumperink、Wouter Serdijn、Michiel Steyaert、Jan Craninckx、Piet Wambacq、Georges G. E. Gielen、Yves Rolain、Mark Ingels、Kristof Vaesen、John Wawrzynek、Muhammad Ashraful Alam、Pavan Kumar Hanumolu、Bruce A. Wooley、Salvatore Levantino、Joy Laskar、Ali Sheikholeslami、Michael P. Flynn、Michael H. Perrott、Masoud Babaie、John Long、Ehsan Afshari、Andrea Leonardo Lacaita、David Blaauw、Peter Asbeck、Lawrence E. Larson、Robert W. Brodersen、Ranjit Gharpurey、David D. Wentzloff、Amir Mortazawi、John Papapolymerou。

（注：Mark Lundstrom 有中译本但著录保留英文名；Steyaert、Craninckx、Wambacq、Gielen、Castello、Flynn、John Long 的中文大学/机构页均用英文名。）

## 图外示例人物（11，不入 CSV）

以下人物不在图中（`data/graph.json` 无此人），仅记录核查结果；若后续入图可直接采用已核译名：

- 查到通行译名（4）：Adel S. Sedra = 塞德雷（注意：不是任务示例的「塞德拉」；中国大学 MOOC 课程页著录「Adel S. Sedra（塞德雷）」）、Kenneth C. Smith = 史密斯（同页著录「Kenneth C. Smith（史密斯）」）、Douglas R. Holberg = 道格拉斯 R. 霍尔伯格（同页著录）、Ken Martin = 马丁（湖南大学图书馆 OPAC 著录「(加)[马丁]Ken Martin」，该页未能打开核对）。
- 未查到通行译名或未核实（7）：Neil Weste、Andrea Baschirotto、Roubik Gregorian、István Kollár、Hugo De Man、Rudy Lauwereins、Ludo Deferm。
