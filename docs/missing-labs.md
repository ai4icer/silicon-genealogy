# 缺失清单 — 实验室批次核查状态（三期第三批，2026-12-30）

生产法：按实验室/学院批次整表核，记录已查/未查/无公开名单与每批修正数。

## 已查并整表扩入
| 实验室/源 | 入边 | 备注 |
|---|---|---|
| HKUST ICDC alumni（Yue/Luong 等） | 21+2 | Supervisor 列整表；Zhao Zhang 一行与本人简历冲突已剔除（见核查日志） |
| 澳门大学 Mak/Martins/Yong Chen | 20+25 | UM 学位论文库 + Martins CV「Ph.D. Theses Supervised」整表 |
| Polimi DEIB 答辩公告（Levantino/Samori/Lacaita） | 17 | Supervisor 字段整表 |
| TU Delft/UCD 学位论文库（Staszewski/Babaie/Long） | 17 | Promotor 记录 |
| Hanumolu（Oregon State/UIUC IDEALS） | 10 | Director/Advisor 记录 |
| Hajimiri（Caltech） | 8 | Wilts Prize Advisor 字段+论文致谢 |
| Razavi（UCLA eScholarship） | 6 | 无 alumni 名单，逐篇 chair 核 |
| Abidi（UCLA） | 4 | 逐篇核，覆盖不全 |
| Galton（UCSD） | 4 | alumni 余约 15 人待核 |
| Mike Shuo-Wei Chen（USC） | 3 | Advisor 字段页 |
| 清华池保勇 thurid 指导列表 | 5 | 导师字段整表 |
| 东工大 T2R2（Okada/Matsuzawa/Masu） | 7 | Supervised by 原文 |
| Berkeley EECS 学位论文年份页 1990–2015 | 14 | [advisor: X] 整表过滤图中学生 |
| Columbia Kinget | 16 | Academic Commons Thesis Advisors + 本人简历 Students Supervised |
| UCLA Frank Chang | 6 | eScholarship Chair 逐篇 |
| KAIST/UNIST Choi | 2 | 官方 Advisor 措辞 |

## 查过无公开名单/无法证实（不凑数）
- 西安电子科技大学 Zhangming Zhu：无博士导师原文（Depeng Sun 未入）。
- 清华 Zhihua Wang/Wei Deng/Haikun Jia：thurid「导师:」检索无命中（入职较晚）。
- 复旦 Ronghua Ni、电子科大 Zheng Wang：无学位论文导师字段原文。
- Woogeun Rhee、Chulwoo Kim、Chun-Huat Heng、Fa Foster Dai 学生：无整表源。
- Toronto Carusone：图中三人无 supervisor 原文（1 条非图中学生入边）。
- Staszewski/Samori/Levantino/Mak/Martins/Chi/Zhihua Wang/Okada/Iizuka 本人导师：
  Mak→Martins 已证实，其余仍未找到写明导师的公开页。

| Galton (UCSD) alumni+论文 Chair 页 | +11 | 余 6 人扫描件/年份冲突未入 |
| Kinget 2017–2022（CV 整表） | +16 | 13 名学生+3 副导师边 |
| Razavi (UCLA) 逐人 Chair 页 | +17 | 余 14 人无公开 Chair 页未入 |
| Berkeley EECS 年份页 2016–2025 | 52 | Niknejad 22/Stojanovic 20/Rabaey 10 |
| Michigan WICS | 2 | Weston co-advised |

| Berkeley 五导师年份页整表（Alon/Nikolic/Muller/Boser/Nguyen） | +113 | 1996–2026 全程，[advisor: X] 原文 |
| Michigan ECE Alumni in Academia（电路/RF/MEMS/成像过滤） | +34 | Advisor: 字段整页核；非电路方向未入 |

