# Scholar 批次C — 遗留再试（闵昊余13 / 邓伟学生 / 刘深渊暂缓17）

日期：2026-12-30。只写批次文件，未改主表/graph/site，未 commit/push。
基线：主表 `advisor_edges.csv` 2,889 边；Hao Min 为导师 7 边（Shujiang Ji 已合并，
含 Ji->Na Yan 共导边）；Wei Deng 为导师 0 边；Shen-Iuan Liu 为导师 165 边。

产出：`data/advisor_edges_scholar_batchC.csv` 2 边（附带线索 1 人，见下）、
`data/bios_scholar_batchC.csv` 1 条、`data/name_zh_scholar_batchC.csv` 只有表头、
`data/field_tags_scholar_batchC.csv` 2 条（rf、rfic）。

## 检索方式与限流（如实记录）

- Google Scholar 直查 **0 次**：先以 `site:scholar.google.com/citations "Hao Min" Fudan`
  与 `"Hao Min" Google Scholar Fudan RFID citations profile` 定位作者页，均无 Scholar
  作者页命中（只有 Bohrium/exaly/Rankless/ORCID 等镜像画像）；本环境只能打开检索返回的
  链接、不构造 Scholar 检索 URL 抓取，故未对 Scholar 发起查询，也未遇验证码/429。
  Scholar 口径的线索改由普通搜索的作者画像/论文列表等价获取（合著只作线索）。
- 普通搜索共 17 次（低频、逐组），打开公开页 2 个（RFICAE Tingting Shi 页、thurid
  publishedArticles/653324 页）。无验证码、无 429、无绕过。
- 纪律同前：合著/通讯作者/实验室归属/Student Member 不作师承证据；中文名、罗马名
  无公开证据不猜；学位类型/年份查无留空。

检索式清单（17）：
1. `site:rficae.fudan.edu.cn "supervised by Prof. Min Hao"`
2. `"supervised by Hao Min" Fudan PhD student microelectronics`（命中 Hao-Min Chen 他人）
3. `清华 邓伟 集成电路 ISSCC 2025 2026 博士生 第一作者 振荡器`
4. `"导师：邓伟" 清华 集成电路 学位论文 博士`（命中邓伟侨/摄影家邓伟等他人）
5. `"闵昊教授" 致谢 博士论文 复旦 微电子 导师 学生`
6. `"感谢闵昊" 复旦 博士 硕士 学位论文`（无有效命中）
7. `"Angxiao Yan" OR "Hongzhuo Liu" OR "Yumeng Yang" Tsinghua advisor "Wei Deng" PhD`
8. `何立安 OR 楊建銘 OR 陳忠偉 OR 陳偉弘 OR 黃以舜 台大 論文 劉深淵 電機`
9. `site:scholar.google.com/citations "Hao Min" Fudan University microelectronics`（无结果）
10. `臺灣博碩士論文 康智凱 張仲銘 許峻銘 魏智汎 指導教授 劉深淵 研究生外文`
11. `臺灣博碩士論文 張志田 楊祝原 黃盟珠 魏毅光 指導教授 劉深淵 研究生外文`
12. `臺灣博碩士論文 張坤智 黃鼎傑 魏大鈞 林志馮 指導教授 劉深淵 研究生外文`
13. `"張志田" "微功率能帶參考電壓" 台灣大學 碩士論文 英文`
14. `site:thurid.lib.tsinghua.edu.cn 邓伟 集成电路 指导学位论文`
15. `"Yizhuo Wang" Fudan PhD supervised advisor Min Hao Yan Na dissertation`
16. `杨宇蒙 清华 博士 导师 邓伟 集成电路 毕业`
17. `"Hao Min" Google Scholar Fudan RFID citations profile`

## 一、闵昊余 13 候选：新增 0 边，仍暂缓 13

13 人：Haoyu Jiang、Yuxiao Zhao、Jing Feng、Taotao Wu、Shaoting Guan、Yu Lu、
Wentao Liu、Zihan Wu、Yizhuo Wang、Xianhong Xiu、Meng Liu、Hanyang Wang、
Kuanfeng Tang（Shujiang Ji 已入主表，不在本批）。

逐人判定（本批新证据面）：
- 检索式 1 是最强判别面：RFICAE 全站 `"supervised by Prof. Min Hao"` 只命中 2 页——
  Ji Shujiang（已入边）与 Shi Tingting（附带线索，见下）。13 候选均无带导师明文的
  RFICAE 个人页。
- 检索式 5 命中卢磊博士论文题名页（指导教师：闵昊，2009；主表 Lei Lu co-advised
  已有，不重复）与博士后招收简章「导师：闵昊」（课题组介绍，非学生师承）；无 13 人命中。
- Yizhuo Wang（检索式 15）：只命中同名他人与合著记录（JSSC 2023/CICC 2024 作者链
  末位 Na Yan），无导师明文；其博士 2019-09–2024-06 已由上批 RFICAE 页确认，仍缺导师源。
