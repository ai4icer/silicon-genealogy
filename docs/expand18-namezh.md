# Expand18 中文名/译名补一轮（2026-12-31）

## 口径

沿用 `docs/expand17-namezh.md`：对象须图内无中文名、不在任何 `data/name_zh*.csv` 批次、未在历批 `docs/expand*-namezh.md` 与 `docs/name-zh-*.md` 留空名单中（本轮以「姓名出现在历批 namezh 文档正文中」作保守排除）。汉字须公开证据页实际打开核对，且机构/方向与图内身份对应才收；不猜、不自创；译名须有通行译名证据并标 `transliteration`；同名陷阱剔除并点名。

开工时 HEAD `9588bbd`，图内 15,736 人、中文名 933 条，全部批次已有唯一姓名 965 个。严格「机构字段含国内机构 + 中文姓氏」筛法本轮只剩 1 人（Yu-Li Hsueh，MediaTek Hsinchu，paper_count=1，未选入本轮），故沿 expand17 三路扩大候选（证据标准不放宽）：

1. **合著聚类国内学者**：机构字段为空但合著显示国内团队者（西湖大学 CenBRAIN Jie Yang / Mohamad Sawan 聚类、西电 Zhangming Zhu 聚类、西电 Xiaohua Ma GaN 聚类、南科大 Quan Pan 聚类、清华 Yan Wang 聚类、浙江大学 Zhiwei Xu / Chunyi Song 聚类、港中文 Tsung-Yi Ho / Bei Yu EDA 聚类）。
2. **论文署名国内机构者**：清华集成电路学院、中科院半导体所等。
3. **港台澳及海外华人学者**：东京科学大学、澳门大学→ETH Zurich、密歇根大学、UT Austin、Georgia Tech 等。

## 结果

核查 **32 人**，填上 **9 人**（均为 `native`），留空 **23 人**，译名 0 条。

### 填上（9）

| 姓名 | 汉字 | 证据 |
|---|---|---|
| Fengshi Tian | 田丰实 | 西湖大学 CenBRAIN 中文新闻页 CICC 2024 两篇论文中英文作者列并列著录，中文列「田丰实」位置对应英文列 F. Tian（与方潮铭、陈锦波、杨杰、Mohamad Sawan 同列）。https://cenbrain.westlake.edu.cn/info/1017/1296.htm |
| Jinbo Chen | 陈锦波 | 同页著录「陈锦波*、吴辉*、…、田丰实、邹文俊、杨杰、Mohamad Sawan」对应 J. Chen* 等，无线植入式神经接口。同上 URL |
| Chaoming Fang | 方潮铭 | 同页著录「方潮铭*、沈子扬、赵仕琪、王传庆、田丰实、杨杰、Mohamad Sawan」对应 C. Fang* 等，脉冲注意力/卷积处理器。同上 URL |
| Ziyang Shen | 沈子扬 | 同页同列著录「沈子扬」对应 Z. Shen。同上 URL |
| Qijun Lu | 卢启军 | Chinese Physics B 2018, 27(1): 017303 作者双语著录「Qijun Lu(卢启军), Zhangming Zhu(朱樟明)…」，西安电子科技大学微电子学院。https://cpb.iphy.ac.cn/en/article/pdf/preview/10.1088/1674-1056/27/1/017303.pdf |
| Lingjie Qin | 秦灵洁 | Chinese Physics B 2025, 34: 047103 期刊页双语著录「Ling-Jie Qin (秦灵洁)」，西电宽禁带半导体国家工程研究中心/微电子学院，GaN MIS-HEMT。https://iopscience.iop.org/article/10.1088/1674-1056/adb26d/meta |
| Can Gong | 龚灿 | Chinese Physics B 2023, 32(12): 127102 作者双语著录「Can Gong(龚灿)」，西安电子科技大学，InAlN/GaN HEMT。https://cpb.iphy.ac.cn/en/article/pdf/preview/10.1088/1674-1056/acd8a1.pdf |
| Yunlong He | 何云龙 | Chinese Physics B 2022, 31(6): 068501 作者双语著录「Yun-Long He(何云龙)」，西电微电子学院宽禁带半导体重点实验室，AlGaN/GaN HEMT。https://cpb.iphy.ac.cn/en/article/pdf/preview/10.1088/1674-1056/ac3739.pdf |
| Leibo Liu | 刘雷波 | 清华大学集成电路学院教师页中英文并列著录「刘雷波，清华大学集成电路学院长聘教授、博士生导师，IEEE Fellow」与「Dr. Leibo Liu is a tenured professor at the School of Integrated Circuits, Tsinghua University」同页对应。https://www.ime.tsinghua.edu.cn/info/1027/1562.htm |

