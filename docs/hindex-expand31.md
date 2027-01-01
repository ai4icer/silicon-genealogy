# h-index expand31 (2027-01-01)

- 基线：HEAD d58f1a4，graph persons 17,963，图内已有 `h_index` 2,792 人，`data/hindex.csv` 主表 2,791 行。候选 **110 人**（尚无 h 者按 `weighted.score` 降序，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md` 留空表已尝试者（exact 名比对）；全图按此口径未尝试者共 752 人——Expand30 pool33 新增论文作者使队列回涨，取前 110 人；110 人全部有战力分，战力第 473–5,086 名，score 6.5–51.3，其中 Top1000 内 10 人）。结果：填上 **7 人**，留空 **103 人**，填充率 7/110≈6.4%（上轮 Expand30 为 5/110≈4.5%）。Top1000 内新增 **1 人**（Siying Zheng，战力第 665 名，h=9；候选 Top1000 内 10 人填上 1 人），Top1000 覆盖 433/1000 → 并入后 434/1000（43.3% → 43.4%）。输出 `data/hindex_expand31.csv`，列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 2027-01-01，按候选序排序。并入主表后覆盖 2,791+7=2,798 行。本轮未改主表、未 build/commit/push；并行批次的未提交改动未触碰。
- 来源分布：exaly 2、Bohrium 2、alphaXiv 1、Research.com 1、Scopus（ScienceDirect 档案）1（7 条 label 全部带 caution 口径标注）。

## 方法与口径警告

- 逐人公开源检索（4 批子代理分批 28/27/27/28、批内串行一次一查，资深/冲突个案补查或打开页面核对）：仅当机构、方向、论文量/代表作与图内锚点（论文标题/venue/年份）一致、且 h 数值在检索摘要或打开页面中可见时填值；同名存疑/合并/碎片记录留空；常见名无机构吻合证据默认留空。`source_url` 逐字抄检索结果完整 URL，不猜 URL。全程未出现 browser.search 429 或工具失败，未检索 0 人。未用 Magpie（数值须逐页核实，模型线索不作证据，token 0）。未批量调用 OpenAlex。
- **填充率偏低主因**：本轮候选绝大多数为 Expand30 pool33 新入图的器件方向作者（以西电 GaN/Ga2O3/金刚石/铁电/钙钛矿群为主，另有 Bordeaux IMS RF 等），身份多可由锚点论文确认，但公开源无本人作者级 h 数值（仅论文/ORCID/期刊 h）；少数可见 h 值为同名者（Jinfeng Zhang 纳米医学 h=49、Xiangyu Zeng 南大计算机 h=11、Bing Chen RRAM h=36 等）或碎片记录（François Rivet exaly 66–67 篇 vs 自称 160+ 篇），均留空不凑数。个别取舍：Jingjing Chang 61 为 Research.com 学科 D-Index 口径（385 篇总量）；Dazheng Chen 36 为 Scopus 口径（200 篇）；Ming Xiao 39 为 alphaXiv 聚合口径（95 篇/4,349 引）；Siying Zheng 与 Weichuan Xing 为 exaly 快照口径；Chengji Jin 与 Lezhi Wang 为 Bohrium 聚合口径。自检：7 行、无重复姓名、与既有 `hindex*.csv` 归一化零重叠、h 均为正整数（9–61）、URL/label 非空且 label 全带 caution、date 全为 2027-01-01、填上+留空与候选 110 一一对应无遗漏。
- **混合口径不可裸比**：Research.com 为学科 h，Scopus/exaly/alphaXiv/Bohrium 覆盖各异，均在 source_label 标注并带 caution，合并保留不裸比。

## 留空名单及原因（103 人）

下表为候选 110 人中已检索未填者全表（供下轮排除已尝试者）。

| name | reason |
|---|---|
| Xiaoxi Li | No h-index value visible in anchor-matched results; only Xidian/Ga2O3 paper and session-chair mentions found |
| Xiangdong Li | Anchor GaN-on-sapphire papers found but no h-index value; namesake imec author also present |
| Cizhe Fang | Anchor Xidian Ga2O3/ferroelectric papers found but no h-index profile value |
| Jiuren Zhou | Anchor AlScN ferroelectric papers found but no h-index profile value |
| Bochang Li | Only journal h-index shown, no author h-index value for anchor-matched profile |
| Jinfeng Zhang | Visible exaly h=49 profile is a nanomedicine namesake, not the diamond-device author; no anchor-matched h value |
| Kai Su | Anchor Xidian diamond MOSFET papers found but no h-index value; common name |
| Zeyang Ren | Anchor Xidian diamond MOSFET papers found but no h-index value visible |
| Shuzhen You | Anchor GaN-on-sapphire papers found but no h-index profile value |
| Zhanfei Han | Anchor p-GaN HEMT papers found but no h-index profile value |
| Chunxiao Yu | Anchor Ga2O3 diode papers found but no h-index value; other visible h belongs to a different author |
| Shuqi Huang | Anchor Ga2O3 photodetector papers found but no h-index profile value |
| Wenxin Sun | Anchor AlScN papers found but no author h-index value; only journal h-index shown |
| Hanghai Du | Anchor AlN/GaN HEMT papers found but no h-index profile value |
| Huan Liu | Common name; anchor HZO/mobile-ionic papers found but no h-index value with anchor match |
| Longyang Yu | Anchor Xidian GaN/AlN papers found but no h-index profile value |
| Ning Liu | Common name; anchor ferroelectric memcapacitor papers found but no h-index value with anchor match |
| Huake Su | Anchor p-channel GaN papers found but no h-index profile value |
| Xuejing Sun | No anchor-matched profile or h-index value found |
| Qi He | Common name; anchor diamond detector papers found but no h-index value with anchor match |
| Xiufeng Song | Visible ScienceDirect profile is a Nanjing University of Science and Technology namesake; no anchor-matched h value |
| Yitao Feng | Anchor Ga2O3 diode papers found but no h-index profile value |
| Guangjie Gao | Anchor GaN HEMT papers found but no h-index profile value |
| Shengrui Xu | ScienceDirect/Scopus profile matches Xidian p-channel GaN work but opened page shows no h-index value |
| Junbo Wang | Common name; visible profiles are computer-science namesakes, no anchor-matched h value |
| Xiangyu Zeng | Visible h=11 profile is a Nanjing University computer-science namesake; no anchor-matched h value |
| Yinhe Wu | No anchor-matched h-index value visible in search results |
| Peiyuan Du | No anchor-matched h-index value visible in search results |
| Kaixuan Du | No anchor-matched h-index value visible in search results |
| Xi Jiang | Common name; no anchor-matched h-index value visible |
| Kaixuan Li | No anchor-matched h-index value visible in search results |
| Jiajia Chen | Common name; no anchor-matched h-index value visible |
| François Rivet | exaly record fragmented (66-67 docs vs 160+ publications claimed), h likely understated |
| Haiwen Xu | No anchor-matched h-index value visible in search results |
| Song Yuan | Common name; no anchor-matched h-index value visible |
| Zhengdong Luo | No anchor-matched h-index value visible in search results |
| Senchuan Ding | No anchor-matched h-index value visible in search results |
| Ga Zhang | No anchor-matched h-index value visible in search results |
| Yuanchen Ma | No anchor-matched h-index value visible in search results |
| Lu Hao | No anchor-matched h-index value visible in search results |
| Hongqing Yue | No anchor-matched h-index value visible in search results |
| Haoji Qian | No anchor-matched h-index value visible in search results |
| Xiangxiang Gao | No anchor-matched h-index value visible in search results |
| Xiao Yu | Common name; no anchor-matched h-index value visible |
| Chenlu Wang | No anchor-matched h-index value visible in search results |
| Dongsheng Cui | No anchor-matched h-index value visible in search results |
| Jiajun Zhou | Only namesake h-index profile found (robot learning/computer vision), no anchor match |
| Min Zhou | Only namesake h-index profiles found (Georgia Tech mechanics), no anchor match for Xidian Ga2O3 RF author |
| Yueyuan Zhang | No anchor-matched h-index value visible in search results |
| Jie Liang | Common name; no anchor-matched h-index value visible |
| Hervé Lapuyade | No h-index value visible for the Bordeaux IMS RF researcher in search results |
| Junfei Chen | No h-index value visible; common name, diamond-FET anchor confirmed but no metric profile found |
| Maxandre Fellmann | No h-index value visible for the Bordeaux Walsh-DPD researcher |
| Yuanxin Bao | No h-index value visible; humidity-sensor anchor confirmed but metric profiles were homonyms |
| Yilong Lei | No h-index value visible for the GaN-device researcher |
| Zhibo Cheng | No h-index value visible; Xidian p-GaN HEMT anchor confirmed but no metric profile found |
| Rujun Sun | No anchor-matched h-index profile found |
| Jihang Gao | No h-index value visible for the ISSCC capacitance-to-digital converter author |
| Qian Feng | Visible h-index profiles were homonyms in other fields/institutions, none matched the Xidian Ga2O3 anchor |
| Weidong Zhu | Visible profiles were merged/homonym records (mechanics and chemistry) not matching the Xidian perovskite anchor |
| Bing Chen | Visible h=36 profile is the RRAM/memristor researcher, not anchor-matched to the Xidian ferroelectric memcapacitor/FeFET work |
| Huaixin Wang | No h-index value visible for the Ga2O3 MOSFET author |
| Zhaoheng Yan | No h-index value visible for the Ga2O3/GaN temperature-sensing diode author |
| Linhuan Gao | No anchor-matched h-index profile found |
| Wenju Shao | No anchor-matched h-index profile found |
| Peimin Gu | No anchor-matched h-index profile found |
| Yu Xu | Common name; no h-index profile matched the Xidian beta-Ga2O3 anchor |
| Zi-Yue Zhao | No h-index value visible for the Doherty PA / GaN HEMT author |
| Long Zhou | Common name; Xidian perovskite anchor confirmed but no metric profile found |
| Han Xiao | Common name; no h-index profile matched the Peking University humidity-sensor anchor |
| Jian Ji | No h-index value visible; Xidian p-GaN HEMT anchor confirmed but no metric profile found |
| Yuan Fang | No anchor-matched h-index profile found; visible results were homonyms/other topics |
| Xinghui Wang | No h-index value visible for the Xidian ferroelectric-device author |
| Menghan Zheng | No h-index value visible for the Xidian GaN diode/rectifier author |
| Mengkuo Cui | No h-index value visible for the ferroelectric memcapacitor author |
| Zhixuan Wang | No h-index profile matched the humidity-sensor/SAR ADC anchor |
| Fenning Liu | No explicit h-index value found for the anchored ferroelectric-device author |
| Lili Zhai | No explicit h-index value found for the anchored GaN HEMT author |
| Xiao-Hua Ma | Only merged/fragmented profiles found and no explicit h-index value visible |
| Dongya Li | No explicit h-index value found; only ORCID/paper records matching the anchor |
| Zhenhua Lin | No explicit h-index value found for the anchored Ga2O3/CNT author |
| Zhifan Wu | No explicit h-index value or anchored profile found |
| Hongchang Tao | No explicit h-index value found; ORCID confirms identity but gives no h-index |
| Zilan Li | No explicit h-index value found for the anchored GaN-on-sapphire author |
| Jiu-Ding Zhou | No explicit h-index value or anchored profile found |
| Zihui Zhu | No explicit h-index value found for the anchored diamond MOSFET author |
| Pierre Ferrer | No explicit h-index value or anchored profile found |
| Leonardo H. Brendler | No explicit h-index value found; thesis/paper records only |
| Yanzuo Li | No explicit h-index value or anchored profile found |
| Yixin Huang | No explicit h-index value or anchored profile found |
| Tianjiao Guo | No explicit h-index value found; common-name results did not match the GaN anchor |
| Jiangcheng Wu | No explicit h-index value found for the anchored AlN memristor author |
| Xi Liu | No explicit h-index value found; common name without an anchored metric profile |
| Yao Li | No explicit h-index value found; common name, anchored papers only |
| Zhiqing Yang | No explicit h-index value found for the anchored diamond-diode author |
| Xiao-Yu Zhang | No explicit h-index value found; common name without an anchored metric profile |
| Chu-Peng Yi | No search results for the anchored name and topic |
| Hao Fang | No explicit h-index value found; common name without an anchored metric profile |
| Xiaorong Zhang | No explicit h-index value found for the anchored beta-Ga2O3 author |
| Yanbo Chen | No explicit h-index value found for the anchored beta-Ga2O3 author |
| Guotao Tian | No explicit h-index value found for the anchored beta-Ga2O3 author |
| Jiaojiao Zhang | No explicit h-index value found; anchored perovskite papers only |
| Xinxin Li | No explicit h-index value found; common name without an anchored metric profile |
