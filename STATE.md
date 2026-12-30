# STATE — 芯谱 Silicon Genealogy（2026-12-30 三期第一批）

已公开：https://github.com/ai4icer/silicon-genealogy ，
站点 https://ai4icer.github.io/silicon-genealogy/ 。
发布前已改写本地历史脱敏（作者统一 GitHub noreply、内部工具名替换为中性说法），
全历史隐私复扫 0 命中后才推送。

## 已完成（实测数字）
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
| 入图学者 | ≥300 | 4,912 ✅ |
| 师承边（带证据） | ≥180 | 1,898 ✅ |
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
5. 三期第二批建议：Stanford Horowitz/Olukotun、UCLA Ken Yang、GT 数字组
   其余、复旦/东南数字与 EDA 组（无整表待定向名单）；UIUC EDA
   （Deming Chen/Martin Wong/Rutenbar 无整表）、复旦曾璇组；
   Stanford Pop/Palacios、Purdue Lundstrom/Klimeck/Ye、清华器件组
   （任天令/吴华强/钱鹤）、中科院微电子；Wooley/Laskar/Tentzeris/
   Rebeiz 余者与 Kaiyuan Yang Chair 页；两人距离/共同祖先、公开 API。
