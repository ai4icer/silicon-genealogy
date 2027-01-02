# h-index Expand69（2027-01-02）

基线 HEAD `c527d06`（Expand68 已并入）。口径沿用 `docs/hindex-expand68.md`：候选 110 人为尚无 h 者，排除图内已有 `h_index`、任一 `data/hindex*.csv` 已有 h（首 token+末 token 归一化比对）、历批 `docs/*hindex*.md`「留空」已尝试者（exact 名比对；「限流未检索」不算已尝试）。逐人公开源检索，常见名加机构/方向/代表作锚点；仅当机构、方向、代表作与图内锚点一致且 h 数值可见、并实际打开来源页核对后才填；同名存疑、合并、碎片、数值冲突、过时数值一律留空；打开页抽不到 h 数值一律留空；`source_url` 逐字抄检索结果完整 URL，不猜 URL；`source_label` 全带 caution 并写锚点匹配；填上者二次独立换词检索复核同值，汇总时再独立复查一遍，复核冲突/未再现即剔除改留空。

## 候选池复算（口径说明）

- Expand68 并入后 persons 24,560、图内已有 `h_index` 3,139 人；按同一排除口径复算未尝试且无 h 池 3,222 人（有 score 210 人、score 空 3,012 人；历批留空已尝试名 18,076 个）。Expand68 新增论文/师承入图后有 score 池再现 210 人，本轮候选 110 人全部为有 score 者（按 `weighted.score` 降序、同分姓名升序，最高 Zhaori Bi 47.3、战力第 615 名，含 Top1000 共 2 人：Zhaori Bi 第 615 名、Pengcheng Zhu 第 678 名；最低 Zhuoyan Tian 3.0、战力第 10,836 名）。本批后余池 3,112 人（有 score 100 人、score 空 3,012 人）。

## 结果总览

- 候选 110 人全部主检索完成（五子批检索合计 172 次、打开来源页核对 13 次；汇总复查检索 3 次），限流未检索 0 人，全程未遇 429。
- **最终填上 3 人，留空 107 人，填充率 3/110=2.7%**（上轮 7/110=6.4%）。汇总复查 3 人全部同值再现、无剔除。本批候选多为 2025–2026 年新论文的年轻合作者，公开源普遍只有论文记录、无带 h 数值的本人档案，为填充率低主因。
- 基线 graph persons 24,560，图内已有 `h_index` 3,139 人。本子任务未追加主表、未改 graph/stats，未 build，未 commit/push；产出仅 `data/hindex_expand69.csv` 与本文档，未触碰并行批次文件。
- Top1000 覆盖：按当前 graph 复算 456/1000（45.6%）；本批 Top1000 候选 2 人（Zhaori Bi、Pengcheng Zhu）均留空，并入后仍 456/1000，Top1000 增量 0，距 80% 判据还差 344 人。
- 来源分布（3 条）：CSIC2026 演讲者页 1、exaly 1、Bohrium 1。
- 输出 `data/hindex_expand69.csv`（列 `name,h,source_url,source_label,date`，name 用图内 canonical，date 统一 `2027-01-02`，按候选序，3 行）。

## 填上 3 人（候选序）

| 候选# | name | h | 来源 | 锚点/复核 |
|---|---|---|---|---|
| 19 | Junhui Zhao | 39 | CSIC2026演讲者页 | caution: CSIC2026演讲者页未给出篇数/引用数，仅标H-index 39；页内机构为Beijing Jiaotong University、简介为该校电子与信息工程学院教授，演讲题为Cooperative Perception and Communication Optimization for Autonomous Driving，与锚点自动驾驶集成感知通信计算方向一致；独立换词复核检索同值39再现。汇总复查再现h=39。 |
| 22 | Jiangzhou Wang | 65 | exaly | caution: exaly档案591篇/17679引用/h-index 65；开页论文列表含锚点Hybrid Precoding With Per-Beam Timing Advance for Asynchronous Scalable Cell-Free mmWave Massive MIMO-OFDM Systems与Decentralized Optimization of Spectral Efficiency for Scalable CF-RAN With Network-Assisted Free-Duplex，方向为cell-free/ISAC无线通信；独立换词复核检索近期快照同值65再现（62/63为更早快照旧值，未采用）。汇总复查再现h=65。 |
| 74 | Handi Yu | 4 | Bohrium | caution: Bohrium 档案（Duke University）篇数 8、引用 53、h-index 4；页内含与锚点一致的 TCAD 相关稀有失效分析论文（Jun Tao、Handi Yu 等，摘要述 asymptotic probability evaluation 估计 correlated rare failure events）及同组模拟电路性能建模论文；独立换词复核检索（Duke University citations h-index）同值 h=4 再现。汇总复查再现h=4。 |

