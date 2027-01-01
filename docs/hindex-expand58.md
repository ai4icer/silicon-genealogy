# h-index Expand58（2027-01-02）

基线 HEAD `2e811d0`。口径全沿用 `docs/hindex-expand57.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（共 143 次检索：主检索 110 次、定向复查与填上者二次复核 30 次、汇总复查 3 次；`browser.open` 打开核对不计入检索次数），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 3 人，留空 107 人，限流未检索 0 人，填充率 3/110=2.7%**（上轮 10/110=9.1%；本轮候选以产业界作者与跨库冲突的资深学者为主，判据未降）。汇总复查 3 人全部再现原值（Dunjun Chen 34、Toshihiro Okamoto 44、Fanghong Guo 36），无剔除。
- 候选构成：110 人全部有 score（最高 Seungwoo Park 41.3、战力第 728 名，为本批唯一 Top1000 候选；最低 score 3.0、战力第 9,825 名），score 空 0 人。多为 GaN/Ga2O3、PAM-4/GDDR7、有机半导体、微波介电传感等组的新增论文作者。
- 未尝试且无 h 池 2,381 人（有 score 237 人、score 空 2,144 人）；本批后余 2,271 人（有 score 127 人、score 空 2,144 人）。
- 基线 graph persons 22,583，图内已有 `h_index` 3,057 人；`data/hindex.csv` 主表 3,056 行（graph 比主表多 1 人，沿历批披露，原因未在本子任务追查）。本批已备份主表后追加 3 行，主表 3,056+3=3,059 行（备份在 hidden 目录 `hindex.csv.bak-expand58`）。
- Top1000 覆盖：当前 graph 449/1000（44.9%），本批唯一 Top1000 候选 #1 Seungwoo Park 留空（无可见 h 数值），并入后仍 449/1000，距 80% 判据还差 351 人。
- 来源分布（3 条）：exaly 2、Bohrium 1。
- 输出 `data/hindex_expand58.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，3 行）；已追加 `data/hindex.csv`。
- 附带发现（供上游核对，未在本批改图）：候选#19 Fang-Fang Ren 与#20 Fangfang Ren 疑为同一人姓名变体（同为南京大学 Ga2O3，首末 token 归一化相同）；候选#3 Yuan Qin 的 exaly 同名档案为植物学方向，勿误填。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件（advisor/bios/name_zh 等）。

## 填上 3 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 32 | Dunjun Chen | 34 | Bohrium | Bohrium档案南京大学电子科学与工程学院微电子与光电子学系、GaN HEMT论文与图内锚点一致，打开核对通过；主检索+二次+汇总三次均h34。 |
| 59 | Toshihiro Okamoto | 44 | exaly | exaly清单n型有机半导体/有机单晶晶体管与图内一次性有机电路锚点一致，打开核对通过；三次均h44，旧PDF h37–41判过时。 |
| 69 | Fanghong Guo | 36 | exaly | exaly清单含图内锚点论文（TII 2025联邦剪枝窃电检测）与ZJUT联邦学习/智能电网方向一致，打开核对通过；三次均h36，旧清单h35已 superseded。 |

## 留空

