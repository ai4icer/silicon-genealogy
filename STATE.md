# STATE — 芯谱 MVP 第一切片（2026-12-29）

私有打磨中，未推 GitHub、未公开。

## 已完成（实测数字）
- 仓库骨架：README（中英+编辑方针）、LICENSE（MIT，数据 CC BY）、
  data/ scripts/ site/ docs/（data-model、contributing 三步治理、references）。
- 数据流水线 `scripts/build_graph.py`（fetch/build/candidates，缓存断点续跑）：
  - 种子 1,295 篇，已尝试 420 篇，匹配 380 篇，入图论文 378 篇；
  - 入图学者 1,140 人（≥2 篇者 396 人），合作边 5,170 条，机构覆盖 36 个
    （OpenAIRE 无 affiliation，机构主要来自 Crossref 批次，覆盖偏低）；
  - 方向标签来自种子 arch_technique。
- 师承：`data/advisor_edges.csv` 模板（relation_type: phd/ms/co-advised/postdoc，
  证据/置信字段齐全，暂 0 条已证实）；`data/advisor_candidates.csv` 23 条
  L2 inferred_candidate（固定首-末作者合著启发式，带 DOI 证据），未核查不入图。
- 原型 `site/index.html`：搜索→局部合作图（SVG，师承橙/合作蓝/高频协作绿图例）
  →点击重绘+人物卡，中英切换，无外部 CDN，数据内嵌 graph-data.js 可 file:// 打开。
  本地服务验证：index 与 graph-data.js 均 200。
- 隐私扫描：无服务器地址/密钥/个人信息；公开文案无负面标签词。

## 数据源实测与限速记录
- OpenAlex：共享 IP 免费日预算耗尽，429（01:43 UTC 重置）；脚本保留
  `--source openalex`，429 时硬停不重试。
- Semantic Scholar：429。DBLP：机器人校验页。Europe PMC：IC 覆盖为 0。
- Crossref：顺序请求可用（30/30 匹配，含机构），5 路并发触发 429 后停用；
  续跑建议顺序+mailto 礼貌池，或等 OpenAlex 预算重置后补机构/作者 ID。
- OpenAIRE：当前主力源，3 路并发约 2 秒/篇，匹配率约 90%（380/420），
  作者序可靠，无机构字段。

## 续跑方法
```bash
cd repo
python3 scripts/build_graph.py fetch --limit 450 --source openaire  # 剩余 875 篇
python3 scripts/build_graph.py build
python3 scripts/build_graph.py candidates
python3 -m http.server 8000 --directory site
```

## 与验收指标差距
| 指标 | 目标 | 现状 |
|---|---|---|
| 入图学者 | ≥300 | 1,140 ✅（但多为单篇作者，核心圈需精选） |
| 师承边（带证据） | ≥180 | 0 已证实 / 23 候选 ❌ 核心差距 |
| 师承抽检准确率 | ≥96%（50 条） | 未开始（无已证实边可抽） |
| 节点展开 | <800ms | 本地静态渲染，未做计时实测 |

## 下一步
1. 续跑补全剩余 875 篇（约 30 分钟），机构字段等 OpenAlex 重置后回填。
2. 师承核查：从 23 条候选 + 核心人物（Razavi/Lee/Abidi/Hajimiri 等谱系）
   定向核主页/CV/学位论文，逐条带证据入 advisor_edges.csv；Wikidata P184 作种子源。
3. 文本树视图（EDA Family Tree 式缩进树，SEO/diff 友好）——本切片未做，二期。
4. 二期生产法（Academic Connection Network 借鉴）：按实验室/学院批次生产、
   维护缺失清单、交叉核查并公开修正计数；两人距离/共同祖先查询、公开 API。
5. 消歧 v2：机构轨迹+二度合著聚类；中文名补充。
