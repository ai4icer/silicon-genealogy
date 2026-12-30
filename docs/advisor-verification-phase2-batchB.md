# 芯谱二期第一批 批次B 核查日志（MIT 模拟 + Columbia Tsividis 一脉）

日期：2026-12-30。产出：`data/advisor_edges_phase2_batchB.csv`（103 边）、`data/name_zh_phase2_batchB.csv`（0 条，仅表头）。

## 口径

- 只收 PhD / co-advised；硕士、MEng 论文不入边。合著、同组、同机构不作导师证据。
- 整表优先：Tsividis 课题组 Ph.D. Alumni 页、MIT MTL 年报 Theses Awarded（Ph.D. 段，括号内为导师）、EECSG Ph.D. Theses 页；其余逐条开论文扉页/学位记录核 `Thesis Supervisor` / `First Advisor` 措辞。
- `field` 只填 analog/rf；Chandrakasan 整表按论文方向筛 analog/RF/混合信号，纯数字/安全/SRAM/体系结构/网络/软件不入本批次。
- 年份无确据留空（14 条）；MTL 年报只给学年范围时不以报告年份充学位年份。
- 争议即隐藏（见未入清单）。

## 入边分布（103 边）

| 导师 | 边数 | 说明 |
|---|---|---|
| Yannis P. Tsividis | 30 | alumni 整表 31 条减主库已有 Colin Weltin-Wu |
| Anantha P. Chandrakasan | 27 | EECSG 整表 analog/rf 筛选 23 + co-advised 4 |
| Hae-Seung Lee | 21 | MTL 整表 + 论文扉页（Sepke/Brooks/Bulzacchelli） |
| Charles G. Sodini | 13 | 含 Perrott co-advised |
| Michael H. Perrott | 5 | 论文扉页逐条 |
| Vladimir Stojanovic | 3 | MIT 时期（主库已有 Berkeley 时期 20 条，未重复） |
| Joel L. Dawson | 2 | Bohorquez co-advised + Khanna |
| Mitchell D. Trott | 1 | Perrott co-advised |
| James K. Roberge | 1 | Taylor W. Barton（CV 明写 Advisor） |

机构：MIT 73、Columbia University 26、National Technical University of Athens 4。field：analog 81、rf 22。relation：phd 84、co-advised 19。

## 名单

- Tsividis 学生（30）：Yu Chen、Ning Guo、Sharvil Patil、Christos Vezyrtzis、Maria Kurchuk、Ari Klein、Robert Schell、Atsushi Yoshizawa、Nebojsa Stanic(rf)、Shaorui Li、Glenn Cowan、Mehmet Ozgun、Sanjeev Ranganathan、George Palaskas、Nagendra Krishnapura、Dandan Li、Shanthi Pavan、Giorgos Efthivoulidis(NTUA)、Spyros Pipilos(NTUA,rf)、Kostis Vavelidis(NTUA)、Stamatis Bouras(NTUA)、Srinagesh Satyanarayana、Venu Gopinathan、Lih-Jiuan Pu、Ken Suyama、John Khoury、David Vallancourt、Mehran Bagheri、Mihai Banu、San-Chin Fang。alumni 页旧条目只给姓名缩写，全名由公开记录扩展，evidence_note 已注明；该页未逐条写学位机构，非 NTUA 条目按 Columbia University 记（NTUA 4 条被页面特别标注 `(N.T.U. Athens)`）。
- Tsividis 本人导师 Paul R. Gray（UC Berkeley 1976，论文页 `Advisors: Paul R. Gray`）已在批次A 入边，本批次不重复。
- Perrott 本人：co-advised 于 Charles G. Sodini + Mitchell D. Trott（1997 论文扉页 `Thesis Supervisors:`）。Perrott 学生（5）：Scott Edward Meninger、Matthew A. Z. Straayer、Chun-Ming Hsu、Belal Moheedin Helal、Matthew Jeremiah Park。
- Dawson（2）：Jose L. Bohorquez（与 Chandrakasan co-advised）、Tania Khanna。
- Sodini（13，含 Perrott）：Ivan Nausieda、Kailiang Chen(co)、David He、Eric Winokur、Bruno Do Valle、Grant Anderson、Joohyun Seo(co)、Sabino Pietrangelo(co)、Todd C. Sepke(co)、Lunal Khuon(rf)、Ching-Chun Wang、Iliana L. Fujimori。
- Hae-Seung Lee（21）：Albert Chin-Hoa Chow、Yue Jack Chu、Payam Lajevardi(co)、Albert Hsu Ting Chang(co，Boning 另一导师不在本批次范围未单列)、Sungwon Chung(rf)、Sushmit Goswami(rf)、Sunghyuk Lee、Mariana Markova、Hyun Ho Boo、Daniel Kumar、Do Yeon Yoon、Sabino Pietrangelo(co)、Joohyun Seo(co)、Xi Yang、Taehoon Jeong、Harneet Singh Khurana(co)、Ruicong Chen、Rishabh Mittal、Todd C. Sepke(co)、Lane Gearle Brooks(co，Wornell 未单列)、John Francis Bulzacchelli(co，Ketchen 未单列)。
- Chandrakasan（27）：Deniz Yildirim(rf)、Mohamed Radwan Abdelhamid(rf)、Sirma Orguc、Preetinder Garcha、Bonnie K. Y. Lam、Nachiket Desai、Phillip Nadeau、Gilad Yahalom、Arun Paidimarri(rf)、Dina El-Damak、Marcus Yip、Saurav Bandyopadhyay、Patrick P. Mercier、Joyce Kwong、Denis C. Daly(rf)、Yogesh K. Ramadass、Brian P. Ginsburg、Fred S. Lee(rf)、David D. Wentzloff(rf)、Nisha Checka(rf)、Seong Hwan Cho(rf)、Vadim Gutnik、Rajeevan Amirtharajah；co-advised：Jose L. Bohorquez、Payam Lajevardi、Kailiang Chen、Harneet Singh Khurana。
- Stojanovic MIT 时期（3）：Byungsub Kim、Sanquan Song、Zhipeng Li(rf，论文 2015)。
- Barton -> Roberge（1）。

