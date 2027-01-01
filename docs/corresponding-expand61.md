# 通讯作者替代来源验证 Expand61

日期：2027-01-02。基线为 Expand60。本批未过门，不写 corresponding 批次表、不改主表。判据不降，
不以首位/末位作者冒充通讯作者，不以邮箱推断通讯作者。
已验未过门源不重复（OpenAlex `is_corresponding` 填充率
15%、Unpaywall 准确率 57.1%、Crossref 角色 0 与 TDM/link
上限 5/48、Europe PMC 元数据 0/20 与全文 pmcid 1/40、
Semantic Scholar 无通讯标记字段、OpenCitations 0、
OpenAIRE 元数据 0/40 与全文实例上限 4/40、fatcat 元数据
0/40 与存档全文 0/40、HAL 0/40、BASE API 需 IP 注册被拒、
INSPIRE-HEP 收录 2/40 标记 0/40、DataCite 收录 0/40、
CORE 累计 5/40 配额 429、TechRxiv 精确命中 0/40、
arXiv 精确命中 2/40 通讯声明 1/40、出版方脚注已入图
152 篇）。Dimensions 免费访问申请待提交，本批未碰。

## 候选探针（各 1–4 请求，判定不可用即停、未绕过）

- **Lens 公开搜索页**：以脚注真值 DOI 查询返回 202 空响应
  （机器人挑战），无公开数据可取。
- **Scopus 公开摘要路线**：搜索表单 301 后 307 跳 Elsevier
  SSO 登录页，无免登录摘要路线。
- **Web of Science**：200 仅 JS 应用 shell，无会话取不到
  记录数据。
- **Scilit**（MDPI 旗下聚合器，收录 JSSC）：200 返回
  Akamai `bm-verify` 机器人验证页，未绕过。
- **X-MOL 文献检索**：200 但脚注真值 DOI、已知被其收录
  论文的 DOI/标题/关键词四次查询均 0 结果，检索路线
  现状不可用（正对照亦 0，非样本问题）。
- **OUCI**（乌克兰开放引文索引）：403 Cloudflare 挑战，
  硬停未绕。
- **CiteSeerX**：301 重定向至 Wayback Machine，存档搜索
  页 404，服务现状不可用。
- **AMiner**：200 仅 JS shell，无服务端记录数据；
  **Research Square** 搜索 404；**SSRN** 连接失败；
  **OSF Preprints API** 标题过滤可用（样本第 38 篇
  total=0），但预印本路线已由 arXiv/TechRxiv/HAL 三源
  低覆盖关闭，未选作主源。
- **MDPI/Frontiers 等单家 OA 出版社 HTML 页**：本样本
  DOI 前缀为 IEEE 38、ACM 1、VDE 1，MDPI/Frontiers
  构造性为 0，单家 OA 出版社路线对本库不可能支撑 80%
  判据，未选。

## 主源：CiNii Research OpenSearch API，收录 4/40、通讯标记 0/40，未过门

CiNii Research 是日本国立情报学研究所（NII）的全国学术
聚合检索，此前各轮未验（docs 无记录）。选源理由：公开
OpenSearch API 免 key、按 DOI 可查、上游汇聚 J-STAGE/
机构仓储/Crossref 类元数据，理论上可能暴露作者角色；
探针以脚注真值 DOI `10.1109/jssc.2018.2843337` 查询即
精确命中 1 条，证明其收录 IEEE 期刊论文且 DOI 检索
有效。其记录 HTML 页与全记录 JSON 端点均返回 202 空
响应（机器人挑战），按口径未绕过，结论范围限于
OpenSearch API 这一公开面。

样本沿用 Expand56 固定种子 `random.Random(56)` 抽的
40 篇、同顺序（自基线 e08fb30 的 `papers_extra.csv`
DOI 非空 7,273 篇复现，第 1/11/28 篇与 Expand56/60
文档逐一核对一致）。方法：逐篇顺序低频请求
（间隔 2.5 秒）`cir.nii.ac.jp/opensearch/all?q=<doi>&
format=json&count=5&lang=en`，只认返回条目
`dc:identifier` 中 `cir:DOI` 与样本 DOI 精确一致者；
命中者递归扫描全部键与值中的 correspond/email/contact
标记与邮箱形态字符串。403/429 硬停不绕（本批未触发，
样本 40/40 均 200）。

