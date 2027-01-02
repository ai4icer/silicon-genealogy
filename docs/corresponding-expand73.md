# 通讯作者替代来源验证 Expand73

日期：2027-01-02。基线 HEAD `30f6af7`（Expand72）。本批
两源 DergiPark 与 AJOL 均未过门（收录 0/40、标记
0/40、真值召回 0/2，含样本内脚注真值 1 篇共 0/3）；
不写 corresponding 批次表、不改主表/graph/site/
README/STATE，未 build、未 commit、未 push。判据不降，
不以首位/末位作者、邮箱、Primary Author 或
ContactPerson 类角色冒充通讯作者，只认显式
corresponding 标记字段或原文；不登录、不付费、不绕
付费墙/反爬挑战。403/429 硬停不绕：本批探针触发
403 共 6 次（ScienceOpen、ChemRxiv、Authorea、SSRN、
SciELO Search、IngentaConnect），均硬停未重试未绕行；
429 未触发。正式两源未触发 403/429。

选源说明：已验未过门源不重复（OpenAlex、Crossref、
Semantic Scholar、Europe PMC、出版方落地页、PubMed、
DOAJ、CiNii、arXiv、CORE、TechRxiv、DataCite、INSPIRE、
HAL、fatcat、OpenAIRE、BASE、Scilit、Unpaywall 标记、
Wikidata、ORCID、OSF、engrXiv、OSTI、J-STAGE、NDL、
Internet Archive、OpenCitations、zbMATH、OA PDF 脚注、
KoreaScience、Zenodo、figshare、bioRxiv、medRxiv，及
私人库脚注已入图 152 篇；Unpaywall 标记 57.1% 不批量；
Dimensions 申请待 Hill 提交未碰）。探针不可达未关闭源
本轮各重试 1 次：dblp 公开 API 返回 202 机器人检查页
（非上轮 503，仍无数据、未绕）；ScienceOpen 首页、
ChemRxiv、Authorea、SSRN 检索各 403 硬停；
Research Square 搜索 404。六者仍不据此关闭。

候选探针（均未进入正式跑批、不据此关闭，细节见请求
账目）：AMiner 仅 JS shell；X-MOL 检索页可达但已知
条目 DOI 与标题检索均 0 结果、详情重定向出版方，
无本站显式通讯字段可核；NASA ADS 仅 JS shell 且
API 需 token、无显式通讯字段证据；Lens 202 机器人
检查；Scinapse 浏览器检查页；Paperity 连接被断开；
KCI 检索页可达但 POST 参数不透明、详情字段未核实；
J-GLOBAL 503 维护；SciELO Search 403 硬停、
ArticleMeta API 无 DOI 检索（已知 code 返回 null、
doi 参数 404）；RePEc/IDEAS 与 EconPapers 详情页有
显式 corresponding 原文，但 GET 检索只返回表单/
外壳、无结果，POST 检索无可用响应，检索路线未
闭合；MPRA 已知标题精确与关键词检索均未命中已知
条目、条目页无通讯字段（仅 PDF 脚注）；Airiti
404/登录导向；Wanfang 仅 JS shell；百度学术安全
验证码硬停；Hrčak 418 机器人确认；TR Dizin 仅 JS
shell；SCIndeks/CEJSH/BazTech/ThaiJO/Redalyc 所试
路径 404；ScienceON、RISS、Dialnet、CyberLeninka、
Garuda 连接被断开；SID 重定向中转页；SSOAR 503；
EconStor 所试 API 路径 404；Érudit 机器人检查；
OpenEdition 仅 JS shell；SciELO Preprints 检索可达
但条目页无显式通讯字段、PDF 链接未暴露；Ingenta-
Connect 403 硬停；Persée 检索可达但无通讯作者
字段证据；JSTOR 客户端挑战页；Project MUSE 验证
挑战页。随后选两个此前未正式样本验证、检索路线
可闭合的公开源正式跑批：DergiPark（土耳其期刊
平台 ULAKBİM，DOI 精确检索，托管 PDF 首页脚注有
显式 Corresponding Author 标注）与 AJOL（African
Journals Online，标题关键词 AND 检索、结果含 DOI，
托管 PDF 首页脚注有显式 Corresponding Author
标注，但文章页/下载本轮 202 空响应，标记自取路线
阻断，见下）。两源收录范围分别为土耳其期刊与
非洲期刊，预期本库 IEEE 主体收录低，仍按样本
口径实测。

样本（两源共用）：自基线 HEAD 的 `data/graph.json`
论文 9,352 篇、DOI 非空且唯一 9,249 篇中，排除脚注
真值对照 2 篇后，对排序后的唯一 DOI 列表以固定种子
`random.Random(73)` 抽 40 篇（DOI 前缀 10.1109 共 37
篇、10.23919 共 3 篇；年份 2007–2026；JSSC 6、
TCAS-II 4、ISCAS/TVLSI/VLSI/TMTT 各 3、MWTL/TPEL/
OJ-SSCS 各 2，其余 12 个 venue 各 1），另加脚注真值
阳性对照 2 篇（`data/corresponding_expand49.csv`
前 2 篇，CICC 2026 与 IMS 2025，真值通讯作者分别为
Libo Qian 与 Theodore W. Callis），合计 42 篇。样本
40 篇与脚注真值表（154 行，其中 152 篇在 graph 内）
重叠 1 篇（10.1109/tcsii.2023.3292428），真值已知共
3 篇。逐篇顺序低频请求（间隔 ≥1.3 秒，诚实
User-Agent），403/429 硬停不绕。

