# STATE — 芯谱 Silicon Genealogy（2026-12-30 单位审计第二轮+论文复核续跑）

## 本轮（实测）
- 单位审计剩余全核完：范围重算 315 人（导师端点 298 ∪ 加权 Top50），
  首轮已核 70，本轮逐一检索 246 人（6 批并行）：确证变化 35 人
  （affiliation_audit.csv 累计 53 行，简介修正 27、补填空简介 8，
  bio_count 1568→1576）、无变化 195、unknown 16（4 人检索限流未核完）。
  详见 docs/audit-affiliation.md 第二轮。
- 论文复核：清单实盘 899 篇（895 在主表、4 篇查重未入图）；
  Crossref 顺序低频核 14 篇全一致 0 不一致，两次 429 硬停；
  Semantic Scholar batch 替代核源亦 429 硬停。剩余待复核 881 篇，
  详见 docs/papers-recheck-2026-12-30-round2.md。
- 别名存疑 20 对：Ju, H 确证补全名 Hyungsik Ju 入 person_aliases
  （564 行）；余 19 对无新证据保留存疑。重名 uncertain 2 组
  （Hao Xu、Na Yan 各 1 篇离群）无新证据，保留披露不混计。
- 总量：学者 8,566（2026-12-30 应要求删除 1 名学者，见 data/person_exclusions.csv 防回潮）、师承边 2,944、合作边 40,134、论文 3,475、h-index 171。
- Magpie 未用：单位/合并判断全人工核官方页，模型无新证据可提供。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 第四圈+h-index扩围+数据质量审计）

## 本轮（实测）
- h-index 27→171 人（A53+B56+C35，导师端点+加权榜优先，带来源/日期，
  同名存疑不填；OpenAlex/Semantic Scholar API 429 改公开页检索）。
- 第四圈 18 位学者补论文 A267+B244，合并查重净增 510 入主表
  （1,708→2,218 行）；入图论文 2,977→3,475（含同 DOI 重复 12 组去重）。
- 数据质量审计：确证别名合并 563 行/474 簇（data/person_aliases.csv
  防回潮，学者 8,190+新合著者-合并=8,567）；师承边别名合并后
  2,946→2,944（重复 2 组）；重名 15 组（multiple 4 拆分入
  data/author_disambiguation.csv 34 条逐 DOI 改名、uncertain 2 标
  uncertain 节点、single 9）；单位变化确证 18 人简介已修正
  （核查 70/314，未核 244）。
- 待逐 DOI 复核：旧池约 427（本轮 Crossref 429 硬停仅核 2）+
  第四圈大部分，元数据来自 Crossref 检索 API，已披露。
- 合作边 40,151，加权覆盖 6,500 人，h-index 应用节点 171。


## 已完成（实测数字）
- 第三圈 pool3 A–D 共 381 篇（A97/B30/C101/D153）合并入
  data/papers_extra.csv：DOI/归一标题查重跳过 4 篇与既有图内重复，
  净增 377 篇（主表 1,331→1,708 行）。入图论文 2,600→2,977，
  顶会顶刊 2,570→2,949，计数覆盖学者 5,187→5,810，学者
  7,653→8,190，合作边 27,790→31,782，师承边不变 2,946。
  新增 venue：JSSC 89/TCAS-I 37/ISSCC 33/ISCAS 29/VLSI 29/
  TCAS-II 27/ESSCIRC 26/TCAD 18/RFIC 17/CICC 17/TMTT 11/DAC 11/
  DATE 11/TVLSI 10/ICCAD 5/TED 3/A-SSCC 2/ASP-DAC 2；年份
  2021:67/2022:67/2023:65/2024:45/2025:63/2026:70。
  全库 venue 前列 JSSC 591/ISSCC 393/TCAS-I 243/RFIC 216/
  ISCAS 205/CICC 199/VLSI 184/TCAS-II 172/TMTT 156/A-SSCC 155/
  ESSCIRC 155；年份 2021:318/2022:311/2023:309/2024:297/
  2025:374/2026:373（2021 前为种子圈存量、83 篇年份缺失）。
- 复核状态（元数据来自 Crossref 检索 API）：pool3 逐 DOI 已核
  一致 195/381（A 33/97、B 30/30、C 101/101、D 31/153），
  待补 A 64 + D 122 = 186 篇；旧池补核本轮已核一致 104/104，
  剩余待核 243 篇（B 15 + pool2-D 143 + pool2-C 85）。
  合计待逐 DOI 复核 429 篇，Crossref 429 多次硬停未绕，
  待限流解除补核、不一致剔除（清单 docs/papers-pool3-*.md、
  docs/papers-pool3-recheck.md）。