## 未查/待后续批次
- Berkeley 其余导师年份页同源整表；共同导师非五人者未补边。
- Michigan Alumni in Academia 非电路方向条目；Kaiyuan Yang 待 Chair 页。
- Razavi 余 14 人、Galton 余 6 人：ProQuest 学位论文元数据/faculty bio。
- MIT/Stanford/Georgia Tech：无整表 advisor 源，单点措辞未入。
- Suneui Park（毕业年待确认）、Taeho Seong、Wei Deng（T2R2 导师记录待定位）。
- 15 篇未匹配论文（再试回收 0）；affiliation 第七切片续跑清零（98 篇全查、填入 29 篇），机构覆盖 232。
- 第六切片 88 条 L2 候选全核：证实 10 / 证伪 8 / 无法证实 47 / already_verified 23，新增边 17（详见 advisor-verification-slice6-batchA/B.md）。
- 第七切片 91 条候选全核：证实 1 / 证伪 10 / 无法证实 47 / already_verified 33，新增边 5（详见 advisor-verification-slice7.md）；候选重算 92 条，与已核重叠大、新增量递减。
- 中文名：第六切片优先名单 220 条填上 78 人；第七切片目标池 412 条填上 117 人、留空 295 条（证据见 data/name_zh.csv，逐条见 name-zh-slice7-batch1-4.md）；池外约 650 条与留空者待后续批次。

## 二期第一批（模拟/RF 全域，+304 边，492→796）
| 批次 | 入边 | 备注 |
|---|---|---|
| A Berkeley Gray/Meyer + Stanford Murmann/Wooley | 113 | Gray 整表 40、Meyer 18、Murmann alumni 46、Wooley 逐条 6、本人导师 3；Wooley 早期学生无整表待学位库全量 |
| B MIT + Columbia Tsividis | 103 | Tsividis alumni 30、Chandrakasan 27、Lee 21、Sodini 13、Perrott 5 等；Kinget 已有 27 边新增 0；Sodini/Lee 本人导师未核实 |
| C Georgia Tech/UCSD/UT Dallas/Caltech | 56 | Hajimiri 补 10、Galton 余 6 清零、Rebeiz 13、Asbeck 5、Larson 4、GT 12、UTD 6；Laskar/Tentzeris/Rebeiz 毕业生远多于本批待补 |
| D 中国六校 | 32 | 清华 7/复旦 9/电子科大 9/西电 4/东南 1/上交 2，中文名 +25；东南/上交名单源薄弱待定向补 |

## 二期第二批（ADC+电源+SerDes，+311 边，796→1,107）
| 批次 | 入边 | 备注 |
|---|---|---|
| A ADC 专线 | 70 | Nan Sun 15、澳大 Chan/Zhu 18、Oregon State Temes/Moon/Mayaram 12、TU Delft Makinwa 11/Serdijn 7、Flynn 补 3、UCLA 2、Wambacq 补 2；复旦/西电无带导师字段整表，Makinwa 线 3 页 429 未核 |
| B 电源管理 | 130 | Berkeley Sanders 30/Pilawa-Podgurski 17、UT Dallas Hoi Lee 16、Michigan 9、VT CPES 51（Fred Lee 一脉 22/Boroyevich 21/Qiang Li 8）、GT 2、浙大 2、电子科大 1、东南 2；西电电源组无公开名单，VT 限速未核 3 条 |
| C SerDes/高速接口 | 67 | Toronto Carusone ISL 34+本人导师 1、Sheikholeslami 8、Frank Chang 补 3、Hanumolu 7、Mike Chen 8、复旦任俊彦 5、Berkeley 补 1；GT/Michigan/清华无 SerDes 整表 |
| D 上批遗留 | 44 | Wooley 早期 5、Laskar 4、Tentzeris 27+co-advisor 3、Rebeiz 补 2、Sodini/Lee 本人导师 3（均→Hodges，Sodini 另 Oldham 共导）；Wooley 15 人/Laskar 约 32 人/Tentzeris 10 人/Rebeiz 约 11 人缺原文页待补 |

## 三期第一批（数字/EDA/器件，+791 边，1,107→1,898）
| 批次 | 入边 | 备注 |
|---|---|---|
| A 数字/VLSI | 195 | Berkeley Wawrzynek 25/Asanović 23/Brayton 41、Stanford Dally 30、UCLA Cong 32、GT Lim 35、清华 NICS 8；Horowitz/Olukotun/Ken Yang/GT 其余数字组无整表，复旦/东南数字组无带导师字段整表，Berkeley Katz 方向外未入 |
| B EDA | 285 | Sangiovanni-Vincentelli 85、Cong 补 25、UT Austin Pan 72、Kahng 35、Markov 12、清华喻文健 31/王泽毅 11；UIUC EDA 无整表、复旦曾璇组非学位措辞未入；EDA Family Tree 仅作线索、边回原始页 |
| C 器件/工艺 | 274 | Berkeley Hu 75、Stanford Wong 72、MIT del Alamo 19、Purdue Alam 21、GT Cressler 66/Khan 7、北大器件组 5；Nishi/Saraswat/Antoniadis 仅单例，Pop/Palacios/Lundstrom/Klimeck/Ye 延期，清华/中科院器件组无整表 |
| D 二期遗留 | 37 | Makinwa 5（429 三页全核到）、VT CPES 3（全核到）、Wooley 2/Laskar 5/Tentzeris 7/Rebeiz 7、东南/上交 8；Kaiyuan Yang 仍无 Chair 原文，Wooley/Laskar/Tentzeris/Rebeiz 余者待原文页 |

