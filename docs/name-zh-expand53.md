# Expand53 批次5：中文名/译名一轮

- 基线 HEAD：`f7b9164`
- 产出：`data/name_zh_expand53_batchA.csv`（列同 `name_zh_expand52_batchA.csv`：`name,name_zh,name_zh_type,evidence_url,evidence_note`）与本文档。未 commit/push/build，未改主表/图谱/站点。
- 结果：核查 15 人，确证填上 1 人（江文宁），留空 14 人。

## 口径（沿用 Expand52）

- 候选：图内无中文名、不在任何 `data/name_zh*.csv`、未出现在既往 `docs/name-zh*.md` 已核名单；姓氏在中文拼音姓氏集内；`paper_count >= 3`；按论文数降序 → 已有中文名合著者的合著边权重占比降序 → 姓名升序排序；本批续 `>=0.40` 占比档。
- 队列复算：基线处该档共 123 人，与 Expand52 文档披露的余量一致；本批取队首 15 人，核后该档余 108 人（123 − 15）。
- 检索：英文名 + 机构/合著者锚点、汉字变体定向检索；优先双语中文期刊作者著录、实验室/学院中文成员页与新闻、专利发明人、学位论文。
- 填入条件：有公开证据，且已实际打开证据页核对机构、研究方向、合著圈三者对应。不猜不自创；本名标 `native`、译名标 `transliteration`；AI 翻译页的音译不作证据；同名异人页面不作证据。

## 确证填上（1 人）

### Wenning Jiang → 江文宁（native）

- 身份锚点：澳门大学博士（2020），哈尔滨工业大学本科（2013）/硕士（2015），后任复旦大学芯片与系统前沿研究院助理教授；方向 pipelined-SAR / TI SAR ADC，合著圈 Yan Zhu（诸嫣）、Chi-Hang Chan（陳知行）、Rui P. Martins（马许愿）。
- 证据：澳门大学发明专利 CN 113746481 B《流水线逐次逼近模数转换器》（https://repository.um.edu.mo/bitstream/10692/150610/1/CN113746481B.pdf），已打开全文核对：专利权人为澳门大学，发明人著录「江文宁 诸嫣 陈知行 马许愿」，与图内论文的机构、ADC 方向、合著圈一一对应。

## 逐人核查记录（15 人）