结果：**精确命中 4/40（10.0%）**——第 9 篇 TMTT
`10.1109/tmtt.2021.3122533`、第 13 篇 JSSC
`10.1109/jssc.2020.3012623`、第 16 篇 TCAS-II
`10.1109/tcsii.2021.3125103`、第 34 篇 TCAS-II
`10.1109/tcsii.2022.3189537`（年份字段 2021 年 1 篇、
2022 年 3 篇；2023–2026 年样本 27 篇命中 0）。其余
36 篇 `totalResults=0`。方法有效性正对照：对未命中的
第 10/15/21 篇改以完整标题查询，仍均 0 结果，证明
低命中是收录缺失、非 DOI 检索失效；4 篇命中亦证明
DOI 检索本身可用。

通讯标记：4 篇命中记录键集恒定为
`@id/@type/@value/dc:creator/dc:identifier/dc:publisher/
dc:source/dc:type/link/prism:*（刊名/ISSN/卷期页码）/
rdfs:seeAlso/title`，`dc:creator` 只有作者姓名列表
（3–7 人），无机构、无角色限定；递归扫描
correspond/email/contact 键与值、邮箱形态字符串均为
**0**。即样本通讯标记覆盖 **0/40（0%）**。

附带发现（未使用）：6 篇命中记录（样本 4 + 真值探针 2，
见下）各带 1 条 `dc:source` 链接，主机均为
`xplorestaging.ieee.org`（IEEE staging PDF 链接）。这
不是公开 OA 路线，本批未抓取、未据此取全文，原始
结果中亦只存主机名不存完整链接。

结论：CiNii Research OpenSearch API 对本库样本收录
10.0%、通讯标记 0%，未过门，不写
`data/corresponding_expand61.csv`，不批量，该源关闭
（除非其公开 API 新增作者角色/通讯字段，或全记录
端点恢复公开访问再议）。

## 准确性与请求账目

- 样本与脚注真值（`data/corresponding_expand49.csv`
  154 篇）重叠 0 篇，样本内准确性无从比对；另以 5 篇
  脚注真值 DOI 做交叉核对探针（JSSC 2018、ISSCC 2024、
  ISCAS 2026、IMS 2025、IEEE Sensors Journal 2023）：
  精确命中 2/5（JSSC 2018 与 ISSCC 2024），2 篇命中
  记录均无任何通讯标记——真值通讯作者
  Naser Pourmousavian 与 Jun Yin 均未被暴露。即该源
  对已知阳性记录的标记召回 0/2、无阳性预测（精确率
  无定义），准确性路线不成立。
- 请求数合计：CiNii OpenSearch 48（真值探针 5 + 样本
  40 + 标题正对照 3，全 200）+ CiNii 记录页/JSON
  探针 2（均 202）+ 候选探针约 18（见上，含 X-MOL
  4、Scopus 2、CiteSeerX 2，其余各 1）。原始记录在
  私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,723（1.7%，出版方脚注提取，见
  STATE.md），80% 判据需 ≥6,979 篇，差约 78.3 个
  百分点、约 6,827 篇。
- 本轮 CiNii 未补齐缺口（收录 10.0%、标记 0%），
  Lens/Scopus/WoS/Scilit/X-MOL/OUCI 等候选公开路线
  亦均不可用。后续靠 CORE 配额恢复后从样本第 6 篇
  续查、Dimensions 获批后 200 DOI 样本验证、逐篇
  脚注核实，不降判据、不拿首/末位冒充。

## Magpie 说明

本批未使用 Magpie：抽样、字段解析与计数为确定性 API
对照，无模型判断空间，派模型只会增加往返成本。结论
由上述实测数字直接得出。