- Hanyang Wang（检索式 17 附带命中）：Sensors 2025 温度传感器一作、闵昊通讯，
  作者贡献栏只有 Investigation/Data curation/Writing，无导师措辞，不入边。
- Taotao Wu / Yuxiao Zhao / Jing Feng（检索式 17 附带命中）：IEEE RFID 2025
  Best Paper Finalists 作者链含闵昊，仅合著，不入边。
- 其余 8 人（Haoyu Jiang、Shaoting Guan、Yu Lu、Wentao Liu、Zihan Wu、
  Xianhong Xiu、Meng Liu、Kuanfeng Tang）：本批分组检索无新增明文面，维持上批
  判定（只有合著/归属/Student 身份）。博/硕/co 均无据，不填。

### 附带入边 1 人 2 边（不在 13 候选内，expand2-batchC 遗留线索）

- **Tingting Shi -> Hao Min（co-advised）+ -> Na Yan（co-advised）**，Fudan
  University，年份空，L1/verified。RFICAE 成员页已打开核措辞
  （https://rficae.fudan.edu.cn/05/dd/c48264a722397/page.htm ）原文：
  "Tingting Shi, female, from Nanjing, Jiangsu Province. PhD student of Fudan
  University, class of 2014, supervised by Prof. Min Hao and Prof. Yan Na.
  During her Ph.D., she is mainly engaged in the research of 5G IoT RF
  front-end circuits." 沿 Ji 先例双边共导、年份留空。中文名无公开证据不猜
  （name_zh 0 条）；简介 1 条、标签 rf/rfic。查重：主表无 Tingting Shi 边/简介/
  中文名/标签，与主表零重叠。

## 二、清华邓伟学生：新增 0 边

- 一作学生线索（2021–2026 顶会顶刊，合著只作线索）：Yumeng Yang 杨宇蒙
  （ISSCC 2023、JSSC 2025 分频器）、Angxiao Yan（ISSCC 2025、JSSC 2026 FMCW PLL）、
  Hongzhuo Liu（JSSC 2025、CICC 2025 PLL）、Shiwei Zhang（JSSC 2025 振荡器）、
  Bufan Zhu（JSSC 2025 收发机）、Rui Ma / Juntao Lan（ISSCC 2026 振荡器）等；
  教师页（检索式 3/16）只载招生信息与论文列表，无毕业生名单。
- 导师明文面：检索式 4 无集成电路学院邓伟命中（邓伟侨、清华美院摄影家邓伟等他人）；
  检索式 14 thurid 指导学位论文列表只返回池保勇（scholar/dissertation/653324，
  本批打开其 publishedArticles 页核实为池组论文列表，与上批记录一致）、陈虹、陈宏伟，
  无邓伟指导列表；检索式 7/16 学生主页/简历无 advisor 措辞。清华 ISSCC 2023 新闻
  仍只称杨宇蒙为博士研究生、邓伟为通讯作者（通讯作者不作师承，吴奇修导师为池保勇
  已证，维持排除）。
- 结论：0 边。待 thurid/CNKI 收录邓伟指导学位论文、或学生本人主页写明导师再补；
  首批博士（约 2024–2025 毕业）学位论文导师字段仍未公开可查。

## 三、刘深渊硕士暂缓 17 人罗马名：新增 0 边，仍暂缓 17

17 人：何立安、楊建銘、陳忠偉、陳偉弘、黃以舜（2000-06）、康智凱、張仲銘、
許峻銘、魏智汎（1999/1998-06）、張志田、楊祝原、黃盟珠、魏毅光、張坤智、
黃鼎傑、魏大鈞、林志馮（1998–1996-06）。

- 分组检索（8/10/11/12）均未命中任一人的台大论文库英文题名页/研究生(外文)字段：
  命中均为同名他人（如康智凱为台大資工 2023/陽明免疫 2009/建築城鄉 2002 三位同名者，
  指導教授分别为陳銘憲/呂春敏/王鴻楷，均非劉深淵；何立安为體育學者）或 ECL 整表本身。
- 唯一新增线索：**張志田**硕士论文题名经他人论文参考文献确证为
  「互補式金氧半場效電晶體之微功率能帶參考電壓、參考時間與溫度感測器」
  （國立台灣大學電機工程學研究所碩士論文，民國八十七年六月=1998-06，与 ECL 表
  一致；NDLTD 索引页 https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?o=dnclcdr&s=id%3D%22106MHIT0312001%22.&searchmode=basic
  参考文献第 3 条）。但该页不载其英文名，检索式 13 亦未得英文题名页，罗马名拼写
  仍未确证，不音译猜测，继续暂缓。后续可凭此题名在 NDLTD/TDR 站内按题名抽核。
- 其余 16 人无新线索。17 人全部维持暂缓，硕士完成度维持 133/150。

## 校验

落盘后脚本断言：四文件表头与主表对应文件逐字一致；批内边无重复；与主表
`advisor_edges.csv`（2,889 边）按 (student, advisor) 零重叠；bios/field_tags
与主表去重（Tingting Shi 主表均无）；name_zh 只有表头。git status 仅新增本批
5 文件，主表未改，未 commit/push。结果见汇报。
