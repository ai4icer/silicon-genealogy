# 二期第二批 B 线核查日志：电源管理/功率集成师承扩边

日期：2026-12-30。存量基线：`data/advisor_edges.csv` 796 条。证据纪律：每条边均亲自打开公开页面核对措辞（alumni 整表、学位论文库 chair 记录、机构官方页）；`degree_year` 无证据留空；中文名有公开证据才填；争议即隐藏。本批领域标签统一 `field=power`（新标签，存量 0 条）。

## 产出计数

- `data/advisor_edges_phase2b_batchB.csv`：**130 条**（phd 86 / co-advised 31 / ms 11 / postdoc 2），全部 L1/verified。
- `data/name_zh_phase2b_batchB.csv`：**10 条**。
- `data/field_tags_phase2b_batchB.csv`：**136 人**（本批全部边端点去重，field=power）。

## 覆盖课题组与各组入边

| 课题组 | 入边 | 整表？ | 证据源 |
| --- | ---: | --- | --- |
| UC Berkeley Seth R. Sanders | 30（本人 26 + 共同导师 4） | 是 | EECS 学位论文 faculty 整表 + 年份页共导标注 |
| UC Berkeley Robert Pilawa-Podgurski | 17 | 是 | EECS 学位论文 faculty 整表 |
| UT Dallas Hoi Lee（电源管理 IC） | 16 | 基本是 | 组页 Group Alumni 整表 + 研究生院博士学位表 |
| Michigan 电源组（Avestruz/Hiskens/Mathieu/Mi/Hofmann） | 9 | 部分 | ECE Alumni in Academia 表（Advisor 字段）+ Drexel 官方新闻 |
| Virginia Tech CPES Fred C. Lee 一脉 | 22 | 否，逐条 | VTechWorks 学位论文题名页 chair 记录 + CPES/VT 官方新闻 |
| Virginia Tech CPES Dushan Boroyevich | 21 | 否，逐条 | VTechWorks 题名页 + UIC 官方 profile |
| Virginia Tech CPES Qiang Li | 8 | 否，逐条 | VTechWorks 题名页 + CPES 新闻 |
| Georgia Tech（Divan/Saeedifard） | 2 | 否 | ECE 博士答辩公告（Chair, Advisor） |
| 浙江大学（徐德鸿/陈敏杰） | 2 | 否 | 浙大官方页（师从/合作导师措辞） |
| 电子科技大学（张波） | 1 | 否 | 成电新闻（导师指导措辞） |
| 东南大学（孙伟锋/刘斯扬） | 2 | 否 | 江苏省教育厅优博公示名单（导师列） |
| 西安电子科技大学 | 0 | — | 未找到公开学生名单/师从原文 |
| **合计** | **130** | | |

## 措辞核对要点

- **Berkeley Sanders**：faculty 页标题「Ph.D. Dissertations - Seth R. Sanders」共 26 条；其中 5 人在年份页标注 `[advisor: Seth R. Sanders and X]`，记 co-advised 并同步入共同导师边（Duncan Callaway、Alexandra von Meier ×2、Eric Brewer）；Hanh-Phuc Le 的共同导师 Elad Alon 边存量已有，本批只入 Sanders 边。拼写 Densie M. Wolf 照原文。
- **Berkeley Pilawa-Podgurski**：faculty 整表 17 条，无共同指导标注，全记 phd；2026 年 3 条年份照 faculty 页并在 note 注明。Pilawa 本人导师未核实，不入。
- **UT Dallas Hoi Lee**：组页 Group Alumni 整表 PhD 9 + MS 4（页面约 2017 年后未更新）；后续博士以研究生院 doctoral degrees awarded 表 Supervising Professor 列核对：Lin Cong（2020）、Chen Chen（2022，Chair/Co-Chair 两条 co-advised）。Qi Cheng 注「Continued Ph.D. program」，后续博士未核，只入 MS。访问学生 Junyoung Maeng 不入；组页 Current 名单已过时，未核学位者不入。
- **Michigan**：Alumni in Academia 表 Advisor 字段入 Avestruz 2、Hiskens 4、Mathieu 1；Fei Lu 由 Drexel 官方页「under the supervision of Professors Chris Mi and Heath Hofmann」入两条 co-advised（Hofmann 本人即 Sanders 1998 年学生，形成链）。Pinaki Mazumder → Soumitra R. Joy 电源属性未核实，不入。
- **VT CPES 无分导师 alumni 整表**：CPES Alumni 页仅 9 人 spotlight 且不标导师，不能单独作边证据；Fred Lee faculty 页只给总数（88 PhD + 94 Master's）无名单。故逐条以 VTechWorks 学位论文题名页 Chair/Chairman 记录为准入边，不凑名单。
  - Fred C. Lee 线：PhD 13（含清华 Pengju Kong，学位年未明示留空、note 注 2009 优博奖；Chunyang Zhao 2026 CPES 新闻）、Mohamed H. Ahmed 与 Zheqing Li 共导各 2 条、MS Wei Zhang、Yadong Lyu 共导 MS 2 条（note 注 MS）、Minfan Fu postdoc（2016–2018，年份留空 note 区间）、Dushan Boroyevich 本人博士（VT 新闻称 1985 年 under Lee's guidance，CPES bio 作 1986，年份冲突留空并 note）。
  - Boroyevich 线：PhD 8、共导 10（Ruxi Wang 依致谢 co-advisor 措辞入 Boroyevich + Fred Wang；Thacker/Ohn/Keyao Sun 题名页 Chair+Co-Chair；Sudip K. Mazumder 依 UIC 官方 profile joint supervision 入 Boroyevich + Ali H. Nayfeh，其「worked under the guidance of Fred C. Lee」不记共导）、MS 3（Xiangfei Ma 致谢称 Fred Wang 为 unofficial co-advisor，不入 co 边，只入 Boroyevich MS 并 note）。
  - Qiang Li 线：PhD 5（Ahmed Nabih 题名页仅 Qiang Chair，只入一条并 note）、MS 3；另 Ahmed/Yadong Lyu/Zheqing Li 共导边计入 Fred 线。