## 主要来源

- Tsividis alumni 整表：https://www.tsividis.ee.columbia.edu/ph-d-alumni-1
- MTL Theses Awarded 整表：2009–2010、2010–2011、2014、2016、2017、2019、2020、2021、2023 年报（URL 逐条在 CSV）。
- EECSG Ph.D. Theses 整表：https://eecsg.mit.edu/theses/ （组主页明写 `led by Prof. Anantha Chandrakasan`：https://eecsg.mit.edu/about-us/ ；带 co-supervisor 标注或方向不符者未按单导师入）。
- 论文扉页：Perrott 及其学生、Bohorquez、Sepke、Khuon、Wang、Fujimori、Brooks、Bulzacchelli（URL 逐条在 CSV）。

## 未入原因

- Kinget：主库实测已有 27 边（任务口径 16 边），本批次新增 0。
- Colin Weltin-Wu -> Tsividis 主库已有，不重复；Stojanovic Berkeley 时期 20 人主库已有，不重复；Chandrakasan -> Brodersen 主库已有。
- 学位级别不符/争议：Kevin Ryu（MTL 名单与 ONE Lab alumni 页 `MEng 2005` 口径冲突，争议隐藏）；Jason Yang、Farinaz Edalat（学位级别未核实）；各 MEng/MS 论文（Gutnik 1996 MS、Crain、Shawn Kuo、Medina、Spaulding、Yunjie Ma 等、Khanna 2008 MEng、Yahalom 2012 MS、Boo 2009 MS）不入。
- 证据不足：Min Park、Fred Chen（未找到论文扉页 advisor 原文，合著/组名单不算）；Philip A. Godoy、Charlotte Lau、Kerwin Johnson（仅合著）；Paul (Xuanyuanliang) Huang -> Tsividis co-advised（方向为硬件加速器，非 analog/rf，且仅组 alumni 页片段，未打开核对）；Dimple Kochar、Eunseok Lee（2026 届、方向/口径待定）。
- 方向不符 analog/rf：Chandrakasan 整表中安全/密码学、SRAM/memory、视频编解码、体系结构、片上网络、软件、无线网络协议等（Vivienne Sze、Bhavya Daya、Yildiz Sinangil、Utsav Banerjee、Chiraag Juvekar 等）；Ranko Sredojevic -> Stojanovic（数值加速器/软硬件协同）；Rebecca Ho、Jaehwan Kim（器件/光子集成边界）；Georgios Angelopoulos、Michael Price、Rahul Rithe、Sungjae Ha（方向边界且导师组合/年份口径未定版）。
- 本人导师弱证据未入：Joel L. Dawson -> Thomas H. Lee（仅 `in the group of` 措辞）；Vladimir Stojanovic -> Mark A. Horowitz（仅弱来源 CV）；Charles G. Sodini、Hae-Seung Lee 本人导师未核实，不猜。
- Taylor W. Barton 与 Dawson 仅合著，其导师为 James K. Roberge，已按 CV 入边，未入 Dawson 边。Sungwon Chung 导师为 Hae-Seung Lee（MTL 整表），未按合著入 Dawson 边。
- Columbia Academic Commons 站内检索未返回 Tsividis 学生 `Thesis Advisors` 记录，Tsividis 边以课题组 alumni 整表为准；Ning Guo 另有学位记录 `Thesis advisor: Yannis P. Tsividis.` 佐证。
- EECSG alumni 页姓名星号无图例，未采信为 co-advised 依据；Sunghyuk Lee、Taehoon Jeong、Ruicong Chen、Rishabh Mittal 实际导师为 Hae-Seung Lee（MTL 整表），已按 Lee 入边，未入 Chandrakasan 边。

## 中文名

检索 Kailiang Chen、Shaorui Li、Ning Guo、Chun-Ming Hsu、Yu Chen、Dandan Li、Ruicong Chen、Zhipeng Li、Xi Yang 等，均未找到本人/机构页面中英对照汉字证据；不按拼音猜汉字，`name_zh_phase2_batchB.csv` 仅写表头（0 条）。

## 自检

- CSV 可解析，列名与任务一致（含新增 `field` 列）；103 行，内部无重复 student+advisor。
- 与主库 492 边、批次A 113 边、批次C 56 边、批次D 32 边均无重复（Tsividis->Gray 与批次A 重复，已剔除）。
- `field` 仅 analog/rf；年份为空或四位年份；每条有 evidence_url 且 evidence_note 引原文措辞。
- Kinget 新增 0；Colin Weltin-Wu 不重复。