## 留空

以下 107 人本轮已尝试检索但未填（供下轮排除）。统一原则：锚点多已确认，但无锚点匹配且数值可见的 h 记录；同名、合并、碎片、冲突、过时数值、无法锚定、打开页抽不到数值均留空。

| 候选# | name | 战力排名 | score | 留空原因 |
|---|---|---|---|---|
| 1 | Zhaori Bi | 615 | 47.3 | 锚点为复旦模拟电路设计自动化/贝叶斯优化，未检出可锚定且开页可见h数值的档案页（仅ORCID/ACM引用数与论文页），留空。 |
| 2 | Pengcheng Zhu | 678 | 44.2 | 锚点为东南大学cell-free/mmWave混合预编码，alphaXiv档案406篇混入量子电路映射等异质主题且开页未抽到h数值，留空。 |
| 3 | Cheng Nian | 1011 | 34.0 | 锚点为清华3D高斯渲染处理器，仅检出ORCID作品列表、无h数值档案，且同名光伏等异质记录干扰，留空。 |
| 4 | Xuyang Zhao | 1223 | 29.6 | 锚点为复旦模拟电路/微架构贝叶斯优化，检出的Bohrium档案为北大数学同名者、与锚点不符，留空。 |
| 5 | Jessica D. Boles | 1769 | 22.0 | 锚点为MIT/UC Berkeley压电功率转换，未检出可见h数值的可锚定档案页（仅机构主页与论文页），留空。 |
| 6 | Ziyao Hong | 1789 | 21.9 | 锚点为东南大学cell-free massive MIMO/前传，未检出可见h数值的档案页（仅ORCID与论文页），留空。 |
| 7 | Aidong Zhao | 1802 | 21.6 | 锚点为复旦模拟电路综合/贝叶斯优化，未检出可锚定的h档案，同名经济学等记录干扰，留空。 |
| 8 | Ruiyu Lyu | 2045 | 19.6 | 锚点为复旦模拟电路尺寸优化MARIO/HiMOSS，未检出本人可见h数值的档案页，留空。 |
| 9 | Jinyi Shen | 2131 | 19.0 | 锚点为复旦运放拓扑优化ATOM/Atelier，未检出本人可见h数值的档案页，留空。 |
| 10 | Yuan Meng | 2207 | 18.5 | 锚点为复旦模拟电路尺寸优化MARIO，检出alphaXiv档案为知识图谱方向同名者、与锚点不符，留空。 |
| 11 | Tianning Gao | 2221 | 18.3 | 锚点为复旦微架构设计空间探索/贝叶斯优化，未检出本人可见h数值的档案页，留空。 |
| 12 | Feng Ye | 2245 | 18.0 | 锚点为东南大学cell-free massive MIMO有限块长可靠性，检出exaly/Scopus档案均为凝聚态、医学等同名者，无法锚定，留空。 |
| 13 | Xiaorui Mo | 2630 | 15.6 | 锚点为清华3D高斯渲染处理器，未检出可见h数值的档案页，留空。 |
| 14 | Shu Xu | 2770 | 15.0 | 锚点为东南大学cell-free massive MIMO/前传预编码，未检出可锚定的h档案且同名众多，留空。 |
| 15 | Tianchen Gu | 2974 | 14.0 | 锚点为复旦模拟电路综合HiMOSS/贝叶斯优化，未检出可见h数值的档案页，留空。 |
| 16 | Xiaodong Wang | 2984 | 14.0 | 锚点为复旦模拟电路良率优化，检出Bohrium/Scopus档案均为医学、计算机等同名者，无法锚定，留空。 |
| 17 | Zhaoting Chen | 2996 | 14.0 | 锚点为复旦模拟电路良率优化/dummy filling，仅检出ORCID两篇作品、无h数值档案，留空。 |
| 18 | Xinjiang Xia | 3010 | 13.8 | 锚点为紫金山实验室cell-free/CF-RAN，未检出可见h数值的档案页（仅论文与OpenAlex记录），留空。 |
| 20 | Li Shang | 3480 | 12.0 | 锚点为复旦运放设计Artisan/EDA，Research.com档案开页未抽到h数值且混入超声导波、岩石力学等异质主题，留空。 |
| 21 | Xuwei Li | 3525 | 12.0 | 锚点为60GHz相控阵收发机/可变增益功放，未检出可锚定且可见h数值的档案页，留空。 |
| 23 | Yanfeng Hu | 3780 | 10.8 | 锚点为东南大学 cell-free massive MIMO/OTFS 随机接入方向，检索仅见锚点论文与 OpenAlex 记录，未见可锚定且显示 h 数值的作者档案，故留空。 |
| 24 | Wangzhen Li | 3886 | 10.5 | 锚点为复旦 CODA 模拟电路尺寸优化（MARIO/BBGP-sDFO）方向，检索仅见实验室论文列表与 ORCID，未见显示 h 数值的可锚定档案，故留空。 |
| 25 | Yiyang Zhao | 3890 | 10.5 | 锚点为复旦自检贝叶斯优化/微架构设计空间探索方向，检索命中的 h 档案属合作者且另有同名 WPI 作者混淆，未见本人可锚定 h 档案，故留空。 |
| 26 | Zhixuan Dong | 3900 | 10.5 | 锚点为全芯片热仿真随机求解器（VSTherm/pPIRW）方向，检索未见本人作者档案且同名异质主题结果混杂，无法锚定 h 数值，故留空。 |
| 27 | Fasih Ud Din Farrukh | 3921 | 10.2 | 锚点为清华 3D Gaussian splatting 硬件加速方向，多轮检索仅见锚点论文与机构记录，未见显示 h 数值的作者档案，故留空。 |
| 28 | Chunguo Li | 4284 | 9.9 | 锚点为东南大学 cell-free 分布式 MIMO 方向，多轮检索仅见 ORCID 与锚点论文、另有同名地震学结果，未见可打开核对 h 数值的本人档案，故留空。 |
| 29 | Jiaqi Zhang | 4445 | 9.2 | 锚点为 3D Gaussian splatting 硬件加速（MobileSplat/GS-Threads）方向，检索仅见 ORCID 且同名北大 3DGS 作者混淆，未见本人 h 档案，故留空。 |
| 30 | Jeffrey H. Lang | 4482 | 9.1 | 锚点为 MIT 压电功率转换方向，research.com 档案机构与代表作匹配但打开页抽不到 h 数值、其余检索亦无可核数值，按口径留空。 |
| 31 | Jintao Shen | 4571 | 9.0 | 锚点为浙江师范大学 IRS/RSMA cell-free massive MIMO 方向，检索仅见锚点论文的 OpenAlex 记录，未见显示 h 数值的作者档案，故留空。 |
| 32 | Pengzhe Xin | 4597 | 9.0 | 锚点为东南大学 cell-free mmWave massive MIMO-OFDM 方向，检索仅见锚点论文，未见可锚定且显示 h 数值的作者档案，故留空。 |
| 33 | Yige Huang | 4618 | 9.0 | 锚点为东南大学 cell-free massive MIMO/URLLC 能效优化方向，检索仅见锚点论文与合作者列表，未见本人 h 档案，故留空。 |
| 34 | Jiaying Peng | 4644 | 8.7 | 锚点为 3D Gaussian 渲染处理器（MobileSplat/HyperGS）方向，检索未返回本人作者档案，无法锚定 h 数值，故留空。 |
| 35 | Longlong Yang | 4766 | 8.5 | 锚点为复旦稳态热分析随机求解器方向，检索仅见锚点论文且同名异质主题（凝聚态/采矿）结果混杂，未见本人 h 档案，故留空。 |
| 36 | Ziqian Wan | 4844 | 8.4 | 锚点为多 UAV 辅助 cell-free RAN/URLLC 方向，检索仅见锚点论文，未见可锚定且显示 h 数值的作者档案，故留空。 |
| 37 | Ting Li | 4943 | 8.1 | 锚点为 cell-free 分布式预编码/前传方向，常见名同名混杂严重，检索仅见 ORCID 锚点记录而无可核 h 档案，故留空。 |
| 38 | Wenchuang Hu | 5069 | 7.8 | 锚点为复旦模拟电路设计迁移/优化（EVDMARL/BBGP-sDFO）方向，检索命中的 exaly 档案混入同名材料化学作者，档案疑合并且无可锚定 h 数值，故留空。 |
| 39 | Yongxu Zhu | 5295 | 7.2 | 锚点为东南大学 RSMA/cell-free massive MIMO 方向，Bohrium 档案打开页抽不到 h 数值，AD 档案机构不符且页内数值自相冲突，故留空。 |
| 40 | Joseph E. Bonavia | 5342 | 7.1 | 锚点为 MIT 压电谐振 DC-DC 功率转换方向，检索仅见锚点论文，未见显示 h 数值的作者档案，故留空。 |
| 41 | Biao He | 5421 | 7.0 | 锚点为复旦批贝叶斯优化模拟电路综合方向，常见名同名异质结果（土木/兽医等）混杂，未见本人可锚定 h 档案，故留空。 |
| 42 | Handa Sun | 5534 | 7.0 | 锚点为复旦 EVDMARL 模拟电路设计迁移方向，检索仅见锚点论文一条，未见作者 h 档案，故留空。 |
| 43 | Huihui Ren | 5557 | 7.0 | 锚点为 NbOx Mott 忆阻器脉冲神经元/光电突触晶体管方向，检索仅见锚点相关论文，未见可锚定且显示 h 数值的作者档案，故留空。 |
| 44 | Yiyang Jiang | 5906 | 7.0 | 锚点为复旦版图热点检测二值化残差网络方向，检索仅见锚点论文，未见本人 h 档案，故留空。 |
| 45 | Hong Ren | 6180 | 6.3 | ISAC/无蜂窝大规模MIMO方向已锚定东南大学，但未找到开页可见h数值的可锚定档案。 |
| 46 | Zheng Wu | 6217 | 6.3 | 微架构设计空间探索/贝叶斯优化方向常见名，未找到机构与代表作一致且开页可见h的档案。 |
| 47 | Cunhua Pan | 6274 | 6.0 | ISAC/RIS方向锚定东南大学，但公开简介h出现76与87冲突，无法判定现值。 |
| 48 | Fuping Si | 6294 | 6.0 | 无蜂窝大规模MIMO免授权随机接入方向，未找到开页可见h的可锚定档案。 |
| 49 | Jie Ling | 6343 | 6.0 | 无蜂窝大规模MIMO/ISAC方向常见名，检索到的h档案为早期MIMO异质主题且无法锚定本人。 |
| 50 | Joshua J. Piel | 6358 | 6.0 | 压电功率转换方向锚定MIT，但未找到开页可见h的作者档案。 |
| 51 | Qinyuan Zheng | 6423 | 6.0 | 无蜂窝毫米波/RSMA方向，未找到开页可见h的可锚定档案且同名异质结果混杂。 |
| 52 | Yanxiang Jiang | 6496 | 6.0 | 无蜂窝大规模MIMO URLLC方向锚定东南大学，但公开档案未给出开页可见h数值。 |
| 53 | Yitong Chen | 6513 | 6.0 | NbOx忆阻/光电突触晶体管方向常见名且同名异质主题混杂，未找到可锚定h档案。 |
| 54 | Yangfeng Su | 7146 | 5.1 | 模拟电路贝叶斯优化方向，Exaly摘要与打开页的篇数/引用/h不一致且打开页无锚点代表作。 |
| 55 | Amanda K. Jackson | 7216 | 5.0 | 压电功率转换方向，未检索到与锚点论文一致且开页可见h的档案。 |
| 56 | Haoquan Zhang | 7324 | 5.0 | 宽范围RF功率生成方向锚定MIT，但未找到开页可见h的作者档案。 |
| 57 | Jiaxin Lv | 7381 | 5.0 | 瞬态忆阻突触方向锚定西安电子科技大学，但未找到开页可见h的可锚定档案。 |
| 58 | Mike Kavian Ranjram | 7475 | 5.0 | 平面变压器功率转换方向锚定MIT/ASU，但机构档案未给出开页可见h数值。 |
| 59 | Mohammad M. Qasim | 7489 | 5.0 | 高速电机驱动逆变器方向锚定MIT，但未找到开页可见h的作者档案。 |
| 60 | Yunxiang Guo | 7785 | 4.8 | 可扩展无蜂窝RAN/uRLLC方向，未找到开页可见h的可锚定档案。 |
| 61 | Cuiyang Ding | 7793 | 4.6 | 稳态热分析随机求解方向锚定复旦，但未找到开页可见h的可锚定档案。 |
| 62 | Chunyan Song | 7846 | 4.5 | 印刷光电突触晶体管/氧化物TFT方向常见名，未找到可锚定且开页可见h的档案。 |
| 63 | Hao Lin | 7858 | 4.5 | 无蜂窝网络URLLC确定性时延方向极常见名，无法锚定到唯一作者档案。 |
| 64 | Zheng Sheng | 7951 | 4.5 | 多静态协作ISAC/无蜂窝大规模MIMO方向，未找到开页可见h的可锚定档案。 |
| 65 | Liang Lu | 8092 | 4.2 | 3D高斯泼溅FPGA处理器方向极常见名且锚点论文未定位到唯一档案。 |
| 66 | Qingmiao Zhang | 8130 | 4.2 | 交通流预测/边缘计算方向锚定华东交通大学，但公开档案未给出开页可见h数值。 |
| 67 | Tao Cui | 8178 | 4.2 | 模拟电路尺寸优化 HiMOSS/BBGP-sDFO 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 68 | Xudong Li | 8208 | 4.2 | 模拟电路综合 cVTS/BBGP-sDFO 方向仅见同名消歧页、无锚点一致的 h 档案，留空。 |
| 69 | Yongming Huang | 8227 | 4.2 | Cell-Free 大规模 MIMO 方向的 Research.com 档案混入计算机视觉等异质主题且为学科 D-index、疑似同名合并，留空。 |
| 70 | Zaikun Zhang | 8246 | 4.2 | 模拟电路优化 HiMOSS/BBGP-sDFO 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 71 | Dongyi Jiang | 8321 | 3.9 | Cell-Free 大规模 MIMO URLLC 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 72 | Yang Cao | 8364 | 3.9 | Cell-Free 大规模 MIMO 方向同名众多、未检索到可锚定的 h 档案，留空。 |
| 73 | Fu-Chun Zheng | 8405 | 3.6 | Cell-Free 大规模 MIMO/URLLC 方向多次检索均未得到含 h 数值的锚点一致档案，留空。 |
| 75 | Xianan Wang | 9072 | 3.5 | 模拟电路综合 cVTS 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 76 | Bohan Zhang | 9322 | 3.0 | 低温光发射机/超导芯片方向未检索到锚点一致且含 h 数值的公开档案（同名异人多），留空。 |
| 77 | Changju Chen | 9363 | 3.0 | Cell-Free 大规模 MIMO 免授权 NOMA 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 78 | Congcong Liu | 9440 | 3.0 | UAV 通感算一体化/联邦学习方向同名混杂、未检索到可锚定的 h 档案，留空。 |
| 79 | Haishu Xianyu | 9616 | 3.0 | HYDAR 存算一体 RRAM 加速器方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 80 | Haiyang Xia | 9620 | 3.0 | 雷达通信一体化 PLL Chirp 方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 81 | Hanwen Xu | 9633 | 3.0 | Cell-Free 大规模 MIMO 指纹定位方向同名异人多、未检索到可锚定的 h 档案，留空。 |
| 82 | Jilong Wu | 9802 | 3.0 | Cell-Free 大规模 MIMO 多静态 ISAC 方向仅见 ORCID 作品页、无 h 数值档案，留空。 |
| 83 | Jingyao Zhao | 9818 | 3.0 | 模拟设计贝叶斯优化方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 84 | Jun Tang | 9878 | 3.0 | 合作 ISAC/低空经济方向同名众多、未检索到可锚定的 h 档案，留空。 |
| 85 | Junli Xue | 9886 | 3.0 | Cell-Free 前传/分布式预编码方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 86 | Kang Zheng | 9901 | 3.0 | 毫米波大规模 MIMO 相位噪声与信道估计方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 87 | Lin Lu | 9990 | 3.0 | 雷达通信一体化 PLL Chirp 方向同名极多、无法锚定 h 档案，留空。 |
| 88 | Maojia Sheng | 10020 | 3.0 | HYDAR 存算一体 RRAM 加速器方向未检索到锚点一致且含 h 数值的公开档案，留空。 |
| 89 | Qihao Peng | 10238 | 3.0 | 锚点为cell-free massive MIMO导频共享同步方向，两次检索仅见论文与合作者页，未见机构/代表作一致且页内可见h数值的档案，留空。 |
| 90 | Qijun Pan | 10239 | 3.0 | 锚点为cell-free RAN/6G低空覆盖方向，两次检索仅见论文及合作者档案，未见本人一致档案的h数值，留空。 |
| 91 | Ruibiao Liu | 10292 | 3.0 | 锚点为波形共享联合雷达通信收发机方向，检索未见可锚定的本人h档案，留空。 |
| 92 | Shujuan You | 10416 | 3.0 | 锚点为HYDAR存算一体RRAM加速器方向，检索仅见论文条目及他人档案，未见本人h数值，留空。 |
| 93 | Shutao Ye | 10421 | 3.0 | 锚点为波形共享联合雷达通信收发机方向，检索仅见锚点论文作者名单，未见本人h档案，留空。 |
| 94 | Taiwei Chiu | 10481 | 3.0 | 锚点为HYDAR存算一体RRAM加速器方向，检索未见可锚定的本人h档案，留空。 |
| 95 | Wei Yang | 10583 | 3.0 | 锚点为HYDAR存算一体RRAM加速器方向，姓名常见且检索结果为推荐系统等异质同名档案，无法锚定，留空。 |
| 96 | Wen Wang | 10593 | 3.0 | 锚点为空中可旋转天线阵cell-free网络方向，姓名常见且未见与锚点一致的h档案，留空。 |
| 97 | Xi Lin | 10622 | 3.0 | 锚点为cell-free ISAC有限块长URLLC方向，检索仅见锚点相关论文记录，未见本人h档案，留空。 |
| 98 | Xiaoxiao Wang | 10636 | 3.0 | 锚点为cell-free ISAC协同目标跟踪方向，检索结果均为医学/物理等异质同名，无法锚定，留空。 |
| 99 | Xu Fu | 10652 | 3.0 | 锚点为模拟电路综合批量贝叶斯优化方向，两次检索仅见复旦锚点论文及引用，未见本人h档案，留空。 |
| 100 | Xuewei Fan | 10656 | 3.0 | 锚点为波形共享联合雷达通信收发机方向，检索未见可锚定的本人h档案，留空。 |
| 101 | Yifan Jin | 10688 | 3.0 | 锚点为cell-free massive MIMO有限块长可靠性方向，检索未见本人h档案，留空。 |
| 102 | Yuqian Zhou | 10780 | 3.0 | 锚点为65nm CMOS DPD FMCW啁啾发生器方向，所见档案混入量子信息/众筹/区块链等异质主题且机构不符，属同名合并，留空。 |
| 103 | Yuqing Yang | 10781 | 3.0 | 锚点为波形共享联合雷达通信收发机方向，检索未见可锚定的本人h档案，留空。 |
| 104 | Zesheng Zhu | 10804 | 3.0 | 锚点为空间-频谱cell-free亚太赫兹网络方向，两次检索仅见复旦锚点论文，未见本人h档案，留空。 |
| 105 | Zhaoye Wang | 10809 | 3.0 | 锚点为分布式RIS辅助mmWave massive MIMO方向，两次检索仅见ORCID两篇作品记录，未见h数值档案，留空。 |
| 106 | Zhenkun Zhang | 10813 | 3.0 | 锚点为合作ISAC目标定位方向，所见带h档案混入催化等异质主题属同名合并，其余仅论文记录，留空。 |
| 107 | Zhichu Ren | 10822 | 3.0 | 锚点为合作ISAC的AP模式选择与功率分配方向，两次检索仅见东南大学锚点论文及异质同名，未见本人h档案，留空。 |
| 108 | Zhiyuan Yu | 10831 | 3.0 | 锚点为上行ISAC接收机设计方向，打开的ResearchGate档案含锚点论文但页内无h数值，按口径留空。 |
| 109 | Zhouzheng Li | 10835 | 3.0 | 锚点为HYDAR存算一体RRAM加速器方向，检索仅见论文条目，未见本人h档案，留空。 |
| 110 | Zhuoyan Tian | 10836 | 3.0 | 锚点为感知辅助波束域定时对齐cell-free massive MIMO方向，检索未见本人h档案，留空。 |

## 限流

限流未检索 0 人；110 人全部完成主检索，填上者完成二次独立换词检索复核并经汇总复查，全程未遇 429。

## Magpie 说明

未用 Magpie，token 用量 0。理由：h 数值须逐页打开公开证据核实机构/方向/代表作锚点，模型线索不作证据。

## 自检

- 填 3 + 留空 107 + 限流未检索 0 = 110，与候选一一对应。
- `data/hindex_expand69.csv` 3 行、姓名无重复、h 正整数、URL/label 非空、label 全带 caution、date 全 `2027-01-02`、按候选序。
- 只写 `data/hindex_expand69.csv` 与 `docs/hindex-expand69.md` 两文件，未改既有文件，未 build/commit/push。
