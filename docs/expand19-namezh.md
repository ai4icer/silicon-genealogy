# Expand19 中文名/译名补一轮（2027-01-01）

## 口径

沿用 `docs/expand18-namezh.md`：对象须图内无中文名、不在任何 `data/name_zh*.csv` 批次、未在历批 `docs/expand*-namezh.md` 与 `docs/name-zh-*.md` 留空名单中（本轮以「姓名出现在历批 namezh 文档正文中」作保守排除）。汉字须公开证据页实际打开核对，且机构/方向与图内身份对应才收；不猜、不自创；译名须有通行译名证据并标 `transliteration`；同名陷阱剔除并点名。

开工时 HEAD `d3b331e`，图内 15,926 人、已有中文名 942 人，全部批次已有唯一姓名 974 个。严格「机构字段含国内机构」筛法本轮得 0 人：图内有机构字段者仅 786 人，且清华等国内机构无中文名者（如 Pingda Guan、Jian Zhang、Angxiao Yan 等 23 人）全部已在历批 namezh 文档正文中出现（即历批已核查留空），被保守排除规则挡掉。故沿 expand17/18 以合著聚类扩大候选（证据标准不放宽）：无中文名、不在批次、不在历批文档正文、姓氏为中文拼音、paper_count≥3、合著者中带中文名者权重占比 ≥0.5，得候选 193 人，按 paper_count 排序取前列核查 32 人，均为合著聚类国内/港澳团队（西电 GaN/ADC/功率器件、复旦、清华、澳门大学、山东大学、南方科技大学、宁波大学等聚类）。

## 结果

核查 **32 人**，填上 **4 人**（均为 `native`），留空 **28 人**，译名 0 条。

### 填上（4）

| 姓名 | 汉字 | 证据 |
|---|---|---|
| Yuxi Zhou | 周钰晰 | Chinese Physics B 2026, 35: 106103 期刊页双语著录「Yuxi Zhou (周钰晰)」，署名西电宽禁带半导体国家工程研究中心/微电子学院，与 Jiejie Zhu、Xiaohua Ma 同列，GaN-on-Si RF 开关方向。https://beta.iopscience.iop.org/article/10.1088/1674-1056/ae1f7d |
| Yandong Wang | 王彦东 | Chinese Physics B 2021, 30(4): 048503 期刊页双语著录「Yandong Wang (王彦东)」，署名西电微电子学院宽禁带半导体材料与器件教育部重点实验室，与 Baoxing Duan、Yintang Yang 同列，Si/SiC LDMOS 方向。https://iopscience.iop.org/article/10.1088/1674-1056/abcf45 |
| Fuchun Jia | 贾富春 | Chinese Physics B 2022, 31(2): 027301 作者双语著录「Fuchun Jia(贾富春)」，署名西电先进材料与纳米科技学院/微电子学院，与 Bin Hou、Hao Lu、Ling Yang、Xiaohua Ma、Yue Hao 同列，AlGaN/GaN HEMT 方向。https://cpb.iphy.ac.cn/en/article/pdf/preview/10.1088/1674-1056/ac1414.pdf |
| Huakang Xia | 夏桦康 | 发明专利 CN 108233766 B「一种复合能量采集电路」，专利权人宁波大学，发明人列「夏银水 王修登 施阁 叶益迭 钱利波 夏桦康」，共同发明人与图内宁波大学能量采集合著链（Yinshui Xia、Xiudeng Wang、Ge Shi、Yidie Ye、Libo Qian）完全对应；汉字作「夏桦康」，是「桦」不是「华」。https://patentimages.storage.googleapis.com/1b/c8/67/94e7a385ce5e06/CN108233766B.pdf |

### 留空（28）及原因

统一原因：公开页面仅英文著录，未找到可打开核对且机构/方向与图内身份对应的汉字著录页，按口径不猜。定向复查覆盖 Danzhu Lu、Liangbo Lei、Jincheng Zhang、Yuhang Zhang、Qingtian Zhang、Kaitian Yang（中文机构/学位论文向）、Longge Deng、Xinyi Wen（Chinese Physics B 双语著录向）、Qi Qin（中文向），仍无对应汉字页。点名同名陷阱：