| # | 姓名 | 论文数 | 中文名合著占比 | 身份锚点 | 结果 |
|---|---|---|---|---|---|
| 1 | Xiaoyu Sun | 5 | 0.423 | Arizona State / Georgia Tech，Shimeng Yu（余诗孟）组 RRAM 存算一体；合著 Hongwu Jiang、Shanshi Huang、Wantong Li | 留空：汉字变体定向检索无本人命中，公开页仅英文名 |
| 2 | Jinhai Lin | 4 | 0.889 | 澳门大学关键词检测/语音活动检测芯片，合著 Ka-Fai Un（阮家煇）、Pui-In Mak（麦沛然）、Rui P. Martins（马许愿）、Wei-Han Yu（于維翰） | 留空：澳门大学仓储记录与专利检索均无中文名著录 |
| 3 | Zijie Gao | 4 | 0.875 | 清华大学 Nan Sun（孙楠）组，noise-shaping SAR / 带通 ΔΣ ADC；清华电子系本科（2019）后在本校读博 | 留空：实验室成员页仅英文名，汉字变体无本人命中 |
| 4 | Tianyi Wang | 4 | 0.812 | 数字功率放大器 / THz 光谱仪，合著 Huizhen Jenny Qian（钱慧珍）、Xun Luo（罗讯）、Bingzheng Yang（杨秉正） | 留空：无本人中文名公开证据；检索命中的同名者为考古学、机器人方向异人，不作证据 |
| 5 | Dengke Xu | 4 | 0.800 | 时间交织 noise-shaping SAR ADC，合著 Liang Qi（祁亮）、Mingqiang Guo（郭铭强）、Sai-Weng Sin（冼世榮）、Guoxing Wang（王国兴），上海交大/澳门簇 | 留空：汉字变体定向检索无本人命中 |
| 6 | Shulin Zhao | 4 | 0.800 | 澳门大学 TI noise-shaping SAR ADC，合著 Mingqiang Guo、Sai-Weng Sin、Rui P. Martins；个别页面拼作「Shunlin Zhao」，拼写不一致未决 | 留空：两种拼写对应的汉字变体均无本人确证，不猜 |
| 7 | Shuo Tian | 4 | 0.750 | Class-F₂₃ VCO / 毫米波 LO 发生器，合著 Xiaolong Liu（刘小龙）、Yong Chen（陈勇）、Kaitian Yang | 留空：无本人中文名公开证据；同名命中为药理/化学方向异人 |
| 8 | Yujia Wang | 4 | 0.750 | 复旦大学专用集成电路与系统国家重点实验室，GaN/毫米波 PA 与关键词检测，合著 Junyan Ren（任俊彦）、Shunli Ma（马顺利）、Jincheng Zhang | 留空：机构已确认但公开页仅英文名，专利检索无本人中文名；同名命中为联邦学习/生物方向异人 |
| 9 | Wenning Jiang | 4 | 0.739 | 澳门大学博士，pipelined-SAR / TI SAR ADC，合著 Yan Zhu（诸嫣）、Chi-Hang Chan（陳知行）、Rui P. Martins（马许愿） | **填上：江文宁（native）**，证据见上节 |
| 10 | Mingchen Zhang | 4 | 0.698 | 西安电子科技大学宽禁带/GaN HEMT 组，合著 Xiaohua Ma（马晓华）、Yue Hao（郝跃）、Bowen Zhang（张博文）等 | 留空：中文期刊合著著录仍为英文名，汉字变体无本人确证 |
| 11 | Haibin Yang | 4 | 0.697 | 射频前端（混频器、双向 PA/LNA），合著 Bei Liu（刘贝）、Lisheng Chen（陈力生）、Qijun Lu（卢启军）、Zhangming Zhu（朱樟明），西电簇 | 留空：汉字变体与专利检索均无本人命中 |
| 12 | Chun-Xun Lin | 4 | 0.692 | UIUC ECE 博士（2020，EDA 并行编程方向），后任职 MathWorks；Taskflow/OpenTimer，合著 Tsung-Wei Huang（黄琮蔚）、Yibo Lin（林亦波）、Martin D. F. Wong（黃定發） | 留空：繁体汉字变体检索无本人命中，公开页仅英文名 |
| 13 | Congrui Li | 4 | 0.667 | 清华大学毫米波/太赫兹电路，合著 Lei Zhang（张雷）、Yan Wang（王燕）、Zhiping Yu（余志平） | 留空：导师页面著录仅英文名；同名命中为肿瘤/土木方向异人 |
| 14 | Shuai Yuan | 4 | 0.655 | 上海交通大学存算一体 / PIM-NoC，合著 Yanan Sun（孙亚男）、Guanghui He（贺光辉）、Weifeng He（何卫锋）、Zhenhua Zhu（朱振华） | 留空：导师页面仅著录英文缩写名；广为人知的同音中文名对应南京大学化学方向异人，明确不作证据 |
| 15 | Zecheng Zhou | 4 | 0.650 | pipelined-SAR ADC，合著 Dengquan Li（李登全）、Zhangming Zhu（朱樟明）、Ruixue Ding（丁瑞雪），西电簇 | 留空：汉字变体与专利检索均无本人命中 |

## Magpie 使用说明

未用 Magpie（token 0）。本轮汉字名必须逐页打开公开证据核对机构/方向/合著圈，模型给出的汉字猜测不构成证据，派活只会引入待逐条证伪的猜测，故由本代理直接检索核查。

## 自检

- 核查 15 = 填上 1 + 留空 14；CSV 数据行 1 行，与本文档确证节一致。
- 填上者的证据页已实际打开全文核对（机构、方向、合著圈对应），非仅凭检索摘要。
- 文档与 CSV 未写入任何个人邮箱；未列未核查者姓名作顺延提示。
- 仅新增 `data/name_zh_expand53_batchA.csv` 与 `docs/name-zh-expand53.md` 两个文件；未改主表/图谱/站点，未 build/commit/push。