以下 107 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Seungwoo Park | 728 | 41.3 | 锚点确认Korea University、Chulwoo Kim组PAM-4 CDR博士生身份，但检索无本人h数值，留空。 |
| 2 | Naoki Miura | 1589 | 23.0 | 锚点确认NTT Device Technology Laboratories一次性有机电路/传感器作者身份，但检索无h数值，留空。 |
| 3 | Yuan Qin | 1910 | 20.0 | 锚点确认Virginia Tech/Yuhao Zhang组GaN/Ga2O3功率器件作者身份；exaly h=13档案经打开核对为小麦/水稻/棉花植物学同名者已排除，Bohrium档案无数值，留空。 |
| 4 | Seongcheol Kim | 2080 | 18.5 | 锚点确认Korea University PAM-4作者身份；exaly h=32与alphaXiv h=30均为SNU荣休教授同名/合并档案已排除，无本人h数值，留空。 |
| 5 | Hongchang Cui | 2128 | 18.0 | 锚点确认HKU、Yuhao Zhang组GaN作者身份，但检索无h数值，留空。 |
| 6 | Changmin Sim | 2352 | 16.6 | 锚点确认Korea University wireline/PAM-4作者身份，但检索无h数值，留空。 |
| 7 | Shulin Gu | 2401 | 16.2 | 锚点确认南京大学Ga2O3方向资深作者身份，但两次检索均无本人h数值，留空。 |
| 8 | Youdou Zheng | 2970 | 13.2 | 锚点确认南京大学GaN/Ga2O3资深作者身份；exaly h=17（134篇）与Research.com D-index 33（291篇）跨库冲突且疑碎片档案，留空。 |
| 9 | Yunseong Jo | 3043 | 13.0 | 锚点确认Hanyang University博士生PAM-4 transmitter作者身份，但检索无h数值，留空。 |
| 10 | Zhengpeng Wang | 3337 | 12.0 | 锚点确认南京大学Ga2O3作者身份，但两次检索均无本人h数值，留空。 |
| 11 | Xiue Bao | 3443 | 11.4 | 锚点确认BIT/KU Leuven微波传感作者身份；片段中h=25属编辑委员会页中另一人，两次检索无本人h数值，留空。 |
| 12 | Jaehyeok Yang | 3833 | 10.0 | 锚点确认SK hynix GDDR7作者身份；其他命中为恶意软件、电池同名者，无本人h数值，留空。 |
| 13 | Jinook Jung | 3853 | 10.0 | 锚点确认Samsung LDO for HBM3作者身份；可见h=36属合作者Changsik Yoo，无本人h数值，留空。 |
| 14 | Kyoung-Jun Roh | 3871 | 10.0 | 锚点确认Samsung temperature sensor/LDO作者身份；可见h=9属合作者Chi Weon Yoon，无本人h数值，留空。 |
| 15 | Xiangjie Xing | 3980 | 10.0 | 锚点确认中科院微电子所SiC engineered substrate作者身份；可见h=11属合作者Guoliang Ma，无本人h数值，留空。 |
| 16 | Yonghwa Kwon | 3999 | 10.0 | 锚点确认PAM-4 transmitter作者身份；主要命中为Harvard医学同名者，无本人h数值，留空。 |
| 17 | Hai Lu | 4285 | 9.0 | 锚点确认南京大学GaN/Ga2O3半导体材料与器件作者身份，Research.com档案打开核对锚点吻合但页面与检索片段均无D-index/h数值；exaly h=13为水处理同名者、Bohrium h=20为北京林业大学同名者均已排除，留空。 |
| 18 | Hyuntae Kim | 4689 | 8.0 | 锚点确认Hanyang University PAM-4作者身份，但检索无h数值，留空。 |
| 19 | Fang-Fang Ren | 4818 | 7.5 | 锚点确认南京大学Ga2O3作者身份（与候选#20 Fangfang Ren疑同一人姓名变体），但两次检索均无本人h数值，留空。 |
| 20 | Fangfang Ren | 4900 | 7.2 | 锚点确认南京大学Ga2O3作者身份（与候选#19 Fang-Fang Ren疑同一人姓名变体），Scopus档案无h数值，两次检索无本人h数值，留空。 |
| 21 | Shaowei Liao | 5045 | 7.1 | 锚点确认SCUT毫米波天线教授身份，但两次检索均无本人h数值，留空。 |
| 22 | Xinyu Sun | 5059 | 7.1 | 锚点确认南京大学/Jiangsu Open University Ga2O3作者身份；AD h=6为SCUT计算机视觉同名者已排除，无本人h数值，留空。 |
| 23 | Minkyu Ko | 5374 | 7.0 | 锚点确认Sungkyunkwan University flip-flop作者身份，但检索无h数值，留空。 |
| 24 | Taejoong Song | 5502 | 7.0 | 锚点确认Samsung GAA DTCO/Foundry高管身份，但检索无h数值，留空。 |
| 25 | Zhiwen Gu | 5625 | 7.0 | 锚点确认UC San Diego博士生GaN converter作者身份，但检索无h数值，留空。 |
| 26 | Zhizhong Wang | 5628 | 7.0 | 锚点确认Shanxi University/Hebei University of Technology GaN Schottky diode作者身份，但检索无h数值，留空。 |
| 27 | Hiroaki Taguchi | 5753 | 6.5 | 锚点确认NTT一次性电路/电池作者身份，但检索无h数值，留空。 |
| 28 | Bart Nauwelaers | 5910 | 6.0 | 锚点确认KU Leuven ESAT-TELEMIC微波天线/MMIC教授身份；exaly现行档案h=29（388篇，打开核对清单一致）与Research.com D-index 33（666篇）跨库覆盖冲突，二次检索未消解，留空。 |
| 29 | Hae-Kang Jung | 5960 | 6.0 | 锚点确认SK hynix/Korea University PAM-3作者身份，但检索无h数值，留空。 |
| 30 | Kyeong-Min Kim | 6019 | 6.0 | 锚点确认SK hynix PAM-3/DLL作者身份；alphaXiv h=3计算机图形、AD h=7 Simon Fraser University、exaly h=12核医学均为同名者已排除，留空。 |
| 31 | Young Choi | 6155 | 6.0 | 锚点确认Hanyang University PAM-4作者身份，常见名无可归属本人的h数值，留空。 |
| 33 | Alin Thomas Tharakan | 6819 | 5.0 | 锚点确认EPFL neural stimulator作者身份，但检索无h数值，留空。 |
| 34 | Chuanqi Pan | 6871 | 5.0 | 锚点确认GaN logic作者身份，未找到本人档案/h数值，留空。 |
| 35 | Geunyoung You | 6906 | 5.0 | 锚点确认Hanyang University PAM-4/layout automation作者身份，但检索无h数值，留空。 |
| 36 | Haruki Shibue | 6931 | 5.0 | 锚点确认Ritsumeikan University DDS/DAC作者身份，但检索无h数值，留空。 |
| 37 | Hyeongjun Ko | 6950 | 5.0 | 锚点确认SK hynix GDDR7作者身份；exaly h=9为Jonghyun Ko，非本人，留空。 |
| 38 | Jiahao Yao | 6972 | 5.0 | 锚点确认南京大学Ga2O3作者身份，但检索无h数值，留空。 |
| 39 | Jun-Han Choi | 7000 | 5.0 | 锚点确认Samsung LDO for HBM3作者身份；可见h=36属合作者Changsik Yoo，无本人h数值，留空。 |
| 40 | Yahu Yang | 7272 | 5.0 | 锚点确认HIT SAR target detection作者身份，但检索无h数值，留空。 |
| 41 | Yidan Tang | 7288 | 5.0 | 锚点确认中科院微电子所SiC power devices作者身份，但检索无h数值，留空。 |
| 42 | Fu Chen | 7430 | 4.5 | 锚点确认GaN bidirectional HEMT作者身份；exaly h=48档案以solar absorber/ceramics/microwave absorption/antenna为主，疑同名/合并已排除，留空。 |
| 43 | Jianping Wang | 7442 | 4.5 | 锚点确认GaN HEMT作者身份；h=49为City University of Hong Kong计算机网络教授，另有医学同名者，均已排除，留空。 |
| 44 | Liang Song | 7454 | 4.5 | 锚点确认SINANO GaN HEMT作者身份，但两次检索均无本人h数值，留空。 |
| 45 | Rong Yang | 7477 | 4.5 | 锚点确认GaN bidirectional HEMT作者身份，常见名无可归属本人的h数值，留空。 |
| 46 | Tomislav Markovic | 7494 | 4.5 | 锚点确认KU Leuven/Zagreb微波介电传感作者身份（简介称50+ publications），但两次检索均无本人h数值，留空。 |
| 47 | Weizong Xu | 7497 | 4.5 | 锚点确认南京大学Ga2O3/SiC作者身份，但检索无h数值，留空。 |
| 48 | Dominique Schreurs | 7572 | 4.2 | 锚点确认KU Leuven全职教授、微波/mmWave表征建模作者身份；exaly现行档案h=46（576篇，打开核对清单一致）与AD合作者页片段H-index 52冲突，二次检索未消解，留空。 |
| 49 | Sanghoon Baek | 7714 | 4.2 | 锚点确认Samsung GAA/flip-flop作者身份；KAIST数学教授、有机biosensor作者为同名干扰，无本人h数值，留空。 |
| 50 | Atsushi Aratake | 7869 | 3.9 | 锚点确认NTT有机电路/光互连作者身份；DENSO高管为同名干扰，无本人h数值，留空。 |
| 51 | Jun Takeya | 7889 | 3.9 | 锚点确认University of Tokyo有机半导体教授身份；仅见exaly PDF（2025-02-01，h=53/h=55双口径）过时，Research.com D-index 67（419篇）与之大幅冲突，三次检索未消解，留空。 |
| 52 | Kazuyoshi Watanabe | 7891 | 3.9 | 锚点确认UTokyo有机晶体管作者身份；Research.com h=64为neuroscience同名者已排除，无本人h数值，留空。 |
| 53 | Masahiro Tanabe | 7896 | 3.9 | 锚点确认Pi-Crystal/一次性传感器作者身份；h=13与exaly h=11均为医学影像同名者已排除，留空。 |
| 54 | Masaya Nohara | 7897 | 3.9 | 锚点确认NTT电池/一次性传感器作者身份，但检索无h数值，留空。 |
| 55 | Shohei Kumagai | 7902 | 3.9 | 锚点确认UTokyo/Institute of Science Tokyo有机单晶晶体管作者身份（J-GLOBAL 70 papers），但两次检索均无本人h数值，留空。 |
| 56 | Shun Watanabe | 7904 | 3.9 | 锚点确认UTokyo/RIKEN有机电子副教授身份，但两次检索均无本人h数值，留空。 |
| 57 | Takeshi Komatsu | 7907 | 3.9 | 锚点确认NTT有机电路/能源材料作者身份，但检索无h数值，留空。 |
| 58 | Tatsuyuki Makita | 7908 | 3.9 | 锚点确认UTokyo/Pi-Crystal有机晶体管作者身份，但检索无h数值，留空。 |
| 60 | Zhonghui Li | 8128 | 3.6 | 锚点确认p-NiO gated E-mode GaN HEMT logic与beta-Ga2O3 MOSFET作者身份；exaly h=14（30篇）档案打开核对含石墨烯转移/石墨烯-硅调制器/氧化石墨烯复合材料等异质论文，疑合并档案，二次检索未消解，留空。 |
| 61 | Bomin Joo | 8181 | 3.5 | 锚点确认SKKU/Samsung flip-flop作者身份，但检索无h数值，留空。 |
| 62 | Fuping Huang | 8260 | 3.5 | 锚点确认Hebei University of Technology GaN Schottky diode作者身份，但检索无h数值，留空。 |
| 63 | Hakchul Jung | 8275 | 3.5 | 锚点确认Samsung GAA DTCO作者身份，但检索无h数值，留空。 |
| 64 | Min-Ki Jeon | 8440 | 3.5 | 锚点确认Samsung/Hanyang temperature sensor作者身份；h=9属合作者Chi Weon Yoon，余为康复医学/环境微生物同名者，留空。 |
| 65 | Alan G. Jacobs | 8742 | 3.0 | 锚点确认NRL Ga2O3/GaN作者身份，但两次检索均无本人h数值，留空。 |
| 66 | Boram Kim | 8848 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 67 | Changkyu Choi | 8885 | 3.0 | 锚点确认Korea University/SK hynix PAM-3作者身份；University of Oslo AI副教授为同名者，无本人h数值，留空。 |
| 68 | Chia-Hung Lin | 8923 | 3.0 | 锚点确认Novel Crystal beta-Ga2O3 vertical transistor作者身份，但两次检索均无本人h数值，留空。 |
| 70 | Fengwen Mu | 9061 | 3.0 | 锚点确认TJ Innovative/UTokyo SiC bonding作者身份，但两次检索均无本人h数值，留空。 |
| 71 | Fuchao Liu | 9077 | 3.0 | 锚点确认TJ Innovative SiC作者身份；Wuhan University lidar、医学同名者已排除，无本人h数值，留空。 |
| 72 | Gangsik Lee | 9083 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 73 | Gertjan Maenhout | 9093 | 3.0 | 锚点确认KU Leuven微波介电传感博士生身份，但检索无h数值，留空。 |
| 74 | Gyunam Jeon | 9124 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 75 | Gyutae Park | 9125 | 3.0 | 锚点确认Korea University DLL作者身份；alphaXiv h=13计算机视觉、h=3 NLP均为同名者已排除，留空。 |
| 76 | Han-Ki Jeong | 9139 | 3.0 | 锚点确认Samsung LDO作者身份；法学、SiC同名者干扰，无本人h数值，留空。 |
| 77 | Hiroyuki Fukuyama | 9175 | 3.0 | 锚点确认NTT flash ADC作者身份；ScienceDirect h=33与exaly h=14均为Tohoku University材料方向同名者已排除，留空。 |
| 78 | Huaping Song | 9198 | 3.0 | 锚点确认Songshan Lake Materials Laboratory SiC作者身份，但检索无h数值，留空。 |
| 79 | Hyeonyeol Park | 9206 | 3.0 | 锚点确认GDDR7作者身份，但检索无h数值，留空。 |
| 80 | Hyungsoo Kim | 9215 | 3.0 | 锚点确认SK hynix GDDR7/DLL作者身份，但检索无h数值，留空。 |
| 81 | Ivan Kravchenko | 9227 | 3.0 | 锚点确认ORNL GaN/纳米光子作者身份（alphaXiv 355 papers未显示h、Research.com档案无数值片段），三次检索均无本人h数值，留空。 |
| 82 | Jae-Youn Youn | 9237 | 3.0 | 锚点确认Samsung LDO作者身份；exaly h=32为Jae-Yoon Sim（POSTECH），非本人，留空。 |
| 83 | Jaehoon Cha | 9240 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 84 | Jeong-Don Ihm | 9270 | 3.0 | 锚点确认Samsung LDO/V-NAND作者身份，但检索无h数值，留空。 |
| 85 | Ji-Hyo Kang | 9285 | 3.0 | 锚点确认SK hynix GDDR6 clocking作者身份，ORCID仅2 works，无h数值，留空。 |
| 86 | Jia Cao | 9287 | 3.0 | 锚点确认X-band GaN RF HEMT作者身份，常见名无可归属本人的h数值，留空。 |
| 87 | Jiajie Yu | 9290 | 3.0 | 锚点确认Ningbo University SNN video reconstruction作者身份，但检索无h数值，留空。 |
| 88 | Jihwan Park | 9312 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 89 | Jinan Shi | 9319 | 3.0 | SiC substrate锚点弱，命中凝聚态同名者，无本人h数值，留空。 |
| 90 | Jingjie Shang | 9323 | 3.0 | 锚点确认spiking salient-object detection作者身份，但检索无h数值，留空。 |
| 91 | Jinil Chung | 9329 | 3.0 | 锚点确认Korea University/SK hynix DLL/domain-wall memory作者身份，但检索无h数值，留空。 |
| 92 | Jinyoup Cha | 9331 | 3.0 | 锚点确认SK hynix GDDR7团队负责人身份，但检索无h数值，留空。 |
| 93 | Jong-Min Kim | 9353 | 3.0 | 锚点确认Korea University wireline receiver作者身份；alphaXiv h=32统计学、exaly h=25/h=21、AD h=42 KAIST均为同名者已排除，留空。 |
| 94 | Jonghwan Kim | 9357 | 3.0 | 锚点确认SK hynix DRAM高管身份，但检索无h数值，留空。 |
| 95 | Joohwan Cho | 9360 | 3.0 | 锚点确认SK hynix HBM高管身份，但检索无h数值，留空。 |
| 96 | Joseph Spencer | 9372 | 3.0 | 锚点确认NRL Ga2O3作者身份，但检索无h数值，留空。 |
| 97 | Ju-Hyung Lee | 9375 | 3.0 | 锚点确认Korea University/USC通信方向作者身份，但检索无h数值，留空。 |
| 98 | Junhyun Chun | 9389 | 3.0 | 锚点确认SK hynix SoC/DLL作者身份，但检索无h数值，留空。 |
| 99 | Keonho Lee | 9424 | 3.0 | exaly片段为单篇碎片档案（1 article、86 citations、h=1，仅HBM3论文，缺GDDR7等），碎片档案排除，留空。 |
| 100 | Kohei Sasaki | 9436 | 3.0 | 锚点确认Novel Crystal Technology Ga2O3材料与功率器件作者身份，Research.com档案打开核对锚点吻合但页面与检索片段均无h数值，两次检索无数值，留空。 |
| 101 | Kyunghoon Kim | 9461 | 3.0 | 锚点确认SK hynix GDDR7副总裁身份，但检索无h数值，留空。 |
| 102 | Marko Tadjer | 9524 | 3.0 | 锚点确认NRL Ga2O3资深器件学者身份，但两次检索均无本人h数值，留空。 |
| 103 | Minsoo Park | 9591 | 3.0 | 锚点确认SK hynix GDDR7作者身份；AD h=15为Sungkyunkwan University建筑/计算机视觉同名者已排除，留空。 |
| 104 | Naiqian Zhang | 9625 | 3.0 | 锚点确认GaN RF资深作者身份（Dynax/UCSB Mishra组背景），但两次检索均无本人h数值，留空。 |
| 105 | Peng Dong | 9687 | 3.0 | 锚点确认X-band GaN作者身份，常见名无可归属本人的h数值，留空。 |
| 106 | Qifeng Lyu | 9714 | 3.0 | 锚点确认HKUST GaN HEMT作者身份（2021年论文/学位论文），但检索无h数值，留空。 |
| 107 | Qirui Huang | 9723 | 3.0 | 锚点确认Ningbo University SNN event-data pretraining作者身份；AD h=10为Huawei音频ANC同名者已排除，留空。 |
| 108 | Sangyeon Byeon | 9801 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |
| 109 | Seongjin Kim | 9819 | 3.0 | 锚点确认SK hynix GDDR7作者身份；alphaXiv h=1为UNIST金融同名者已排除，留空。 |
| 110 | Seonwoo Hwang | 9825 | 3.0 | 锚点确认SK hynix GDDR7作者身份，但检索无h数值，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 3 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 3 + 留空 107 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand58.csv` 3 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- `data/hindex.csv` 追加前已备份至 hidden 目录 `hindex.csv.bak-expand58`；追加后数据行 3,059=3,056+3，全表姓名无重复。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件。