### 留空（23）及原因

统一原因：公开页面仅英文著录，未找到可打开核对且机构/方向与图内身份对应的汉字著录页，按口径不猜。定向复查（中文机构页/中文新闻版）覆盖 Xing Huang、Shuangming Yu、Hongzhi Wu、Ruitao Wang、Xiaopeng Yu、Zhicheng Dong、Haolin Han、Chenxi Han，仍无汉字页。点名同名陷阱：

- **Xiaopeng Yu**：汉字/同名命中含复旦 NLP 方向他人；图内为浙江大学微纳电子/集成电路学院 RFIC 方向（yuxiaopeng@zju.edu.cn），浙大个人主页亦仅英文著录，剔除留空。
- **Zhicheng Dong**：同名命中为西南交通大学/西藏大学通信方向他人；图内为西电 2025 PhD、现助理研究员（PLL/CDR/频率基准），本人仅英文著录。
- **Xing Huang**：同名命中为生物传感/DNA 纳米机器方向他人；图内为西北工业大学计算机学院教授（微流控 biochip EDA，曾港中文/TUM/台湾清华博后），未找到对应汉字教师页。
- **Shaogang Wang**：同名命中为材料/医学方向他人；图内为浙江大学聚类作者，仅英文著录。
- **Yuqi Liu**：核能/生物/医学等多名同名；图内为 Georgia Tech Hua Wang 组，仅英文著录。
- **Weitao Wu**：同名命中为合金材料/中医方向他人；图内为南科大 Quan Pan 聚类，仅英文著录。
- **Ting Feng**：同名命中为光纤激光等方向他人；图内为西电 GaN 聚类，仅英文著录。
- **Chenxi Han**：同名命中为超级电容器材料合著他人；图内为西电高速有线通信方向，仅英文著录。
- **Qian Yu**：多名同名，无法对应图内西电 Bin Hou 组作者，仅英文著录。
- 其余留空（仅英文著录、无对应汉字页）：Haolin Han（西电高速有线）、Hongzhi Wu（南科大 2025 PhD、现博后，高速有线收发，中文新闻版亦未找到汉字）、Ruitao Wang（清华 2024 PhD，Ka 波段 PA）、Nayu Li（浙江大学聚类）、Huiyan Gao（浙江大学聚类）、Rongliang Fu（港中文 EDA 聚类）、Siyuan Liang（港中文博后）、Su Zheng（港中文）、Chenxin Liu（东京科学大学 Okada 实验室，毫米波/太赫兹）、Xiongjie Zhang（澳门大学 PhD 2025、现 ETH Zurich 博后，DC-DC）、Qirui Zhang（密歇根大学 Blaauw/Sylvester 组）、Zichen Fan（密歇根大学）、Sensen Li（UT Austin 助理教授）、Shuangming Yu（中科院半导体所，视觉芯片/DSP，Journal of Semiconductors 等仅英文著录）。

## 交付与边界

- 只写两个文件：`data/name_zh_expand18_batchA.csv`（列同 `name_zh.csv`）与本文件。
- 9 个填上姓名与全部 `data/name_zh*.csv` 批次查重零重叠（脚本验证，批次唯一姓名 965）；32 名候选与历批 namezh 文档正文零重叠、图内均无中文名。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，与 expand6–17 相同。