- venue 加权（6 档 T1=10 JSSC/ISSCC/Nature Electronics/IEDM/DAC；
  T2=7 VLSI/CICC/ESSCIRC/RFIC/IMS/TCAS-I/TMTT/TCAD/TED；T3=5
  TCAS-II/SSCL/MWTL/EDL/TVLSI/TBioCAS/A-SSCC/ISCAS/ICCAD/DATE/
  JEDS；T4=3 TPEL/TIE/TVT/TWC/TMC/TCSI/ASP-DAC/OJ-SSCS/Sensors；
  T5=2 其他 Trans/区域 CAS；T6=1 其他）：权重表+依据+披露口径入
  docs/data-model.md，排名页展示权重表。build 计算每人加权分/
  近五年加权/一作末位加权+档位与 venue 构成（覆盖 5,864 人），
  排名页新增加权/近五年加权/一作末位加权三榜与计数榜并存，
  人物卡显示加权分构成。加权 Top5：麦沛然 1,630、王志华 1,283、
  马许愿 1,213、邓伟 1,006、池保勇 849（库内覆盖、非全生涯、
  非质量排名；专题 Trans 低分=与 IC 核心相关性低、非刊物质量低）。
  venue 识别扩至专题 Trans（TPEL/TIE/TVT/TWC/TCOM/TSP/TPDS 等
  20+ 长名/缩写归一），供后续补论文，本轮未新增抓取。
- h-index：25 人表入 data/hindex.csv（name/h/source_url/
  source_label/date=2026-12-30），build 匹配 31 个节点（同名
  重复节点同值），人物卡显示 h+来源+日期，排名新增 h-index 榜
  （榜首 Chandrakasan 138、Rebeiz 110、Razavi 93；各库口径
  差异大、带来源勿裸比，聚合库同名合并风险已在来源标签标注）。
- PLL 标签清理：build 默认 fields 改为空标签，pll 仅保留
  field_tags/bios field_suggest 有证据者，5,145→1,168 人
  （净清理 3,977 个无证据默认标签），未标注领域 4,608 人；
  搜索支持「未标注」、排名新增未标注筛选，无标签不等于无方向。
- 介绍改全 IC：站点 tagline 与 README（中英）删 PLL/VCO 圈原型，
  改为全 IC 设计（模拟/RF/ADC/电源/SerDes/数字/EDA/器件）。
- 美化（无 CDN）：三页浅色编辑风（衬线标题/大数字卡片/配色
  层级/图例/导航胶囊）、移动端适配、prefers-color-scheme
  深色模式。首页默认学者从「有简介+师承边」池随机抽 +「换一位
  学者」按钮，搜索 placeholder 人名随机（中文名优先）；大数字
  改读构建 meta（学者/论文/合作边/师承边实数）。
- tree 页重做为交互式师承树（读 graph-data.js）：世代分层
  （G0–Gmax 标尺+节点世代徽章+分层连接线）、学生按毕业年份
  时序+年份/机构/关系标注、折叠展开（子节点懒渲染、大组
  50 位分页）、源头谱系按后代数排序 25 支/页分页、搜索定位
  高亮（上溯链+聚焦子树）、点击姓名跳人物卡
  （index.html?person=）、证据链接、中文名优先；含静态文本
  「Verified advisor edges: 2946」（build_text_tree.py 刷新）。
  docs/text-tree.md 文本树保留并随构建更新。
- 自测：Node DOM-stub 28/28 PASS（搜索中英/未标注/pll、随机
  学者、人物卡加权+h、两人距离、中英切换、排名加权/h/筛选、
  tree 标尺/分页/搜索/年份时序）；本机无 headless chromium/
  playwright，未做截图，改 DOM 检查+线上 HTTP 验证。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 扩论文覆盖第二圈）

## 已完成（实测数字，扩论文覆盖）
- 新增 18 位学者圈（避开上批 12 人，十二领域均衡、含中国组）：
  A Makinwa/孙楠/Pilawa-Podgurski/Carusone 156、B Chandrakasan/
  David Z. Pan/Palacios/汪玉/Deming Chen 188、C Rebeiz/Hajimiri/
  Reynaert/闵昊/Kinget 138、D 任俊彦/陈文华/康凯/王华 225，
  合计 707 篇、跨批 DOI 去重 5 后入 papers_extra 702 篇
  （build 标题查重再跳 5），入图论文 1,903→2,600，顶会顶刊
  1,873→2,570，计数覆盖学者 3,961→5,187，学者 6,569→7,653，
  合作边 19,846→27,790，师承边不变 2,946。
- venue（707 篇）：JSSC 134/TMTT 89/ISSCC 78/RFIC 60/ISCAS 46/
  TCAS-I 40/TCAD 35/CICC 34/DAC 30/ESSCIRC 27/ICCAD 23/VLSI 22/
  TCAS-II 21/ASP-DAC 21/DATE 18/TVLSI 12/A-SSCC 8/IEDM 5/TED 4；
  年份 2021:129/2022:116/2023:113/2024:100/2025:122/2026:127。
- 排名均衡性：总计数前列仍麦沛然 218/王志华 180/马许愿 163，
  本批孙楠 88、王华 83、Makinwa 73、David Z. Pan 72、陈文华 62、
  Rebeiz 59、康凯 54 进入前列，digital/eda/device/power/serdes/
  rfid 等原薄领域有了代表计数（Pan 72、汪玉 44、Palacios 18、
  Chandrakasan 37、闵昊 19）；Pilawa-Podgurski 主力 TPEL/APEC
  不在口径内仅 2 篇、Carusone 10 篇，如实反映口径边界。
  口径仍库内覆盖、非全生涯、非质量排名，覆盖仍随批次推进。
