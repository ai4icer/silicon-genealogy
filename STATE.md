# STATE — 芯谱 Silicon Genealogy（2026-12-30 公开）

已公开：https://github.com/ai4icer/silicon-genealogy ，
站点 https://ai4icer.github.io/silicon-genealogy/ 。
发布前已改写本地历史脱敏（作者统一 GitHub noreply、内部工具名替换为中性说法），
全历史隐私复扫 0 命中后才推送。

## 已完成（实测数字）
- 论文补全：种子 1,295 篇全部尝试，匹配 1,155 篇，入图论文 1,150 篇
  （OpenAIRE 续跑 875 篇匹配 771；Crossref 顺序补充 missed 144 篇，
  第 5 篇触发 429 按纪律停该源，回收 4 篇；剩余 140 篇未匹配）。
- 入图学者 3,156 人（≥2 篇者 993 人，含师承 stub 节点 108 人），
  合作边 11,531 条，机构覆盖 41 个（OpenAlex 仍 429，affiliation 回填放弃待重置）。
- 师承边已证实 **224 条**（目标 180，超 44；第三切片实验室批次整表扩入，
  抽检 50 条 pass 41/weak 9/fail 0，争议边 Zhao Zhang→Yue 已剔除；
  详见 docs/advisor-verification-slice3.md 与 docs/missing-labs.md）。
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
- OpenAlex：仍 429（单探针确认后放弃，不重试）。
- Crossref：顺序请求第 5 篇 429，停源；OpenAIRE 为主力且已跑完种子。
- 模型网关：main/research 组多次 HTTP 504（网关未路由），本切片无模型产出入边，
  师承边全部人工打开公开页面核实。

## 与验收指标差距
| 指标 | 目标 | 现状 |
|---|---|---|
| 入图学者 | ≥300 | 3,156 ✅ |
| 师承边（带证据） | ≥180 | 224 ✅ |
| 师承抽检准确率 | ≥96%（50 条） | 关系 50/50；年份严格锚定 41/50 |
| 节点展开 | <800ms | ✅ avg 0.59ms / p95 1.11ms / max 1.84ms（Node DOM-stub 计算口径，100 次；数据解析 avg 24ms） |

## 下一步
1. 师承扩边：按实验室批次整表核（导师主页 alumni 页一页多条），
   优先 Abidi/Choi/Mak/Chi/Iizuka 学生名单、Razavi alumni（需 advisor 措辞页）、
   52 条新 L2 候选逐条核；Staszewski/Samori/Levantino/Mak/Martins/Chi/
   Zhihua Wang/Okada/Iizuka 本人导师待找写明导师的公开页。
2. 剩余 140 篇未匹配：Crossref/OpenAlex 限速解除后顺序补；机构 affiliation 回填。
3. 消歧 v2（机构轨迹+二度合著）；weak 9 条年份锚定补证。
4. 二期生产法：按实验室/学院批次、缺失清单、交叉核查公开修正计数；
   两人距离/共同祖先、公开 API。