- **Georgia Tech 无 alumni 整表**：Gabriel Rincon-Mora 无公开名单、仓库记录中多为 committee member 不入；其本人导师仅见二手说法不入。Deepak Divan、Maryam Saeedifard 各 1 条官方答辩公告入边，年份为答辩年并 note（存量有答辩页先例）。Saeedifard bio 称已毕业 13 PhD + 4/5 MS 但无名单，其余未入。
- **中国四校**：浙大 Yenan Chen 陈烨楠师从徐德鸿（PhD 2018）+ Princeton postdoc 合作导师陈敏杰（2018–2021，年份留空）；何湘宁学生未找到师从原文未入。电子科大 Wanjun Chen 陈万军在导师张波指导下读博（毕业年无一手证据留空）；张波团队无公开名单。东南 Sheng Li 李胜依江苏省优博名单导师列入孙伟锋、刘斯扬两条 co-advised（学位年未明示留空）。西电来新泉/张玉明无学生名单或师从原文，本批 0 入。

## 中文名新增（10）

Yenan Chen 陈烨楠、Dehong Xu 徐德鸿、Minjie Chen 陈敏杰（浙大两页交叉确认）、Wanjun Chen 陈万军（成电新闻）、Sheng Li 李胜、Weifeng Sun 孙伟锋、Siyang Liu 刘斯扬（江苏优博名单，英文名为拼音对应）、Fred C. Lee 李泽元、Minfan Fu 傅旻帆（上科大 AEPCL 双语页）、Qiang Li 酈强（港大 Scholars Hub 名片，汉字照页面）。Bo Zhang 张波存量 `name_zh.csv` 已有，不重复入。其余华人学生无确证中文名证据，不猜、不入。

## 查重

- 130 条候选边与存量 `advisor_edges.csv` 及其他 phase2b 批次文件按 student+advisor 归一化比对：**重复 0 条**，批内重复 0 条。同名学生命中存量仅 Hanh-Phuc Le → Elad Alon（已按上文处理，未重复入）。
- 中文名 10 条与存量 `name_zh.csv` 及其他 phase2b 批次比对：重复 0 条。
- 标签 136 人中与存量 `field_tags.csv` 重叠 1 人：Bo Zhang（存量 rf，本批补 power）；其余 135 人存量无标签。标签文件只写本批 power 行，合并由协调者处理。

## 未入及原因

- **抓取失败未核措辞（3 条）**：Xuning Zhang（Boroyevich 线）、Bin Li、Junjie Feng（Qiang Li 线）的 VTechWorks PDF 抓取限速失败，未亲自核对题名页措辞，按纪律不入，待后续批次补核。
- **东南两条**：Siyang Liu → Weifeng Sun、Jing Zhu → Shengli Lu 仅见东南电子学院 2013 简报表格的搜索片段，PDF 原件抓取失败未能亲自打开核对；祝靖校友页只确认东南博士 2015、未标导师。两边不入，待原件可达时补核（祝靖/陆生礼中文名亦未入）。
- **无一手源**：Dongbin Hou（Fred Lee 线）仅二手转载显示 Chair，不入。
- **无整表/无名单**：CPES spotlight 9 人不标导师未单独入边；Rincon-Mora、Saeedifard 其余学生、张波团队、来新泉、何湘宁学生均无公开名单或师从原文，未入。
- **属性未核**：Michigan Pinaki Mazumder → Soumitra R. Joy 电源属性未核实，不入。