## 三期第二批（定向名单补全+译名，+205 边，1,898→2,103）
| 批次 | 入边 | 备注 |
|---|---|---|
| A 数字/EDA 定向 | 74 | Horowitz 27、Olukotun 7、Deming Chen 20、Martin Wong 13、Rutenbar UIUC 期 6、复旦 1；东南数字/EDA 查无证据；Rutenbar CMU 期约 30 人、Wong 余约 50 人待后续 |
| B 器件定向 | 118 | Pop 40、Palacios 25、Klimeck 28、Ye 19、Lundstrom 3、清华任天令 2/吴华强 1；钱鹤、中科院微电子查无可入边（学位论文库导师字段待补） |
| C 遗留余者 | 13 | Laskar 线 6、Tentzeris 4、Rebeiz 3；Wooley 0、Kaiyuan Yang 仍无 Chair 原文 |
| D 通行译名 | 12 条 | 核查 89 人，图内留空 66（无通行译法/仅 AI 百科音译不收）；name_zh_type=native/transliteration，译名标「译」 |

## 三期第三批（定向补全，+82 边，2,103→2,185）
| 批次 | 入边 | 备注 |
|---|---|---|
| A Rutenbar CMU + Wong余者 | 45 | Rutenbar CMU 期整表 32、Wong 13；Wong 约27人仅线索无一手措辞、Gang Xu 争议隐藏 |
| B Ken Yang/GT数字/Palacios/Klimeck | 30 | Ken Yang 3、Mukhopadhyay 8、Yalamanchili 10、Palacios 补3、Klimeck 补6（仍缺约9） |
| C 遗留余者 | 7 | Kinget→Steyaert 1、中科院微电子刘明 2、Rebeiz 3、Tentzeris 1；钱鹤/Wooley/Laskar/Kaiyuan Yang 0 |
| D 通行译名补查 | 5 条 | 核查45填5、留空40、未核查21 |

## 简介扩围+RFID/RFIC 批次（+114 边，2,185→2,299）
| 批次 | 入边 | 备注 |
|---|---|---|
| H RFID/RFIC 整表 | 68 | GT Durgin 26（2019后毕业生未确证）、Stanford Arbabian 31、Princeton Sengupta 11；UW Joshua Smith 无 alumni 整表、MIT 无确证整表组、Sengupta 组 Saeidi 争议边隐藏 |
| I 国内+UCSD/GT余者 | 46 | 清华陈文华 10、西电 5、电子科大 13、复旦闵昊 1、UCSD 6、GT Laskar 6/Hua Wang 4/Tentzeris 1；清华杨帆/张志军/李越未定位、复旦 RFICAE 往届页打开失败（2026-12-30 闵昊组深挖补 6 边，闫娜本人导师/周锋等仍查无措辞，见 docs/bios-ge2b-batch.md）、东南无带导师列整表、Laskar/Rebeiz 余者缺原文 |
| J rf→rfic/rfid 补标 | 标签 | rfic 68 人、rfid 3 人（Hao Min 推断剔除）；uncertain 151 不补 |
| 简介扩围 A–G | 简介 281 | ≥4 篇段全覆盖，≥2 篇覆盖 385/1,110；剩余 725 人（3篇198/2篇527）待续 |

