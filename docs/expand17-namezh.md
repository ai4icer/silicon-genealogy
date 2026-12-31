# Expand17 中文名/译名补一轮（2026-12-31）

## 口径

沿用 `docs/expand16-namezh.md`：对象须图内无中文名、不在任何 `data/name_zh*.csv` 批次、未在历批 `docs/expand*-namezh.md` 与 `docs/name-zh-*.md` 留空名单中。汉字须公开证据页实际打开核对，且机构/方向与图内身份对应才收；不猜、不自创；译名须有通行译名证据并标 `transliteration`；同名陷阱剔除。

开工时 HEAD `a968b14`（Expand16），图内中文名 927 条，全部批次已有唯一姓名 959 个；以「姓名出现在历批 namezh 文档正文中」作保守排除命中 1,582 人（宁可多排除）。

### 候选口径变化披露

expand16 的严格国内机构筛法（机构字段含大陆/港/台/澳高校或研究所线索）本轮复算只剩 7 人且均为误报（Deog-Kyoon Jeong、Chun-Huat Heng、Nam-Seog Kim、Sung-Yong Cho、Seheon Jang、Suhwan Kim、Kunhee Cho，多为韩国「国立大学」触发中文机构正则），严格口径已基本枯竭。本轮在**不放宽证据标准**前提下扩大候选来源为三路：

1. **合著聚类国内学者**：机构字段为空、简介为通用聚类文本，但合著者/论文署名显示属国内团队者（西电 Zhangming Zhu / Xiaohua Ma 聚类、澳门大学 Sai-Weng Sin / Chi-Hang Chan 聚类、南科大 Quan Pan 聚类）——此前筛法因机构字段为空而漏掉。
2. **论文署名国内机构者**：如宁波大学/西电、杭州万高等。
3. **港台澳及海外华人学者**：中文姓氏或台式连字名、资历较深，公开页可能有汉字著录线索者。

## 结果

核查 **32 人**，填上 **6 人**（均为 `native`），留空 **26 人**，译名 0 条。

### 填上（6）

| 姓名 | 汉字 | 证据 |
|---|---|---|
| Mingqiang Guo | 郭铭强 | 澳门大学学者库发明专利页发明人著录「李振升; 郭铭强; 马许愿; 冼世荣」，与 Sai-Weng Sin 合著 ADC 论文对应。https://repository.um.edu.mo/handle/10692/157506 |
| Tsung-Wei Huang | 黄琮蔚 | 电子工程专辑明载「黄琮蔚（Tsung-Wei Huang）」，UIUC PhD、曾任犹他大学 ECE、现威斯康星大学麦迪逊分校 ECE，EDA 方向对应。https://www.eet-china.com/mp/a96971.html |
| Bin Hou | 侯斌 | Chinese Physics B 2022, 31(2): 027301 作者双语著录「Bin Hou(侯斌)」，西电 GaN HEMT。https://cpb.iphy.ac.cn/en/article/pdf/preview/10.1088/1674-1056/ac1414.pdf |
| Mei Wu | 武玫 | 同上论文双语著录「Mei Wu(武玫)」，西电 GaN HEMT。同上 URL |
| Ling Yang | 杨凌 | 同上论文双语著录「Ling Yang(杨凌)」，西电 GaN HEMT。同上 URL |
| Qing Zhu | 朱青 | Chinese Physics B 2020, 29(4): 047304 期刊页双语著录「Qing Zhu (朱青)」，西电 GaN MIS-HEMT。https://iopscience.iop.org/article/10.1088/1674-1056/ab7809 |

### 留空（26）及原因

统一原因：公开页面仅英文著录，未找到可打开核对且机构/方向与图内身份对应的汉字著录页，按口径不猜。点名同名陷阱：

- **Siting Liu**：搜索命中上海科技大学教师页「刘思廷」，但图内 Siting Liu 是港中文 Bei Yu 组 EDA 布线方向（rip-up/reroute、timing prediction、congestion optimization），与上科大随机计算方向的刘思廷为同名不同人，剔除留空。本轮最重要同名陷阱。
- **Rui Ma**：汉字/同名命中为科技分析师、光子学、医学等他人。
- **Minglei Zhang**：同名命中为骨科/放射医学等他人；澳门大学存算一体作者本人仅英文著录。
- **Zheng Liu**：同名命中为材料/化学方向他人，非威斯康星射频毫米波助理教授本人汉字页。
- **Mingjie Liu**：同名命中为 RIKEN 水凝胶材料方向他人；图内为 UT Austin MAGICAL/NVIDIA EDA 研究者，无汉字页。
- **Po-Han Chen**：同名多人（斯坦福 CGRA、台大土木、癌症生物科技等），无法对应图内人。
- 其余留空（仅英文著录、无对应汉字页）：Libo Qian（宁波大学/西电能量采集，追加邮箱角度复查仍无汉字）、Chung-Kuan Cheng（UCSD EDA，台大校友页亦无汉字著录）、Jiaqi Gu（ASU 光子）、Qinwen Fan（TU Delft）、Zhong Tang（杭州万高/TU Delft 温度传感器）、Chupeng Yi（西电 GaN 射频）、Longjie Zhong（西电 MEMS 传感器接口）、Yuhua Liang（西电 ADC，追加邮箱复查无果）、Yanbo Zhang（西电/澳门 ADC）、Junwei Huang（澳门大学 DC-DC 博后）、Huajun Zhang（TU Delft Class-D）、Xiongshi Luo（南科大潘权团队，中文新闻版亦未找到汉字）、Liping Zhong（南科大→广东工业大学，仅英文/ORCID）、Yuke Shen（西电 Zoom ADC）、Yi-Chen Lu（NVIDIA EDA）、Chun-Huat Heng（NUS）、Sheng-Kai Su（台积电企业研究）、Wei-Chen Chen（斯坦福 RRAM）、Xuxu Cheng（南科大 PAM-4）、Yangyi Zhang（南科大 TIA）。

注：首轮 Libo Qian 搜索曾误带猜测汉字入查询词，后续已改用英文名+机构/方向查询，不以猜测汉字作证据；Libo Qian 最终留空，不受影响。

## 交付与边界

- 只写两个文件：`data/name_zh_expand17_batchA.csv`（列同 `name_zh.csv`）与本文件。
- 6 个填上姓名与全部 `data/name_zh*.csv` 批次查重零重叠（脚本验证，批次唯一姓名 959）。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，与 expand6–16 相同。