- 核实：A 156/156、C 138/138 逐 DOI 一致；B 69/188 + 协调者
  Crossref DOI-filter 补核 50 篇一致（1 处仅 cm2 上标排版差）；
  D 82/225 一致；上批 C 待补 142 篇本轮补核 57/57 一致。
  剩余待逐 DOI 复核约 B 69 + D 143 + 上批 C 85 篇，Crossref
  共享 IP 429 多次硬停未绕，元数据来自 Crossref 检索 API，
  待限流解除补核、不一致剔除（清单 docs/papers-pool2-*.md）。
- 日志 docs/papers-pool2-batchA-D.md、papers-pool2-recheckC.md。
  Magpie main 组风险清单 1 次成功（Windows 直连 group-2，
  7,534 token、68.8 秒，仅作线索）。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 补论文缺失池）

## 已完成（实测数字，补论文缺失池）
- 三批并行补 12 位学者 2021–2026 顶会顶刊论文：A Mak/Samori/Dartizio
  207、B 王志华/邓伟/刘深渊 198、C Staszewski/Hanumolu/Choi/
  Levantino/Okada/Rhee 196，跨批 DOI 去重 35 后净增 566 篇入
  data/papers_extra.csv（build 标题查重再跳过 1，实际入图 +565）。
  入图论文 1,338→1,903，顶会顶刊 1,308→1,873，计数覆盖学者
  3,328→3,961，学者 5,974→6,569，合作边 13,210→19,846，
  师承边不变 2,946。原缺失池台账 477 篇系 Crossref 相关性
  top-1000 截断低估（Mak/Dartizio/Okada/Hanumolu 精确命中散布
  至第 658–991 位），分页/按年/机构/container 定向补召回后实测
  净增 565，池已补满并超台账。
- venue：JSSC 122/TCAS-I 65/TCAS-II 63/ISSCC 50/ISCAS 49/
  VLSI 44/A-SSCC 41/RFIC 35/CICC 34/TVLSI 23/TMTT 15/
  ESSCIRC 13/ASP-DAC 9/TED 3；年份 2021:58/2022:76/2023:96/
  2024:99/2025:102/2026:135。
- 核实：A 207/207、B 198/198 逐 DOI Crossref 复核一致；
  C 54 篇有逐 DOI 记录 + 协调者补核 31 篇（3 处标题仅
  Fractional-N/Class-F 排版差异），余约 111 篇元数据来自
  Crossref 检索 API、逐 DOI 复核被 Crossref/Semantic Scholar/
  OpenAlex 共享 IP 429 阻断，待限流解除后补核（清单见
  docs/papers-pool-batchC.md），不一致者届时剔除。
- 排名（库内覆盖、非全生涯、非质量排名；本池只补 12 位学者
  及其合著者，计数对该圈偏厚）：总计数麦沛然 218/王志华 180/
  马许愿 162/邓伟 136/池保勇 117；顶会王志华 102；顶刊
  麦沛然 136；近五年麦沛然 212；学生数榜首仍刘深渊 165。
- 新增作者简介/中文名本批未新增（无证据不填）；日志
  docs/papers-pool-batchA-C.md。Magpie main 组风险清单 1 次
  成功（Windows 直连 group-2，5,496 token、72.1 秒，仅作线索）。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 Scholar 批次）

## 已完成（实测数字，Scholar 批次）
- 师承边 +57（2,889→2,946），学者 5,832→5,974，简介记录
  1,622→1,642（应用节点 1,699→1,719），中文名记录 753→761
  （应用节点 765→775），标签 trx 577/rfic 596/rfid 50。
  入图论文 1,275→1,338（新增 data/papers_extra.csv 63 篇顶会顶刊，
  Crossref 逐 DOI 核实；build_graph.py 新增 papers_extra 支持，
  按 DOI/标题与种子缓存查重），顶会顶刊论文 1,245→1,308，
  覆盖学者 3,217→3,328，合作边 12,560→13,210。
- 批次 A 缺口组 55 边（Verhelst 15/Gielen 12/Heydari 9/Han 7/
  Krishnaswamy 4/何卫锋 3/Markovic 3/董元旦 2，简介 19/中文名 8）；
  B 补论文 63 篇（JSSC 18/ISSCC 17/CICC 8/VLSI 8/A-SSCC 5 等，
  2025 年 29 篇；缺失池余约 477 篇可续补）；
  C 遗留 2 边（Tingting Shi→闵昊+闫娜共同指导明文；闵昊余 13
  候选/邓伟学生/刘深渊暂缓 17 人仍无明文）。
  Zheng Wang 简介/中文名/标签迁至 Zheng Wang (UESTC) 节点
  （与 Georgia Tech Zheng Wang 消歧）。
