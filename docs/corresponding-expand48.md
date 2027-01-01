# 通讯作者替代来源验证 Expand48

日期：2027-01-01。基线 HEAD 5cb87ae。本批只写本文，不改 `data/corresponding.csv`、不改采集脚本、不改主表/graph/site，未 build，未 commit，未 push。判据不降，不以首位/末位作者冒充通讯作者。

## 样本与方法

- 样本：复用 Expand47 从 `data/papers_extra.csv` 有 DOI 行等距抽出的 20 篇（CICC/IEDM/ISCAS/ISSCC/JSSC/TCAS-I/TCAS-II/TED/TMTT/TPEL/TVLSI/VLSI，2021–2026，113 位作者），与 OpenAlex 同批 3/20（15%）做同篇对照。披露：这是复用上轮等距样本、非本轮新抽，目的是可比性。
- 顺序低频请求（间隔约 1.1 秒），429 硬停该来源、不绕行，换其他来源继续。来源逐条标注，原始记录在私有工作目录 `expand48_corresponding_sample.json` 与 `expand48_corresponding_probe.log`（未入仓）。

## 各来源结果（同批 20 篇）

| 来源 | 请求结果 | 查到论文 | 带通讯标记论文 | 作者字段 |
|---|---|---:|---:|---|
| Semantic Scholar API | 首请求 429，硬停 | 未测 | 未测 | 文档字段中 `authors` 默认为 authorId+name，可选 url/hIndex 等，无 corresponding 标记字段 |
| Crossref REST | 首请求 429，硬停 | 未测 | 未测 | Schema 5.5（2026）才新增 `corresponding-author` 角色，存量 IEEE 存入大概率无此标记；须待限流解除后下一轮复测，不得据此预估覆盖 |
| Europe PMC REST（core） | 20/20 HTTP 200 | 0/20 | 0/20（0%） | 生物医学库，不收录本批 IEEE IC 论文，路线不适用 |
| Unpaywall REST `z_authors.is_corresponding` | 20/20 HTTP 200 | 20/20 | **9/20（45%）**，113 位作者中标记 9 人 | author_position/is_corresponding/raw_author_name/raw_affiliation_strings |
| OpenCitations Meta | 20/20 HTTP 200 | 14/20 | 0/20（0%） | 仅作者字符串，无通讯标记 |

对照：OpenAlex 同批 3/20（15%）。Unpaywall 9 篇与 OpenAlex 3 篇交集 2 篇（`10.1109/tcsi.2026.3716602`、`10.1109/jssc.2021.3102602`），OpenAlex 独有 1 篇（`10.1109/ted.2026.3738079`），两源并集 10/20（50%）。

## 准确性核查（未通过验证，不得直接批量采信）

- Unpaywall 标记的 9 人**全部是第一作者**（author_position=first，9/9）。IEEE 论文脚注通讯作者常见为 PI/末位作者，全首位模式是系统性存疑信号，不能排除「存入时以首位作者为联系人」的口径与论文脚注不一致。
- 出版社落地页核查：抽 `10.1109/tpel.2020.3035150` 的 DOI 落地页，返回空响应体（202）、无可读文本；对该篇、`10.1109/jssc.2021.3102602`、`10.1109/ted.2024.3461670` 做公开检索，均未找到对应论文的通讯作者声明。结果：9 篇标记中**证实 0、证伪 0、未核实 9**，准确性未知。
- 来源独立性：Unpaywall 官方数据格式文档标注 `z_authors` 为 Deprecated、不持续更新，并建议改用 OpenAlex authorships；Unpaywall 与 OpenAlex 为同一团队/同一数据库的旧格式层。因此 45% 不是独立于 OpenAlex 的新证据，更像旧快照口径下更宽松的标记，批量前必须先过准确性门。

## 结论：哪个可批量、距 80% 还差多少

- 技术上可批量的只有 Unpaywall（20/20 成功、字段明确、免费），但**准确性门未过前不建议批量写入**：先抽至少 30 篇有标记论文，用论文首页脚注（OA PDF/出版社页人工核页）验证标记人是否与脚注一致，准确率达标后再按来源逐条标注批量；不达标则该源弃用。
- 即使 Unpaywall 45% 全量成立，按 Expand47 口径 8,236 篇估算约 3,706 篇带标记；与 OpenAlex 并集 50% 约 4,118 篇。距 ≥80%（至少 6,589 篇）仍差约 30 个百分点、约 2,471 篇。**现有公开元数据源组合达不到 80% 判据**，不得降判据或拿首位/末位冒充补齐。
- 后续路线（按优先级）：1) Unpaywall 准确性门验证；2) Crossref 限流解除后复测 Schema 5.5 `corresponding-author` 角色在 IEEE 新存入中的实际填充率（预期存量近 0、增量渐长）；3) 出版社/IEEE Xplore 页与 OA 全文脚注抽取（落地页本轮为空响应，须换合规路径小批验证）；4) Semantic Scholar 无此字段、Europe PMC/OpenCitations 本批 0 覆盖，三者不再投入。
- 当前通讯作者覆盖率维持 Expand47 口径如实披露：0/8,236（0%），本批未改任何数据表。
- 本批未用 Magpie：确定性 API 请求、字段计数与文档核查，无模型判断空间；事实以 API 返回与官方文档为准，模型线索不作证据。