## TRX 批次（+268 边，2,305→2,573）
| 批次 | 入边 | 备注 |
|---|---|---|
| A 美国 TRX | 120 | Buckwalter 39、Michigan Wentzloff 26/Afshari 19、Purdue Sen 10、Pamarti 7、Kenneth O 7、Frank Chang 4、Hall/Apsel 各 3 等；Hall/Apsel/Flynn/Hanumolu/Rebeiz 无整表逐条核，Flynn 2 条转载证据暂缓，Edgar Garay/Sanghoon Lee 争议隐藏 |
| B 欧洲 TRX | 105 | Reynaert/Steyaert 22、Pavia 33、Twente 16、UCD Zhu 10（组级归属、note 明写）、TU Delft 9、ETH 5、Lund 2；Steyaert 64 名毕业生、ETH IDEAS/GEMS、Mattisson/Samori 余者查无整表 |
| C 中国/亚洲 TRX | 38（合并 37） | 池保勇硕 6、陈文华硕 10、港科大 6、Okada 博 13、东南李智群 2；Zhao Zhang→Yue 为第三切片争议边、合并时再次剔除（争议即隐藏）；邓伟/康凯/吴韵秋/刘深渊/Choi 余者查无整表，Okada Yi Zhang 同名待消歧 |
| D 现有补标+有线 TRX | 7（合并 6） | 现有学者 trx 补标 217 人；Carusone 2/Sheikholeslami 3/任俊彦 1，Mostafa Ayesh PhD 未核实只留批次 A 的 MS 边；Toronto Ming Yang、复旦周军同名暂缓 |

## 扩批 A–F（+196 边，2,573→2,769）+ 排名板块
| 批次 | 入边 | 备注 |
|---|---|---|
| A Steyaert 整表 | 59 | Lirias CV PhD Theses 65 条 (sup.)/(cosup.) 整表，完成度 65/64；硕士整表查无；Reynaert→Steyaert 2006 明文 |
| B 中国余者 | 57 | 刘深渊 NTU 51（ECL 硕士整表约百人留下一批）；邓伟学生整表仍查无、只入本人博士边；康凯 1、吴韵秋 2、Choi 余者 2 |
| C 欧洲余者 | 28 | Qiuting Huang 15、Samori 12、Mattisson 1（证据弱项 note 标注）；Hua Wang 毕业生仅主表已有 1 |
| D 美国缺口 | 36 | Flynn 15（自述 26 仍差约 4）、Hanumolu 11、Apsel 5、Hall 3、Rebeiz 2（自述约 130 余者需 ProQuest） |
| E 闵昊近几年 | 0 | 14 人顶会顶刊出处齐但无导师明文，候选记 docs/expand-batchE.md；王肖 2011 名单明文但无近几年顶会顶刊且同名待消歧 |
| F 哈工大 | 16 | 含深圳；高志强/王永生等 6 组学生导师明文查无只写简介；威海校区未入 |

## 扩批2（刘深渊硕士整表+哈工大威海，+120 边，2,769→2,889）
| 批次 | 入边 | 备注 |
|---|---|---|
| A 刘深渊硕士整表 | 113 | ECL Alumni 硕士类 150 人完成度 133/150（88.7%）；暂缓 17 人英文名空白、罗马名未确证不音译；5 人硕博同导师已以博士边入图（图内边按学生-导师对去重） |
| B 哈工大威海 | 0 | 17 学者简介+中文名入册；1401 博导仅王晨旭/王新胜 2 人；候选边 2 条（吴中杰/李正军→周志权）学位层级未明未入；威海 ISSCC/JSSC 查无 |
| C 遗留再试 | 7 | Flynn +5（至 27，自述 26 为 2020 口径）；闵昊候选 Ji 共同指导 2 边入、余 13 仍无明文；邓伟学生整表再试仍 0（2019 入职首批博士论文字段未公开） |

## Scholar 批次（+57 边，2,889→2,946；补论文 63 篇）
| 批次 | 入边/论文 | 备注 |
|---|---|---|
| A 缺口组 | 55 边 | Verhelst 15/Gielen 12/Heydari 9/Han 7/Krishnaswamy 4/何卫锋 3/Markovic 3/董元旦 2；Scholar 线索检索 12 次无限流；Baschirotto/Zheng Yuanjin 学生整表未定位、Iizuka 无学位明文、郭昊博士导师明文查无、王国兴学生整表查无，暂缓 |
| B 补论文计数 | 63 篇 | 排名靠前/近五年学者 2021–2026 顶会顶刊，Crossref 逐 DOI 核实 63/63；缺失池余约 477 篇可续补（每人配额均衡选取）；Scholar 式定向检索 10 次，未直开 Scholar、无限流 |
| C 遗留再试 | 2 边 | Tingting Shi→闵昊+闫娜共同指导明文入边；闵昊余 13 候选、邓伟学生、刘深渊暂缓 17 人仍无明文/罗马名未确证；Scholar 直查 0 次（作者页无索引命中）、普通搜索 17 次无限流 |