- 人物卡新增 Google 学术检索跳转链接（author:"姓名" OR 中文名，
  公开检索 URL，不抓取 Scholar 数据）。
- 排名变化：总计数 Staszewski 43→50、王志华 32→46、Hanumolu
  35→42、刘深渊 34→40；近五年 Staszewski/Levantino 并列 24；
  学生数榜首仍刘深渊 165。口径仍库内覆盖、非全生涯、非质量排名。
- Scholar 使用：A 线索检索 12 次、B 定向检索 10 次、C 直查 0 次
  （作者页无索引命中改普通搜索 17 次）；全程无验证码/429、
  未批量抓取、未绕过；Scholar 只作线索，事实回公开页/DOI 核实。
  日志 docs/scholar-batchA-C.md。模型网关 main 组线索 1 次成功
  （Windows 直连 group-2，6,457 token、81.9 秒，仅作线索）。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 扩批2：刘深渊硕士整表+哈工大威海）

## 已完成（实测数字，扩批2）
- 师承边 +120（2,769→2,889），学者 5,701→5,832，简介记录
  1,494→1,622（应用节点 1,557→1,699），中文名记录 629→753
  （应用节点 627→765），标签 trx 573/rfic 582/rfid 50。
  批次：A 刘深渊硕士整表新增 113 图内边（ECL Alumni 硕士类整表
  150 人，完成度 133/150=88.7%：此前已入 15 + 本批 113 + 5 人
  硕博同导师已以博士边入图；暂缓 17 人英文名空白未确证罗马名；
  证据论文库逐条核 25、ECL 整表 93，中文名 +107、简介 +106）；
  B 哈工大威海 0 边/17 学者简介+中文名（官网整表 1401 博导仅
  王晨旭、王新胜 2 人，IC 核心师资极小；候选边 2 条学位层级未明
  按先例未入；威海 ISSCC/JSSC 明确记录查无）；
  C 遗留再试 +7 边（Flynn +5 至 27、闵昊候选 Shujiang Ji
  共同指导 2 边→闵昊+闫娜、邓伟学生整表再试仍 0、闵昊余 13
  候选仍无导师明文）。
- build_graph.py：仅有简介、无论文/师承边的学者建 stub 节点入图
  （此前 15 条简介不可见，威海 17 人靠此入图；同名 Shuai Liu
  威海刘帅与复旦 Shuai Liu 消歧为 Shuai Liu (HIT-Weihai)）。
- 排名变化：学生数榜榜首刘深渊 165（原 Sangiovanni-Vincentelli
  85）；顶会顶刊各榜计数不变。日志 docs/expand2-batchA-C.md，
  协调者抽查 ECL Members 页原文一致。模型网关 main 组线索 1 次
  429 限流无产出（token 0），未重试；全部人工打开公开页核实。

# STATE — 芯谱 Silicon Genealogy（2026-12-30 扩批+排名板块）

已公开：https://github.com/ai4icer/silicon-genealogy ，
站点 https://ai4icer.github.io/silicon-genealogy/ ，
排名板块 https://ai4icer.github.io/silicon-genealogy/rankings.html 。
发布前已改写本地历史脱敏（作者统一 GitHub noreply、内部工具名替换为中性说法），
全历史隐私复扫 0 命中后才推送。

## 已完成（实测数字）
- 扩批 A–F + 排名板块（2026-12-30，选定 Steyaert 整表+邓伟康凯等，
  并入闵昊近几年顶会顶刊学生、哈工大、排名板块）：师承边 +196
  （2,573→2,769），学者 5,537→5,701，简介 +145（记录 1,494、应用节点
  1,557），中文名 +75（记录 629、应用节点 627），标签 +363
  （trx 562/rfic 574/rfid 45）。批次：A Steyaert 整表 59（Lirias CV
  PhD Theses (sup.)/(cosup.) 双源核，整表 65 条含主表已有 6，
  完成度 65/64，Reynaert→Steyaert 2006 明文入边；Crols/Borremans/
  Janssens 年份回填，Volkaerts/Tytgat/Machiels→Reynaert 改 co-advised）；
  B 中国余者 57（刘深渊 NTU 51——口径更正：国立台湾大学非东南；
  邓伟本人博士边→Okada 2012、康凯 1、吴韵秋 2、Choi 余者 2）；
  C 欧洲余者 28（Qiuting Huang 15、Samori 硕 11+co 1、Mattisson 1、
  Hua Wang 0）；D 美国缺口 36（Flynn 15、Hanumolu 11、Apsel 4+本人
  导师边、Hall 2+本人导师边、Rebeiz 2）；E 闵昊近几年顶会顶刊学生
  0 边（14 人有 2020–2026 顶会顶刊一作/合著出处但无导师明文，
  合著不作师承证据，只记候选 docs/expand-batchE.md）；
  F 哈工大（含深圳）16 边/33 简介/33 中文名（崔爱娇、宋清海、
  张狂、吴群、张海峰、肖君军、王明江等组；哈尔滨/深圳现任模拟/RF
  组近期 ISSCC/JSSC 明确记录查无，强项器件/光子/超构表面/硬件安全）。
  日志 docs/expand-batchA-F.md，协调者抽查 Lirias Reynaert (sup.) 2006
  原文一致。模型网关 main 组线索 1 次 200 秒超时无产出（token 0），
  未重试；边/简介/中文名全部人工打开公开页核实。
