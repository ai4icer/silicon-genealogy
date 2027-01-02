# 通讯作者替代来源验证 Expand64

日期：2027-01-02。基线 HEAD `521c28c`。本批两源均未过门，不写
corresponding 批次表、不改主表/graph/site，未 build、未 commit、
未 push。判据不降，不以首位/末位作者冒充通讯作者，不以邮箱
推断通讯作者，不登录、不付费、不绕反爬挑战。

说明：BASE 与 Scilit 此前各轮已有探针记录（BASE API 需 IP 注册
被拒，见 Expand55 起各轮清单；Scilit API 需注册申请 token 见
Expand59、网页 Akamai 验证页见 Expand61）。本轮按正式样本口径
复验两源的现行公开面，确认结论不变后关闭，不再重复探针。

样本（两源共用）：自 `data/graph.json` 论文 8,835 篇、DOI 唯一
8,732 篇中，排除脚注真值对照 2 篇后以固定种子
`random.Random(64)` 抽 40 篇（DOI 前缀 10.1109 共 38 篇、
10.1145 与 10.23919 各 1 篇；年份 2007–2026；含 JSSC 6、
ISSCC/RFIC 各 4、CICC/TMTT 各 3、ICCAD/ASP-DAC/TCAS-I/MWTL/
ISCAS/TPEL 各 2 等），另加脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026 与
IMS 2025，真值通讯作者分别为 Libo Qian 与
Theodore W. Callis），合计 42 篇。样本与脚注真值表（154 行）
重叠 1 篇（第 40 篇 JSSC `10.1109/jssc.2024.3456566`，
真值通讯作者 Woogeun Rhee），
可作准确性交叉核对。

## 主源：BASE（Bielefeld Academic Search Engine），可用记录 0/42，未过门

方法：逐篇顺序低频请求（间隔 2 秒，诚实 User-Agent 标识研究
用途）BASE HTTP Search API
（`api.base-search.net/cgi-bin/BaseHttpSearchInterface.fcgi`，
`func=PerformSearch&query=dcidentifier:"<doi>"&format=json&hits=5`），
样本 40 篇 + 对照 2 篇全跑；另以样本第 1 篇探公开网页检索
（`www.base-search.net/Search/Results?lookfor=<doi>&type=all`）
1 次。403/429 硬停不绕（本批未触发该状态码）。

结果：

- API 42/42 均返回 HTTP 200、161–163 字节的 JSON 错误
  `{"error": "Access denied for IP address … and user agent …"}`，
  即 API 按 IP+User-Agent 注册白名单放行，未注册一律拒绝；
  无任何检索记录返回。可用记录 **0/42（0%）**，显式通讯标记
  **0/42**。须如实区分：这是访问层拒绝，BASE 索引内是否收录
  样本论文本批不可测（收录率无定义），不能报成收录 0%。
- 网页检索探针 1 次返回 Anubis 机器人挑战页（"Making sure
  you're not a bot!"，HTTP 200、正文 7,436 字节），无检索结果；
  未执行挑战脚本、未换 UA 重试，余下篇目不再逐篇请求网页端。
- 字段模式层面：BASE 以 OAI-PMH `oai_dc`（简单 Dublin Core）
  为索引基线，作者仅 `dc:creator`、其他参与者 `dc:contributor`，
  无通讯作者角色元素；其 API 检索字段（`dccreator` 等）亦无
  corresponding 类字段。即便完成 IP 注册，公开字段模式里也
  没有显式通讯标记可取，至多回到标题/作者名匹配，无增量。

准确性：已知阳性 3 篇（对照 2 篇 + 样本重叠 1 篇）均未返回
任何记录或标记，可用口径标记召回 **0/3**，无阳性预测、
精确率无定义。

结论：BASE 在「不注册」约束下可用覆盖 0/42，且字段模式无
通讯角色，未过门，该源关闭（除非未来其 API 公开免注册访问
且新增作者角色字段再议；IP 注册本身不解决字段缺失）。

## 补验源：Scilit（MDPI 旗下聚合器），网页墙 + API 需 token，未过门

方法：以样本第 1 篇探公开网页检索
（`www.scilit.com/publications?q=<doi>`）1 次；另查其公开
API 文档（`scilit.com/about/user-guide/api` 与
`docs.scilit.com`）的访问条件与 Publications 字段清单。
不注册账号、不申请 token、不绕机器人验证。

结果：

- 网页检索返回 HTTP 200 的 Akamai `bm-verify` 机器人验证
  中间页（2,772 字节，无检索结果、无论文信息），与 Expand61
  探针一致。按硬停口径未继续逐篇请求，样本其余 39 篇与对照
  2 篇未请求；可用记录 **0/1**（已尝试口径），通讯标记 0，
  收录率不可测、不报成 0/40。
- 公开元数据 API 需先注册 Scilit 账号、再邮件申请与账号及
  用量档位绑定的 token（token 鉴权 + 限流），超出本批
  「不登录」约束，未调用。
- 字段模式层面：API 文档 Publications 字段清单为 id、
  identifier、title、abstract、DOI、author_names、
  container/publisher、subjects、pub_year、keywords、
  publication_url 与引用指标等，作者只有 `author_names`
  姓名列表，**未列任何 corresponding 字段**。不能据此断言
  详情端点绝无未公开字段，但现行公开文档面无显式通讯标记
  可用；其上游主要为 Crossref/PubMed 等聚合（Expand59 已
  记录），与已验未过门的 Crossref/PubMed 同源，无预期增量。

准确性：对照与重叠阳性篇目因网页墙未请求、API 未调用，
召回未测（不记为 0/3）；本批无任何阳性预测，精确率无定义。

结论：Scilit 公开面可用覆盖 0（网页墙）、API 需注册 token
且文档字段无通讯标记，未过门，该源关闭（除非其 API 改为
免注册公开访问并在字段清单中新增通讯作者字段再议）。

## 请求账目

- BASE：API 42（样本 40 + 对照 2，全 HTTP 200 访问拒绝
  JSON）+ 网页检索探针 1（Anubis 挑战页）+ 正式跑批前
  API 探针 1（同为访问拒绝），合计 44。
- Scilit：网页检索探针 1（Akamai 验证页）+ 公开 API 文档
  读取 2 页（用户指南与 docs 首页），合计 3；样本其余
  41 篇未请求。
- 原始响应存私有工作目录（未入仓；其中出口 IP 已脱敏）。

## 距 80% 判据的差距

- 当前带标记 152/8,835（1.7%，出版方脚注提取，见 STATE.md），
  80% 判据需 ≥7,068 篇，差约 78.3 个百分点、约 6,916 篇。
- 本轮 BASE（可用 0/42）与 Scilit（可用 0/1、API 需 token
  且无通讯字段）均未补齐缺口，两源关闭。后续靠 CORE 配额
  恢复后查、Dimensions 获批后 200 DOI 样本验证、逐篇脚注
  核实，不降判据、不拿首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：抽样、字段解析与计数为确定性对照，
无模型判断空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