## 主源：DergiPark，收录 0/40、标记 0/40，未过门

方法：以 DOI 精确检索（`dergipark.org.tr/en/search`
`?q=<DOI>`，免登录），解析页面内嵌 `search-initial`
JSON，hits 中 DOI 归一后与样本 DOI 精确一致才认
收录；命中者再取文章页与托管 PDF，核显式
Corresponding Author 标注。注意文章页作者星号的
title 属性为 Primary Author，不作通讯证据。方法正
对照：以已知条目 DOI 10.32322/jhsm.676820 检索
返回 total 1 且 DOI 精确一致，其托管 PDF 首页脚注
显式标注 Corresponding Author（Kadri Yıldız），
证明检索路线与标记字段可用；另以
10.17798/bitlisfen.1806088 检索 total 1 精确命中，
其文章页仅 Primary Author 星号、无 corresponding
标注，证明星号不计标记的判据已落实。

结果：样本 40 篇 total 全为 0，精确收录 **0/40
（0%，Wilson 95% 区间上限约 8.8%）**；阳性对照
2 篇同法收录 **0/2**。无记录可核，显式通讯标记
**0/40**，全 HTTP 200。即本库 IEEE/VDE 主体论文
无一收录于 DergiPark，覆盖上限构造性不足。

准确性：真值已知 3 篇（阳性对照 2 + 样本内重叠
1）均无记录，标记召回 **0/3**（阳性对照口径 0/2），
无阳性预测、精确率无定义。

结论：DergiPark 对本库样本收录 0%、无通讯标记
可取，未过门，不批量，该源关闭（除非未来其收录
范围大幅扩展至 IEEE 主体再议；PDF 脚注字段显式
合格，问题只在收录）。

## 补验源：AJOL，收录 0/40、标记 0/40，未过门

方法：AJOL 检索为分词 OR、引号 DOI 短语对已知
条目返回 No Results，DOI 不能直接精确检索；改用
标题 distinctive 词（清洗 LaTeX 后取最长 5 词、
`+词` AND）检索，结果首屏出现样本 DOI 精确字符串
才认收录；结果总数 >50 的 4 篇再以 9 词 AND 复检
（总数降至 0/0/0/2，仍无精确 DOI）。命中者本应
取文章页/PDF 核显式 Corresponding Author 脚注，
但已知条目文章页与下载本轮均返回 202 空响应
（机器人缓解），标记自取路线阻断、未绕行；故
AJOL 标记计数仅在能自取核实才计，本批无收录、
标记 **0/40**。方法正对照：以已知条目标题词
`+PMBLDCG +wind +energy +conversion` 检索返回
1 结果且 DOI 10.4314/ijest.v4i1.8s 精确一致，证明
标题 AND 检索路线可用；标记字段自取未闭合，
为本源已知限制。

结果：样本 40 篇精确 DOI 命中 **0/40（0%，Wilson
95% 区间上限约 8.8%）**；阳性对照 2 篇同法
**0/2**；全 HTTP 200（检索页）。即本库论文未见
收录于 AJOL（标题 AND 首屏口径，4 篇大结果集
已复检收窄）。

准确性：真值已知 3 篇均无精确命中，标记召回
**0/3**（阳性对照口径 0/2），无阳性预测、精确率
无定义。

结论：AJOL 对本库样本收录 0%，未过门，不批量，
该源关闭（收录构造性不足；标记自取路线 202
阻断留探针，若未来文章页可达且收录范围扩展
再议）。

## 请求账目

- 探针重试 6 次：dblp 202 机器人检查；ScienceOpen、
  ChemRxiv、Authorea、SSRN 各 403 硬停；
  Research Square 404。
- 候选探针 65 次尝试（含 DergiPark/AJOL 正对照
  探针、X-MOL 已知条目详情重定向出版方 1 次；
  其中 IDEAS POST 检索 2 次无可用响应、未计入
  站点响应；站点 403 共 6 次含重试探针 4 次与
  SciELO Search、IngentaConnect 各 1 次；连接被
  断开无响应 6 次：Paperity、ScienceON、Dialnet、
  CyberLeninka、Garuda、RISS；429 未触发）。
- DergiPark 正式跑批 42 次（全 200、total 全 0）。
- AJOL 正式跑批 42 次 + 大结果集复检 4 次
  （全 200、精确 DOI 全无）。
- 总计 159 次尝试。原始逐篇响应与样本存私有工作
  目录（未入仓；公开文档不含 ORCID iD、邮箱等
  个人标识）。

## 距 80% 判据的差距

- 当前带标记 152/9,352（1.6%，出版方脚注提取，
  基线 HEAD 口径），80% 判据需 ≥7,482 篇，差约
  78.4 个百分点、约 7,330 篇。
- 本轮 DergiPark 与 AJOL（均收录 0/40）未补齐
  缺口，两源关闭。后续靠 CORE 配额恢复后查、
  Dimensions 获批后 200 DOI 样本验证、逐篇脚注
  核实，以及 dblp/ScienceOpen/Research Square/
  SSRN/ChemRxiv/Authorea 等探针不可达候选在可达
  时再验，RePEc/EconPapers 检索路线闭合后亦可
  正式验证；另可评估官方 API 路线（如 IEEE Xplore
  API 需注册 key，须维护者决定）。不降判据、不拿
  首/末位、Primary Author 或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：选源限于未验公开源范围，
抽样、检索与计数均为确定性对照，无模型判断
空间，派模型只会增加往返成本。结论由上述实测
数字直接得出。