- 排名板块 site/rankings.html（中英双语、纯前端）：顶会+顶刊总计数/
  顶会/顶刊/近五年活跃（2021–2026）/学生数（带证据师承边）/一作/末位
  七榜，每榜 Top 100，十二领域筛选，显示中文名/译名、机构、领域、
  计数明细、年份范围，点击跳回首页人物卡（?person=）。口径明示：
  库内覆盖计数（图内论文+已核师承边）、非全生涯记录、非学术质量
  排名，同名存疑不计；方法见 docs/data-model.md。

- TRX 方向扩充批次（2026-12-30，Hill 要求优先近几年活跃、顶刊顶会都有）：
  新增 `trx` 标签（收发机，搜索 TRX/transceiver/收发机命中）534 人
  （现有学者补标 217 + 新组端点等）；师承边 +268（2,305→2,573），
  学者 5,317→5,537，简介 +69 条（记录 1,349、应用节点 1,419），
  中文名 +24 条（记录 554）。批次：A 美国 120（Buckwalter 39、
  Michigan Wentzloff 26/Afshari 19、Sen 10、Pamarti 7、Kenneth O 7 等）；
  B 欧洲 105（Pavia 33、Reynaert/Steyaert 22、Twente 16、UCD Zhu 10、
  TU Delft 9 等）；C 中国/亚洲合并 37（池保勇硕 6、陈文华硕 10、
  港科大 6、Okada 博 13、李智群 2；Zhao Zhang→Yue 争议边再次剔除）；
  D 有线 TRX 合并 6（Carusone/Sheikholeslami/任俊彦；Mostafa Ayesh
  PhD 未核实只留 MS 边）。日志 docs/trx-batchA-D.md。
  模型网关 main 组线索整理 1 次 504 未路由（held 42s、token 0），
  未重试；边/简介/中文名全部人工打开公开页核实，协调者抽查
  HKUST ICDC alumni 整表原文一致。
- 简介扩围续批+闵昊组 RFID 深挖（2026-12-30）：≥2 篇剩余 725 人
  （3 篇 198、2 篇 527）十二批全量核查，新增简介 725 条（带证据 598、
  graph-only 127），≥2 篇覆盖 385→1,110/1,110（100%，带证据 957、
  graph-only 153）；简介记录 1,280 条/应用节点 1,352。闵昊组新增
  师承边 6 条（2,299→2,305：博 3 李强/杨丰林→闵昊、许建飞→闫娜；
  硕 1 谭珺 2006；共同指导 2 杨振宇→闵昊+唐长文 2007），学者
  5,312→5,317，中文名 514→530 条，rfid 33→42 人/rfic 493 人；
  闫娜本人导师、周锋/车文毅/谈熙等查无导师措辞未入边，赵涤燹
  明确排除，张龙祥学位类型查无。日志 docs/bios-ge2b-batch.md。
  模型网关 main 组质检要点 1 次成功（Windows 直连 group-2，
  1,522 token、35.0 秒，仅作规范参考）；简介与边全部人工打开
  公开页核实，协调者抽查 3 条证据页原文一致。
- 简介扩围+RFID/RFIC+顶会顶刊批次（2026-12-30）：≥2 篇学者简介覆盖
  83→385/1,110（34.7%，本批 ≥4 篇段 282 节点新增简介 281 条，
  带证据 255、graph-only 26；剩余 725 人：3 篇 198、2 篇 527 待续）。
  新增标签 rfid（33 人）/rfic（168 人，rf 463 人并存、搜索互通）；
  RFID/RFIC 课题组扩边 +114（2,185→2,299，Durgin 26/Arbabian 31/
  Sengupta 11/清华陈文华 10/电子科大 13 等），学者 5,195→5,312，
  中文名证据 482→514 条，简介总 545 条（应用节点 607）。
  人物卡新增顶会顶刊库内计数（顶会 12 个含 A-SSCC/ISCAS、顶刊 7 个
  含 TVLSI；覆盖 3,217 人/1,245 篇，分 venue+一作/末位+年份，
  非全生涯记录、非排名，口径 docs/data-model.md 与
  docs/bios-ge2-rfid-batch.md）。模型网关 main/daily 两次 504
  未路由（token 0），全部人工打开公开页核实。
- 学者简介批次（导师端点全量，2026-12-30）：240 位导师端点 240/240 带
  中英简介（bio_zh/bio_en 各 1–2 句，data/bios.csv），238 条带公开证据
  URL、2 条 graph-only（John Charles Wright、Bin Xia 同名无法消歧），
  应用到 257 个人物节点（含 17 个同名重复节点）。领域标签按证据页核定：
  新增 288 个、修正移除 13 个，原无标签 21 位导师全部补齐；
  field_counts 现 pll 3,274/analog 326/rf 279/adc 99/power 165/
  serdes 92/digital 284/eda 368/device 444。站点人物卡显示简介+领域+
  来源链接，搜索结果带领域与简介片段，文本树显示中文短版。
  六批并行核查（docs/bios-batch.md），协调者抽查 3 条证据页原文一致。
  剩余：高频端点与 ≥2 篇学者（1,110 人）简介分批续。
