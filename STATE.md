# STATE — 芯谱 Silicon Genealogy（2026-12-30 第六切片）

已公开：https://github.com/ai4icer/silicon-genealogy ，
站点 https://ai4icer.github.io/silicon-genealogy/ 。
发布前已改写本地历史脱敏（作者统一 GitHub noreply、内部工具名替换为中性说法），
全历史隐私复扫 0 命中后才推送。

## 已完成（实测数字）
- 论文补全：种子 1,295 篇全部尝试，匹配 1,280 篇，入图论文 1,275 篇
  （第四切片 Crossref 顺序回收未匹配 125/140，剩余 15 未匹配，
  另 5 篇匹配但作者列表为空未入图）。
- 入图学者 3,601 人（≥2 篇者 1,110 人，含师承 stub 节点 325 人），
  合作边 12,560 条，机构覆盖 216 个（Crossref affiliation 回填；
  第六切片续跑检查 560 篇后 429 硬停、填入 23 篇，剩余 98 篇未检查）。
- 中文名 name_zh：优先名单 220 条核查填上 78 人（证据 data/name_zh.csv，
  应用到 90 个人物节点、其中师承端点 45 人），中文界面优先显示、支持中文搜索；
  留空者无确证公开证据，不按拼音猜汉字。
- 师承边已证实 **487 条**（第六切片 88 候选全核净增 17；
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
- Crossref：顺序 1 req/s 可用；第六切片 affiliation 续跑检查 560 篇后
  429 硬停（affil_checked 累计 1,119，剩余 98 篇未检查），
  续跑 scripts/crossref_backfill.py affiliations。
- 模型网关：第六切片线索整理 1 次成功（仅作线索，未作证据）；
  师承边与中文名全部人工打开公开页面核实。

## 与验收指标差距
| 指标 | 目标 | 现状 |
|---|---|---|
| 入图学者 | ≥300 | 3,601 ✅ |
| 师承边（带证据） | ≥180 | 487 ✅ |
| 师承抽检准确率 | ≥96%（50 条） | 关系 50/50；weak 9 条已补锚 |
| 节点展开 | <800ms | ✅ avg 0.59ms / p95 1.11ms / max 1.84ms（Node DOM-stub 计算口径，100 次；数据解析 avg 24ms） |

## 下一步
1. 师承扩边：Berkeley 其余导师同源整表、Michigan 非电路方向条目；
   Razavi 余 14 人、Galton 余 6 人待 ProQuest/faculty bio；
   Kaiyuan Yang 待 Chair 页复核；候选重算 91 条待下一轮核。
2. 中文名扩覆盖：优先名单外（目标池 632 条）与留空 142 条待后续批次。
3. 剩余 15 篇未匹配（Crossref 相似度均 <0.85）+ 98 篇 affiliation
   未检查：限速解除后续跑。
4. 消歧 v2（机构轨迹+二度合著）。
5. 二期生产法：按实验室/学院批次、缺失清单、交叉核查公开修正计数；
   两人距离/共同祖先、公开 API。
