# 三期第三批 D 批：译名补查日志（phase3b 留空 66 人）

日期：2026-12-30。基线：公开仓 commit `a3213e9`，中文名 471 条（含译名 12 条）。
产出：`data/name_zh_phase3c_batchD.csv`（5 条）。未合并主表，未推送，未改其他文件。

## 方法与纪律

- 候选：`docs/name-zh-transliteration-phase3b-batchD.md` 留空 66 人，按 `data/advisor_edges.csv` 师承端点出现频次（student＋advisor 两列计数）与奠基地位挑人补查；频次仅用于排序。
- 只收中文教材译本 / 出版社书目 / 图书馆 OPAC / 大学中文新闻中已通行的译法；每条核到中文译名与英文原名对应关系并给 `evidence_url`。
- 绝不自创音译；AI 百科（Edgepedia 等）、AI 翻译页、机器翻译词典例句、报纸/企业新闻/论坛转载中的音译一律不收。
- `name_zh_type` 全部为 `transliteration`；与现有全部 `data/name_zh*.csv` 经脚本核对无重复。

## 结果总览

- 留空名单总数：66。
- 本批实际核查：45 人。
- 填上：5 人。
- 本批核查后仍留空：40 人。
- 本批未核查：21 人（不计入留空结论，待后续批次）。

## 填上名单（5）

| 英文名 | 中文译名 | 证据 |
|---|---|---|
| David A. Johns | 约翰斯 | 湖南大学图书馆 OPAC《模拟集成电路设计》著者「(加)[约翰斯]David A. Johns」机械工业出版社 2005.7 |
| Kofi A. A. Makinwa | 科菲·马金瓦 | 湖南大学图书馆 OPAC《智能传感器系统：新兴技术及其应用》机械工业出版社 2018，ISBN 978-7-111-59412-3 |
| William J. Dally | 威廉 J. 达利 | 湖南大学图书馆 OPAC《数字系统工程》科学出版社 2006.12；《数字设计：系统方法》OPAC 亦作「达利」 |
| Michiel Steyaert | 米歇尔·斯泰亚特 | 西南石油大学图书馆 OPAC《模拟电路设计：鲁棒性设计、Sigma-Delta 转换器、射频识别技术》机械工业出版社 2017，ISBN 978-7-111-57517-7 |
| Mark Lundstrom | 伦德斯特姆 | 当当图书页转录科学出版社书目《纳米晶体管：器件物理学，建模和仿真》2007，ISBN 9787030182425 |

备注与异文：

- Johns、Makinwa 为上一批「有线索但 OPAC 页抓取失败」两条，本批已打开 OPAC 页核对后填入。
- Dally 个别图书销售页作「威廉·J·戴（William J. Dally）」，与 OPAC 两书著录「达利」冲突；取 OPAC 通行著录，异文已写入 CSV `evidence_note`。
- Lundstrom 该书为英文影印版，译名见于中文书目著录而非译本扉页，证据为图书销售页转录出版社书目信息，已在 CSV 中如实标注，合并时请注意此条证据等级弱于其余 4 条 OPAC。

## 本批核查后仍留空（40）及原因

### 仅见清单外来源或异文冲突，不收（10）

- Alberto L. Sangiovanni-Vincentelli：企业中文新闻作「阿尔贝托·桑乔瓦尼·文森特利」，另有「圣乔瓦尼·温琴泰利」异文，来源不在清单内。
- Gabriel Rebeiz：报纸作「雷茨」、行业站作「加布里埃尔·雷贝兹」，异文冲突且来源不在清单内。
- Krste Asanović：「克里斯塔阿萨诺维奇」仅见论坛转载/媒体文章，大学与峰会报道保留英文名。
- Peter R. Kinget：同一转译新闻中「彼得·金格特 / 彼得·金吉特」两译并存且非大学中文新闻。
- Bernhard Boser：「伯恩哈德·博瑟」仅见 AI 史类博客。
- Pavan Kumar Hanumolu：报纸作「帕万·哈努莫卢」，未找到大学中文新闻或出版物著录。
- David Blaauw：报纸中文译文作「戴维·布劳」，来源不在清单内。
- Ali Hajimiri、Asad A. Abidi、Bram Nauta：仅 Edgepedia 等 AI 百科音译（阿里·哈吉米里 / 阿萨德·阿比迪 / 布拉姆·诺塔）。

### 未查到通行译名，中文页面普遍保留英文名（30）

John D. Cressler、Robert K. Brayton、Manos M. Tentzeris、Anthony Chan Carusone、Ali M. Niknejad、Seth R. Sanders、Elad Alon、Ian Galton、John Wawrzynek、Muhammad Ashraful Alam、Jesús A. del Alamo、Robert G. Meyer（Gray 等《模拟集成电路的分析与设计》中文著录仍用英文名）、Dushan Boroyevich、Vladimir Stojanovic、Gabor Temes、Edgar Sánchez-Sinencio、Klaas Bult、Rinaldo Castello、Bruce A. Wooley、Robert W. Brodersen、David J. Allstot、Lawrence E. Larson、Igor L. Markov（仅 AI 翻译报道音译）、Clark Nguyen（清华中文新闻只有「克拉克教授」，无姓氏译名）、Robert Bogdan Staszewski、Michael H. Perrott、Joy Laskar、Salvatore Levantino、Michael P. Flynn、John Long。

## 本批未核查（21）

Wim Dehaene、Dennis Sylvester、Rikky Muller、Jose Silva-Martinez、Eric A. M. Klumperink、Wouter Serdijn、Jan Craninckx、Piet Wambacq、Georges G. E. Gielen、Yves Rolain、Mark Ingels、Kristof Vaesen、Ali Sheikholeslami、Masoud Babaie、Ehsan Afshari、Andrea Leonardo Lacaita、Peter Asbeck、Ranjit Gharpurey、David D. Wentzloff、Amir Mortazawi、John Papapolymerou。

（上一批对其中部分人已有弱证据结论：Dehaene 仅 AI 翻译音译、Sylvester 仅机器翻译例句、Muller 仅「穆勒博士」指代、Craninckx/Wambacq/Gielen 中文机构页用英文名；后续补查应尊重这些结论、不重复弱证据。欧洲模拟电路人物可沿机械工业出版社「国际电气工程先进技术译丛 / 模拟电路设计」中译丛书主编与章作者著录继续查。）