- 三期第三批（Rutenbar CMU+Wong余者等定向补全，2026-12-30）：新增师承边 82 条
  （2,103→2,185），学者 5,114→5,195（stub 1,838→1,919），中文名证据
  471→482 条（本名 +6 至 465；译名 +5 至 17；应用节点 488→499，
  师承端点中文名 211→223）。
  批次：A Rutenbar CMU 期 32 + Martin D.F. Wong 13 = 45（Wong 约27人仅
  MGP/合著线索无一手措辞未入、Gang Xu 争议隐藏）；B Ken Yang 3 +
  GT Mukhopadhyay 8/Yalamanchili 10 + Palacios 补 3 + Klimeck 补 6 = 30；
  C Kinget 本人导师边 1（→Michiel Steyaert，KU Leuven 1996，Sansen 仅
  jury 非导师）+ 中科院微电子刘明 2 + Rebeiz 3 + Tentzeris 1 = 7
  （钱鹤 0、Wooley 0、Laskar 0、Kaiyuan Yang 仍无 Chair 原文 0）；
  D 译名补查 45 人填上 5（Johns 约翰斯、Makinwa 科菲·马金瓦、
  Dally 威廉 J. 达利、Steyaert 米歇尔·斯泰亚特、Lundstrom 伦德斯特姆），
  留空 40、未核查 21。
  核查日志 docs/advisor-verification-phase3c-batchA-C.md 与
  docs/name-zh-transliteration-phase3c-batchD.md；协调者抽查 Rutenbar
  组页整表原文一致。模型网关线索整理 1 次 504 未路由（token 0），
  师承边与中文名全部人工打开公开页面核实。
- 三期第二批（定向名单补全+距离功能+译名，2026-12-30）：新增师承边 205 条
  （1,898→2,103），学者 4,912→5,114（stub 1,636→1,838），中文名证据
  451→471 条（本名 +8 至 459；新增通行译名 12 条，name_zh_type 区分
  native/transliteration，站点与文本树标「译」；应用节点 467→488，
  师承端点中文名 194→211）。
  批次：A 数字/EDA 定向 74（Horowitz 27、Olukotun 7、Deming Chen 20、
  Martin D.F. Wong 13、Rutenbar UIUC 期 6、复旦徐鸿涛 1；东南数字/EDA
  查无证据 0）；B 器件定向 118（Pop 40、Palacios 25、Klimeck 28、Ye 19、
  Lundstrom 3、清华任天令 2/吴华强 1；钱鹤、中科院微电子查无可入边）；
  C 遗留余者 13（Laskar 线 6、Tentzeris 4、Rebeiz 3、Wooley 0、
  Kaiyuan Yang 仍无 Chair 原文 0）；D 译名 12（核查 89 人，图内留空 66，
  通行译名须中文出版物/教材译本证据，绝不自创音译；Tsividis 通行译名
  为希维迪斯非齐维迪斯）。
  功能：站点新增两人距离/共同祖先查询（纯前端 BFS，中英双语，方向箭头
  标注导师→学生）；自测 Gray→Tsividis→Shanthi Pavan 距离 2 步、
  Pavan 与 Allstot 共同祖先 Gray（上溯 2/1 代）；Kinget 本人导师边仍缺
  （KU Leuven 1996，未找到明确 advisor 原文），故 Kinget 与 Gray 一脉
  暂无路径——任务示例链 Gray→Tsividis→Kinget 在数据中不存在（Kinget
  非 Tsividis 学生），已按真实链验证并记录。
  核查日志 docs/advisor-verification-phase3b-batchA-C.md 与
  docs/name-zh-transliteration-phase3b-batchD.md；协调者抽查 PopLab
  Past Members 整表与 Horowitz 组页原文一致。