- **Jincheng Zhang**：同名命中为西电 GaN 器件方向张进成（Jin-Cheng Zhang，Chinese Physics Letters 双语著录）等他人；图内为复旦任俊彦组 GaN PA/LNA，仅英文著录。切勿填「张进成」。
- **Qingtian Zhang**：同名命中为魔方选手张擎天、伍伦贡大学液态金属、宾州州立数学等他人；图内为清华唐建石组存算。切勿填「张擎天」。
- **Qi Qin**：同名命中为南京邮电大学秦琦（铁电忆阻器）、东京大学护理、ByteDance NLP 等他人；图内为清华唐建石组 RRAM。切勿填「秦琦」。
- **Ziyi Lin**：同名命中为港中文计算机视觉、九州大学软件工程等他人；图内为清华池保勇组 PAM-4/TFLN 驱动方向，仅英文著录。
- **Qiuyu Peng**：同名命中为 Caltech 网络方向、海南医学院脊柱外科他人；图内为清华池保勇组毫米波 PA。
- **Longsheng Wang**：同名命中为鲁东大学/中科院海岸带地质、太原理工光混沌、湘潭大学 MEMS 等他人；图内为西电朱樟明组 ADC/神经接口。
- **Dengfeng Wang**：同名命中为吉林大学汽车、河海大学土木、名古屋大学混凝土等他人；图内为山东大学孙亚男组存算。
- **Kaitian Yang**：同名命中为华南师范大学生命科学本科生、ZnO 葡萄糖传感等他人；图内为南方科技大学刘晓龙组振荡器/LO。
- **Yue Cao**：多名同名（武汉大学网络安全曹越、复旦计算机、中科院微电子所 3D DRAM、睡眠医学等）；图内为西电朱樟明组 ADC，无法对应汉字页。
- **Pengjie Wang**：同名命中为普林斯顿凝聚态物理方向他人；图内为复旦洪志良组。
- **Xintao Li**：同名命中为西安工程大学机电、厦门大学数学、Georgia Tech 等他人；图内为清华池保勇组。
- **Zekai Yang**：同名命中为联邦学习、UC Davis 计算机工程等他人；图内为西电赵潇腾组 CDR。
- **Xinyi Wen**：另有 Stanford CAVET 方向同名者须防串；图内为西电 GaN，Chinese Physics B 定向搜索未命中本人双语著录。
- **Fengen Yuan**：另有 Toronto Metropolitan 的 F. Yuan ADC 方向须防串；图内为澳门大学，仅英文著录。
- 其余留空（仅英文著录、无对应汉字页）：Liangbo Lei（复旦洪志良组）、Xianting Su（西电）、Haijun Shao（澳门大学唤醒接收机）、Yuhang Zhang（清华陈文华组 GaN Doherty）、Jianhang Yang（西电朱樟明组）、Jixuan Li（澳门大学 CNN 加速器，UM 学者库仅英文）、Qiyao Jiang（澳门大学振荡器）、Junyan Hao（西电/澳门大学 ADC）、Heyue Li（清华低温 CMOS）、Danzhu Lu（复旦博士 2023、现 Bright Power Semiconductor/ADI 上海，仅英文著录）、Longge Deng（西电 GaN 后转 HKUST，Chinese Physics B 定向搜索未命中）、Liukai Xu（山东大学孙亚男组）、Changxuan Han（毫米波 LNA）、Shuhao Fan（澳门大学 2024 PhD、现 Harvard 博后，MIT Rising Stars 页仅英文）。

## 交付与边界

- 只写两个文件：`data/name_zh_expand19_batchA.csv`（列同 `name_zh.csv`）与本文件。
- 4 个填上姓名与全部 `data/name_zh*.csv` 批次查重零重叠（脚本验证，批次唯一姓名 974）；32 名候选与历批 namezh 文档正文零重叠、图内均无中文名。
- 未改主表/graph/site，未 build，未 commit/push。
- 未用 Magpie：汉字须逐页打开公开证据页核实，模型线索不作证据，与 expand6–18 相同。
