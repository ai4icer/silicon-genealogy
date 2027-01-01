# h-index Expand59（2027-01-02）

基线 HEAD `61fd0b4`。口径全沿用 `docs/hindex-expand58.md` 平移一轮：候选 110 人为尚无 h 者按 `weighted.score` 降序、同分姓名升序（score 空者排在有分者之后并按姓名升序），排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「## 留空」已尝试者（exact 名比对，含表格与列表两种留空格式；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作/导师锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值在检索结果中可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立检索复核，汇总时再独立复查一遍，复核冲突即剔除改留空。

## 结果总览

- 候选 110 人全部主检索完成（共 172 次检索：四子批 40+36+39+53=168 次、汇总复查 4 次；`browser.open` 打开核对 10 次不计入检索次数），限流未检索 0 人；检索全程未遇 429（见「限流」）。
- **最终填上 4 人，留空 106 人，限流未检索 0 人，填充率 4/110=3.6%**（上轮 3/110=2.7%；本轮候选以产业界作者、Ga2O3/GaN 与 SNN 新论文作者为主，判据未降）。汇总复查 4 人全部再现原值（Chi-Weon Yoon 9、Hoonki Kim 9、Hitoshi Wakita 13、Q. Jane Gu 26），无剔除。
- 候选构成：110 人全部有 score（最高 Susnata Mondal 17.0、战力第 2,311 名，本批无 Top1000 候选；最低 score 1.0、战力第 14,385 名），score 空 0 人。
- 未尝试且无 h 池 2,384 人（有 score 137 人、score 空 2,247 人）；本批后余 2,274 人（有 score 27 人、score 空 2,247 人）。注：池较 Expand58 汇报的批后 2,271 人多 113 人，系 Expand58 论文入图新增学者（graph persons 22,583→22,694）所致。
- 基线 graph persons 22,694，图内已有 `h_index` 3,060 人；`data/hindex.csv` 主表 3,059 行（graph 比主表多 1 人，沿历批披露，原因未在本子任务追查）。本批已备份主表后追加 4 行，主表 3,059+4=3,063 行（备份在 hidden 目录 `expand59-hindex/hindex.csv.bak-expand59`）。
- Top1000 覆盖：当前 graph 450/1000（45.0%，较 Expand58 的 449 多 1，系论文入图后战力重排），本批无 Top1000 候选，并入后仍 450/1000，距 80% 判据还差 350 人。
- 来源分布（4 条）：Bohrium 2、exaly 2。
- 输出 `data/hindex_expand59.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，4 行）；已追加 `data/hindex.csv`。
- 近失项：候选#21 Young-Chai Ko 的 AD Scientific Index 摘要 h=37 两次检索复现，但打开页未渲染数值，按打开核对判据留空；候选#62 Zi-Hui Zhang 两源 38 vs 43 冲突留空。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件（advisor/bios/name_zh 等）。

## 填上 4 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 33 | Chi-Weon Yoon | 9 | Bohrium | Bohrium档案含图内锚点论文（10b SAR ADC温度传感器/3D NAND）一致，打开核对通过；主检索+二次+汇总三次均h9。 |
| 39 | Hoonki Kim | 9 | exaly | exaly清单含图内锚点论文（3nm GAA DTCO）及Samsung SRAM/GAA作品一致，打开核对通过；三次均h9。 |
| 81 | Hitoshi Wakita | 13 | Bohrium | Bohrium档案NTT Device Technology Laboratories、300GHz InP HBT/CMOS-InP相控阵与图内锚点一致，打开核对通过；三次均h13。 |
| 88 | Q. Jane Gu | 26 | exaly | exaly清单为UC Davis（现Georgia Tech）RF/mmWave/THz教授Q. Jane Gu，含162GHz/D-Band/sub-THz作品与图内E-band移相器方向一致，打开核对通过；三次均h26。 |

## 留空

以下 106 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Susnata Mondal | 2311 | 17.0 | Intel/VCSEL锚点一致，但无可见h的本人档案，补查仅见他人h，留空。 |
| 2 | Shuhei Yamada | 4970 | 7.2 | 仅锚点论文作者名单，Shohei Yamada为不同人，无本人h，留空。 |
| 3 | Tolga Acikalin | 6727 | 5.1 | 仅锚点论文与专利目录，无h档案，留空。 |
| 4 | Yaojia Fan | 7286 | 5.0 | 锚点检索无本人结果，无h，留空。 |
| 5 | Adam Pander | 8740 | 3.0 | NTT/300GHz锚点一致，补查仅见合作者h，无本人h，留空。 |
| 6 | Sera Jeong | 9833 | 3.0 | 仅SK hynix GDDR7作者名单，无h档案，留空。 |
| 7 | Sheng Liu | 9855 | 3.0 | ScienceDirect/Scopus页打开见Wuhan University h=75，但1411篇/1944合作者含跨领域杂项，疑合并档案，留空。 |
| 8 | Sungkwon Lee | 9933 | 3.0 | 仅GDDR7作者名单，Sangkwon Lee为不同拼写/人，无本人h，留空。 |
| 9 | Tae-Sung Kim | 9947 | 3.0 | Samsung FVF LDO锚点一致但常见名多同名，无可确认h，留空。 |
| 10 | Takahiro Wakimoto | 9956 | 3.0 | Pi-Crystal/NTT锚点一致，补查无本人h，留空。 |
| 11 | Won-Mook Lim | 10078 | 3.0 | FVF LDO/KAIST锚点一致，仅见合作者Changsik Yoo h=36，无本人h，留空。 |
| 12 | Wu Zhou | 10085 | 3.0 | 常见名，可见档案为国科大电镜方向，与SiC锚点不一致，留空。 |
| 13 | Xiaolong Chen | 10100 | 3.0 | 物理所SiC锚点可确认，可见h均为同名他人（量子/加速器），留空。 |
| 14 | Xinglin Xiao | 10107 | 3.0 | 武汉大学SiC锚点一致，无本人h，同名NLP作者干扰，留空。 |
| 15 | Yali Mao | 10122 | 3.0 | GaN热输运相关可见，但无本人h档案，留空。 |
| 16 | Yi Pei | 10144 | 3.0 | GaN HEMT锚点一致（UCSB/Dynax线），无可见h，留空。 |
| 17 | Yifei Feng | 10151 | 3.0 | 无锚点一致档案，Yafei Feng h=22为不同人，留空。 |
| 18 | Yipei Lei | 10160 | 3.0 | IME CAS/SiC锚点一致，无h档案，留空。 |
| 19 | Yongqiang Zhang | 10181 | 3.0 | 常见名，可见h=75为水文同名者，与锚点不一致，留空。 |
| 20 | Yongsuk Joo | 10182 | 3.0 | 仅GDDR7作者名单，无h档案，留空。 |
| 21 | Young-Chai Ko | 10190 | 3.0 | AD Scientific Index摘要见Korea University/wireless h=37且二次检索复现，但打开来源页仅渲染4行、h数值不可见，不满足打开核对，留空待可打开来源。 |
| 22 | Youngtaek Kim | 10198 | 3.0 | 仅GDDR7作者名单，可见h为牙科/流行病同名者，留空。 |
| 23 | Yuanjie Lv | 10215 | 3.0 | 河北半导体/NiO-Ga2O3锚点一致，补查仅见合作者h，无本人h，留空。 |
| 24 | Zheng Hu | 10265 | 3.0 | 常见名多同名，无锚点一致h档案，留空。 |
| 25 | Zhihong Feng | 10274 | 3.0 | 河北半导体/NiO-Ga2O3锚点一致，补查无本人h，留空。 |
| 26 | Zhongwei Chen | 10281 | 3.0 | 西安交大spike transformer锚点一致（学生作者），无h档案，留空。 |
| 27 | Cong Huang | 10354 | 2.5 | EPFL neural stimulator锚点一致，常见名且无本人h，留空。 |
| 28 | Heinrich Trischler | 10400 | 2.5 | AT&S/D-band AFSIW锚点一致，补查无本人h，留空。 |
| 29 | Takuya Tsutsumi | 10540 | 2.5 | J-GLOBAL确认大阪公立大学/300GHz InP锚点，但无h数值档案，留空。 |
| 30 | Bai-Sun Kong | 10822 | 2.1 | SKKU Pure确认flip-flop锚点并已打开核对，页面无h数值，留空。 |
| 31 | Changbeom Kim | 10894 | 2.1 | 未检出带20T flip-flop锚点的h档案，常见名，留空。 |
| 32 | Chenxu Meng | 10921 | 2.1 | NiO/β-Ga2O3锚点文献可见，但无本人h档案，留空。 |
| 34 | Chongde Zhang | 10956 | 2.1 | Ga2O3方向文献可见，无带锚点h档案，留空。 |
| 35 | Chunshuang Chu | 10986 | 2.1 | AlGaN/GaN SBD文献可见，检出为合作者档案，无本人h，留空。 |
| 36 | Dalhee Lee | 11010 | 2.1 | 未检出带20T flip-flop锚点的h档案，留空。 |
| 37 | Dongwook Seo | 11070 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 38 | Giyoung Yang | 11191 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 40 | Hoyoung Tang | 11324 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 41 | Jieun Kim | 11491 | 2.1 | 仅见SKKU合作者记录，常见名，无本人h档案，留空。 |
| 42 | Jiexin Lai | 11492 | 2.1 | Scopus片段h=6但机构武汉、未见3D打印超表面锚点，碎片/同名存疑，留空。 |
| 43 | Jonghoon Jung | 11554 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 44 | Juncheng Bao | 11584 | 2.1 | 干涉仪锚点论文确认，无本人h档案，留空。 |
| 45 | Kangkai Tian | 11624 | 2.1 | AlGaN/GaN SBD文献可见，无h档案，留空。 |
| 46 | Lai Wang | 11700 | 2.1 | 常见名，锚点论文未定位到本人档案，无h，留空。 |
| 47 | Mengze Li | 11861 | 2.1 | exaly h=14但出版物为复合材料等异方向，系同名合并，留空。 |
| 48 | Na Sun | 11953 | 2.1 | 常见名，GaN文献可见，无带锚点h档案，留空。 |
| 49 | Pawel Barmuta | 12043 | 2.1 | KU Leuven/干涉仪锚点确认，无h档案，留空。 |
| 50 | Sangyeop Baeck | 12199 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 51 | Unbok Wi | 12495 | 2.1 | 仅见SKKU合作者记录，无本人h档案，留空。 |
| 52 | Woojin Rim | 12606 | 2.1 | Samsung 3nm GAA DTCO锚点确认，无h档案，留空。 |
| 53 | Xiaoli Ji | 12636 | 2.1 | exaly h=17含NiO/β-Ga2O3锚点论文，但79篇混入THz CMOS/微测辐射热计/存储可靠性等多方向，打开核对为同名合并，留空。 |
| 54 | Yi Luo | 12734 | 2.1 | Research.com为D-index 39/375篇，未见Ga2O3锚点，同名/合并存疑且非h口径，留空。 |
| 55 | Yonghui Zhang | 12773 | 2.1 | AlGaN/GaN SBD文献可见，常见名，无h档案，留空。 |
| 56 | Yongjian Li | 12775 | 2.1 | 河北工业大学GaN SBD锚点；Research.com D-index 43与ScienceDirect南开档案均无法对应，无匹配h页，留空。 |
| 57 | Yuechan Kong | 12830 | 2.1 | ScienceDirect档案机构南京电子器件研究所、方向相符，但未显示h数值，留空。 |
| 58 | Zhen Zhou | 12904 | 2.1 | 常见名，未找到与VCSEL共封装光链路锚点一致的h档案，留空。 |
| 59 | Zhenghao Shen | 12909 | 2.1 | 未找到与β-Ga2O3 MOSFET current kink锚点一致的h档案，留空。 |
| 60 | Zhonghao Du | 12945 | 2.1 | 仅见USC/Virginia Tech Ga2O3击穿论文，无h档案，留空。 |
| 61 | Zhuangzhuang Liu | 12956 | 2.1 | exaly h=21同时含炼钢CO与微波介电弛豫锚点论文，ScienceDirect h=21为北京科技大学炼钢方向，与KU Leuven微波锚点不一致，合并/同名留空。 |
| 62 | Zi-Hui Zhang | 12961 | 2.1 | exaly打开页h=38（258篇含煤浮选等异领域，疑同名混入）与AD摘要h=43（河北工业大学，打开页未显示数值）冲突，留空。 |
| 63 | Bowen Xu | 13006 | 2.0 | E2DNet作者浙江工业大学，无h档案，另有国防科大同名者，留空。 |
| 64 | Yukuan Yang | 13045 | 2.0 | 仅AuthSim等论文记录，聚合页混入无关工作，无h数值，留空。 |
| 65 | Zheng Dong | 13048 | 2.0 | 常见名，h=11者为Washington University遗传学方向，与Luneburg天线锚点不符，留空。 |
| 66 | Zhonghui Han | 13050 | 2.0 | 未找到与低延迟SNN目标检测锚点一致的h档案，留空。 |
| 67 | Jiangbo Qian | 13067 | 1.8 | 宁波大学SNN/Guoqi Li合作锚点相符（150+论文），但无显示h的档案页，留空。 |
| 68 | Aimin Bu | 13104 | 1.5 | 仅见p-NiO/n-Ga2O3二极管等论文，无h档案，留空。 |
| 69 | Anjing Luo | 13140 | 1.5 | 检索主要命中推荐系统同名者，Ga2O3 CAVET作者无h档案，留空。 |
| 70 | Bangning Luo | 13161 | 1.5 | 仅SpikeSOD论文记录，无h数值，留空。 |
| 71 | Chen Ma | 13211 | 1.5 | 常见名，ADERLNet锚点未对应到可核h档案，留空。 |
| 72 | Denggui Wang | 13284 | 1.5 | 南京电子器件研究所GaN方向相符，但另有钙钛矿同名者且无匹配h页，留空。 |
| 73 | Erich Schaffler | 13328 | 1.5 | 未找到D-band AFSIW锚点档案，Schäffler h=23为医学方向，留空。 |
| 74 | Fan Li | 13339 | 1.5 | 常见名，可见Scholar档案为西北工业大学流体/化学方向，与p-NiO GaN锚点不符，留空。 |
| 75 | Gaofu Guo | 13371 | 1.5 | ResearchGate档案（HKUST、Ga2O3、59篇/513引）锚点相符，但未显示h，留空。 |
| 76 | Hai-Jun Rong | 13393 | 1.5 | 西安交通大学spike-driven transformer锚点相符，但无显示h档案，OpenAlex多ID碎片，留空。 |
| 77 | Hamza El Ghannudi | 13400 | 1.5 | University of Perugia/RF Microtech微波传感器锚点相符，但无h档案，留空。 |
| 78 | Hengbo Zhang | 13428 | 1.5 | 仅见GaN-on-Si双向HEMT等论文，无h档案，留空。 |
| 79 | Hideaki Matsuzaki | 13432 | 1.5 | NTT Device Technology Labs 220-325GHz放大器锚点相符，但无h档案，留空。 |
| 80 | Hiroki Sugiyama | 13433 | 1.5 | NTT InP HEMT方向相符，但无h档案，留空。 |
| 82 | Jianhao Li | 13526 | 1.5 | 常见名，宁波大学SNN与聚合页LLM等无关工作无法分离，无h数值，留空。 |
| 83 | Jiazhao Jia | 13535 | 1.5 | 未找到与β-Ga2O3 CAVET锚点一致的个人h档案（仅学院级聚合页），留空。 |
| 84 | Le Yu | 13651 | 1.5 | 锚点论文可定位，但常见名，未见机构/方向一致且h可见的作者页，留空。 |
| 85 | Miwa Muto | 13764 | 1.5 | NTT/300GHz锚点一致，多轮检索未见本人h数值页，留空。 |
| 86 | Peng Hao | 13827 | 1.5 | 常见名，DPD锚点未锁定唯一作者档案，无可核h，留空。 |
| 87 | Pengfei Shao | 13831 | 1.5 | 南京大学GaN方向可定位，但同名医学等污染严重，未见匹配h页，留空。 |
| 89 | Rongming Yin | 13896 | 1.5 | 未检索到与β-Ga2O3 CAVET锚点一致的h档案，留空。 |
| 90 | Shaobo Dun | 13952 | 1.5 | NiO/Ga2O3论文可定位，未见本人h数值页，留空。 |
| 91 | Shenmin Song | 13968 | 1.5 | ADERLNet/DAFDet锚点未锁定可核h档案，留空。 |
| 92 | Shixiong Liang | 13975 | 1.5 | Ga2O3论文可定位，未见本人h数值页，留空。 |
| 93 | Shogo Yamanaka | 13978 | 1.5 | NTT光通信方向与同名生物/数学学者混杂，未见匹配h页，留空。 |
| 94 | Shujun Cai | 13984 | 1.5 | Ga2O3方向可定位，但同名跨领域污染，未见机构/方向一致h页，留空。 |
| 95 | Weina Lei | 14092 | 1.5 | p-NiOx/Ga2O3论文可定位，未见本人h数值页，留空。 |
| 96 | Xiaodong Zhang | 14120 | 1.5 | 极常见名，Ga2O3结果机构不一，无法排除同名合并，留空。 |
| 97 | Xing Lu | 14136 | 1.5 | 锚点Nottingham Ningbo China，但同名极多，未见匹配h页，留空。 |
| 98 | Xingchang Fu | 14138 | 1.5 | Ga2O3论文可定位，未见本人h数值页，留空。 |
| 99 | Xingye Zhou | 14141 | 1.5 | ScienceDirect/Scopus片段仅见机构与篇数，未见可核h，且同名SOI记录存疑，留空。 |
| 100 | Xuanhu Chen | 14156 | 1.5 | 南京大学Ga2O3/solar-blind锚点一致，多轮检索未见本人h数值页，留空。 |
| 101 | Yijun Zhang | 14205 | 1.5 | 常见名，Ga2O3涉及不同机构/组，无法唯一锁定，留空。 |
| 102 | Yoshihiro Ogiso | 14227 | 1.5 | NTT/InP调制器锚点明确，但未见本人h数值页（可见h均为合作者），留空。 |
| 103 | Yuncong Cai | 14259 | 1.5 | Ga2O3论文可定位，未见本人h数值页，留空。 |
| 104 | Yuta Shiratori | 14269 | 1.5 | NTT/InP HBT与300GHz锚点一致，未见本人h数值页，留空。 |
| 105 | Zhiyuan Wang | 14301 | 1.5 | 极常见名，α-Ga2O3锚点未锁定唯一档案，留空。 |
| 106 | Zhuangzhuang Hu | 14308 | 1.5 | Ga2O3论文可定位，未见本人h数值页，留空。 |
| 107 | Zhangju Hou | 14329 | 1.2 | 天线锚点未检索到可核h档案，留空。 |
| 108 | Shengwei Li | 14369 | 1.0 | 常见名，联邦学习剪枝锚点未锁定唯一作者档案，留空。 |
| 109 | Xinhao Luo | 14383 | 1.0 | SpikeYOLO/CAS锚点可定位，未见本人h数值页，留空。 |
| 110 | Xucheng Lu | 14385 | 1.0 | AuthSim/BUPT锚点可定位，未见本人h数值页，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上 4 人全部完成二次独立检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 4 + 留空 106 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand59.csv` 4 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- `data/hindex.csv` 追加前已备份至 hidden 目录 `expand59-hindex/hindex.csv.bak-expand59`；追加后数据行 3,063=3,059+4，全表姓名无重复。
- 未改 graph/stats/README/STATE，未 build，未 commit/push，未碰并行批次文件。