- 三期第一批（数字/EDA/器件，2026-12-30）：新增师承边 791 条
  （1,107→1,898），学者 4,158→4,912（stub 882→1,636），中文名证据
  385→451 条、应用节点 401→467、师承端点中文名 127→194。
  批次：A 数字/VLSI 195（Berkeley Wawrzynek 25/Asanović 23/Brayton 41、
  Stanford Dally 30/Horowitz 共导 1、UCLA Cong 32、GT Lim 35、清华 NICS 8）；
  B EDA 285（Berkeley Sangiovanni-Vincentelli 85+共导 2、UCLA Cong 补 25+1、
  UT Austin Pan 72+共导 8、Kahng 35、Michigan Markov 12+1、清华喻文健 31/
  王泽毅 11/洪先龙 1、GT Naeemi 共导 1；Brayton/Cong/Lim 整表已在 A 批，
  本批查重后只补未覆盖）；C 器件/工艺 274（Berkeley Hu 75、Stanford Wong 72
  +Saraswat/Nishi/Plummer 单例 3、MIT del Alamo 19/Antoniadis 单例 1、
  Purdue Alam 21+共导 5、GT Cressler 66/Khan 7、北大器件组 5）；
  D 二期遗留 37（Makinwa 5、VT CPES 3、Wooley 2/Laskar 5/Tentzeris 7/
  Rebeiz 7、东南/上交 8、Kaiyuan Yang 仍无 Chair 原文 0）。
  领域标签新增 digital 201/eda 262/device 282 人（pll 3,276、analog 233、
  rf 186、adc 73、power 142、serdes 79）。中文名 +66。
  核查日志 docs/advisor-verification-phase3-batchA-D.md；
  协调者抽查 Sangiovanni-Vincentelli 整表与 Stanford Wong alumni 页原文一致。
  同名提示：Khan 组 Zheng Wang（2022）≠ 电子科技大学 Zheng Wang，消歧 v2 处理。
- 二期第二批（ADC 专线+电源/SerDes，2026-12-30）：新增师承边 311 条
  （796→1,107），学者 3,883→4,158（stub 607→882），中文名证据
  366→385 条、应用节点 382→401、师承端点中文名 102→127。
  批次：A ADC 70（UT Austin Nan Sun 15、澳大 Chan/Zhu 18、Oregon State
  Temes/Moon/Mayaram 12、TU Delft Makinwa 11/Serdijn 7、Michigan Flynn 补 3、
  UCLA 2、VUB Wambacq 补 2）；B 电源 130（Berkeley Sanders 30/
  Pilawa-Podgurski 17、UT Dallas Hoi Lee 16、Michigan 9、VT CPES
  Fred Lee 一脉 22/Boroyevich 21/Qiang Li 8、GT 2、浙大 2、电子科大 1、
  东南 2）；C SerDes 67（Toronto Carusone ISL 34+本人导师 Johns 1、
  Sheikholeslami 8、UCLA Frank Chang 补 3、UIUC Hanumolu 7、USC Mike Chen 8、
  复旦任俊彦 5、Berkeley 补 1）；D 遗留 44（Wooley 早期 5、GT Laskar 4/
  Tentzeris 27+co-advisor 3、Rebeiz 补 2、Sodini/Lee 本人导师 3：
  Lee→Hodges、Sodini→Hodges+Oldham，Berkeley EECS 记录原文）。
  领域标签新增 adc/power/serdes：pll 3,276、analog 226、rf 163、
  adc 73、power 137、serdes 79。中文名 +19。
  核查日志 docs/advisor-verification-phase2b-batchA-D.md；
  协调者抽查 Sodini 学位记录与 Toronto ISL People 整表原文一致。
- 二期第一批（模拟/RF 全域，2026-12-30）：新增师承边 304 条
  （492→796），学者 3,601→3,883（新增 stub 282），中文名证据
  339→366 条、应用节点 355→382、师承端点中文名 58→102。
  批次：A Berkeley Gray 40/Meyer 18 + Stanford Murmann 46/Wooley 6
  + 本人导师 3 = 113；B MIT（Chandrakasan 27/Lee 21/Sodini 13/
  Perrott 5 等）+ Columbia Tsividis 30 = 103；C Caltech Hajimiri
  补 10/UCSD Galton 余 6 清零+Rebeiz 13/Asbeck 5/Larson 4/
  Georgia Tech 12/UT Dallas 6 = 56；D 中国六校（清华 7/复旦 9/
  电子科大 9/西电 4/东南 1/上交 2）= 32，中文名 +25。
  领域标签 fields（pll 默认/analog/rf，data/field_tags.csv）：
  analog 212 人、rf 128 人、pll 3,276 人，站点人物卡显示。
  核查日志 docs/advisor-verification-phase2-batchA-D.md；
  协调者抽查 Gray/Murmann 整表原文一致。
- 论文补全：种子 1,295 篇全部尝试，匹配 1,280 篇，入图论文 1,275 篇
  （第四切片 Crossref 顺序回收未匹配 125/140，剩余 15 未匹配，
  另 5 篇匹配但作者列表为空未入图）。
- 入图学者 4,912 人（≥2 篇者 1,110 人，含师承 stub 节点 1,636 人），
  合作边 12,560 条，机构覆盖 232 个（Crossref affiliation 回填；
  第七切片续跑 98 篇全部检查完毕、填入 29 篇/208 作者槽位，
  affiliation 未检查清零；OpenAlex 探针仍 429，约 14:04 UTC 重置）。
- 中文名 name_zh：证据记录 339 条（第六切片优先名单 220 条填上 78 人；
  第七切片目标池 412 条填上 117 人、留空 295 条；第八切片池外重建
  759 条填上 155 条/净新增 144 条、留空 604 条），应用到 355 个人物节点、
  其中师承端点 58 人，中文界面优先显示、支持中文搜索；
  留空者无确证公开证据，不按拼音猜汉字。逐条判定见
  docs/name-zh-slice6-batchA/B.md、name-zh-slice7-batch1-4.md 与
  name-zh-slice8-batch1-7.md。
  目标池口径：无中文名且姓氏拼音疑似华人者，中国机构/高产/师承端点优先，
  排除已核 220 条后取 412 条（原名单未落盘，第七切片透明重建）；
  第八切片池外口径：无中文名、姓氏拼音疑似华人、排除前两轮已核姓名、
  排除韩国机构者，共 759 条（原估计约 650 条），端点/高产优先分 7 批。
  第八切片留空主因：未找到可确证公开证据 425、非中文名 110、
  同名无法区分 66、仅缩写 3。
- 师承边已证实 **1,898 条**（三期第一批 +791；二期第二批 +311；二期第一批 +304；此前 492 条）（第七切片 91 候选全核净增 5：证实 1 / 证伪 10 /
  无法证实 47 / already_verified 33，详见 docs/advisor-verification-slice7.md；
  第六切片 88 候选全核净增 17；
  第五切片净增 147：Berkeley 五导师
  Alon/Nikolic/Muller/Boser/Nguyen 年份页整表 113、Michigan ECE
  Alumni in Academia 34；另修正存量 4 条 relation_type phd→co-advised；
  详见 docs/advisor-verification-slice5.md 与 docs/missing-labs.md）。
  第四切片时 323 条，第三切片时 224 条。
  第二切片时为 56 条：
  - L2 候选核实：23 条中证实 6 / 证伪 3 / 无法证实 14；
  - 证伪后真实边与共同指导补充 5；定向核查 23；Wikidata 线索核实 1
    （Hajimiri→Thomas H. Lee）；HKUST ICDC alumni 整表扩入 21
    （Yue/Luong 博士毕业生，协调者打开原文页核对）。
  - 核查日志：docs/advisor-verification-slice2.md；
    原始核查表 data/advisor_edges_slice2.csv（35 条），合并后 data/advisor_edges.csv（56 条）。
  - Wikidata P184：≥5 篇学者 85 人批量查返回 51 行全同名异人，本人命中 0，
    覆盖极低只作线索。
  - 抽检：协调者随机抽 6 条复核证据页（Polimi 答辩页、Caltech Razavi 页、
    HKUST alumni 表等），页面措辞均支持结论，通过 6/6；
    证据较弱一条 Juyeop Kim 已在日志标注优先复核。
- 原型：师承橙线已真正入图（site 数据 advisor_edges=56），本地服务
  index 与 graph-data.js 均 200；隐私扫描干净；文案无负面标签词。
- build_graph.py 改进：师承端点不在合作图时建 stub 人物节点；
  graph.json 含 advisor_edges；stats 含 advisor_edges_verified/stub_persons。
- L2 候选重算：52 条 inferred_candidate（未核查不入图）。

## 数据源限速记录
- OpenAlex：仍 429（共享日预算耗尽，单探针确认后停源；
  第五切片探针 Retry-After 约 04:21 UTC 重置）。
- Crossref：顺序 1 req/s 可用；第七切片 affiliation 续跑 98 篇全部
  检查完毕（填入 29 篇），未检查清零。
- 模型网关：第七切片线索整理 1 次成功（仅作线索，未作证据）；
  师承边与中文名全部人工打开公开页面核实。

## 与验收指标差距
| 指标 | 目标 | 现状 |
|---|---|---|
| 入图学者 | ≥300 | 5,317 ✅ |
| 师承边（带证据） | ≥180 | 2,305 ✅ |
| 师承抽检准确率 | ≥96%（50 条） | 关系 50/50；weak 9 条已补锚 |
| 节点展开 | <800ms | ✅ avg 0.59ms / p95 1.11ms / max 1.84ms（Node DOM-stub 计算口径，100 次；数据解析 avg 24ms） |

## 下一步
1. 师承扩边：Berkeley 其余导师同源整表、Michigan 非电路方向条目；
   Razavi 余 14 人、Galton 余 6 人待 ProQuest/faculty bio；
   Kaiyuan Yang 待 Chair 页复核；候选重算 92 条待下一轮核
   （与已核大面积重叠，新增量递减）。
2. 中文名扩覆盖：池外 759 条已核（第八切片）；三轮留空
   （142+295+604 条）待后续批次或新证据源；学生作者中文证据稀缺是主要瓶颈。
3. 剩余 15 篇未匹配（Crossref 相似度均 <0.85）；affiliation 已清零，
   OpenAlex 重置后可再回填机构轨迹。
4. 消歧 v2（机构轨迹+二度合著）。
5. 三期第三批已完成（Rutenbar CMU/Wong余者/Ken Yang/GT数字/Palacios/
   Klimeck/Kinget导师边/译名补查）。后续：Wong 线约27人待一手措辞、
   Ken Yang/Mukhopadhyay/Yalamanchili 已核子集待整表、Klimeck 缺约9人、
   钱鹤/中科院微电子其余导师、Wooley/Laskar 余者、Kaiyuan Yang Chair 页、
   译名留空40+未核查21待中文出版物证据；公开 API、申研匹配、协作模式画像。
