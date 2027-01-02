# 通讯作者替代来源验证 Expand63

日期：2027-01-02。基线 HEAD `df23669`。本批两源均未过门，不写
corresponding 批次表、不改主表。判据不降，不以首位/末位作者冒充通讯
作者，不以邮箱推断通讯作者。

已验未过门源不重复（OpenAlex `is_corresponding` 填充率 15%、Unpaywall
准确率 57.1%、Crossref 角色与 TDM/link、Europe PMC 元数据与全文、
Semantic Scholar 无通讯标记字段、OpenCitations、OpenAIRE、fatcat、HAL、
BASE API 需 IP 注册被拒、INSPIRE-HEP、DataCite、CORE 配额 429、
TechRxiv、arXiv、CiNii、DOAJ 收录 0/40、出版方脚注已入图 152 篇）。
Dimensions 免费访问申请待提交，本批未碰。

## 主源：出版方 DOI 落地页（IEEE Xplore 为主），正文可达 0/10，未过门

样本：自 `data/graph.json` 论文 8,796 篇、DOI 唯一 8,693 篇中，排除
脚注真值对照 2 篇后以固定种子 `random.Random(63)` 抽 20 篇（DOI 前缀
10.1109 共 18 篇、10.1145 共 2 篇；年份 2009–2026；含 TVLSI/JSSC/
ASP-DAC 各 2，EDL/TBioCAS/IMS/TCAS-I/ISSCC/CICC/SSCL/ESSCIRC/TMTT/
TCAS-II/MWTL/ISCAS/TED 等各 1），另备脚注真值阳性对照 2 篇
（`data/corresponding_expand49.csv` 前 2 篇，CICC 2026 与 IMS 2025，
真值通讯作者分别为 Libo Qian 与 Theodore W. Callis），计划合计 22 篇。

方法：逐篇顺序低频请求（间隔 2 秒）`https://doi.org/<doi>`，诚实
User-Agent 标识研究用途，跟随重定向至出版方落地页，不登录、不执行
反爬挑战脚本、不换 UA 重试；扫描正文中的 corresponding author /
correspondence / corresponding 标记（邮箱仅作诊断计数，不作判据）。
403/429 硬停不绕。

结果：实际请求 10/22 篇后硬停。

- 前 9 篇均为 IEEE：doi.org 302 重定向至
  `ieeexplore.ieee.org/document/<id>/`，终页 HTTP 202、正文一律
  2,055 字节的 AWS WAF JavaScript 挑战页（含 `AwsWafIntegration`
  挑战脚本与 "verify that you're not a robot" 提示，9/9 命中），
  无文章标题、无 DOI 字符串、无作者信息，corresponding 类标记
  0/9。202 不是文章正文，属反爬墙。
- 第 10 篇为 ACM（ASP-DAC 2021，`10.1145/3394885.3431614`）：302 至
  `dl.acm.org` 后 HTTP 403（Cloudflare "Just a moment..." 挑战页），
  按规则硬停，余下 12 篇（样本 10 篇 + 阳性对照 2 篇）未请求。

即落地页正文可达 **0/10**（IEEE 0/9），显式通讯标记 **0/10**；
阳性对照 2 篇因硬停未请求，召回未测（不记为 0/2）。须如实区分：
本批证明的是程序化直达落地页被反爬墙挡住，未测得人工浏览器打开时
页面本身是否含通讯标记；但批量采集若要穿过 WAF/Cloudflare 挑战，
即属绕反爬，超出本任务护栏，故该路线在现约束下不可用，关闭
（除非出版方提供官方公开 API 或明确许可的机器可读入口再议）。

## 补验源：NCBI E-utilities / PubMed，收录 1/40、标记 0/40，未过门

落地页不可达后补验一个公开 API 源，二选一取 PubMed（免 key、DOI
精确检索、XML 结构确定；ORCID 需逐记录抓 contributors 且请求量
不可控，未选）。

样本：同一种子 `random.Random(63)` 抽 40 篇（前 20 篇与落地页样本
相同；DOI 前缀 10.1109 共 38 篇、10.1145 共 2 篇；含 ISCAS 5、
JSSC 4、CICC/TMTT 各 3、TVLSI/IMS/ISSCC/ASP-DAC/ESSCIRC/TCAS-II/
TED 各 2 等），另加脚注真值阳性对照同上 2 篇，及方法正对照 1 篇
已知被 PubMed 收录的 DOI `10.1038/s41586-021-03819-2`（Nature 2021）。

方法：逐篇顺序低频请求（间隔 1 秒）E-utilities `esearch`
（`"<doi>"[doi]` 精确检索），命中者 `efetch` 取 XML，核
`ArticleId[IdType=doi]` 精确一致，扫描显式 corresponding author
标记；electronic address 与邮箱仅作诊断计数，不作判据。
403/429 硬停不绕（本批未触发）。

结果：

- 样本精确收录 **1/40（2.5%）**：唯一命中为 TBioCAS 2021 一篇
  （PMID 34043513，DOI 精确一致，作者 4 人），XML 中显式
  corresponding 标记 0、electronic address 0、邮箱 0。其余 39 篇
  esearch 均返回空。通讯标记覆盖 **0/40（0%）**。
- 阳性对照 2 篇均未被 PubMed 收录，标记召回 **0/2**、无阳性预测
  （精确率无定义）。
- 方法正对照命中（PMID 34265844，DOI 精确一致，作者 34 人），
  证明 DOI 检索本身可用、低命中是收录缺失而非检索失效；该记录
  XML 中显式 corresponding 标记仍为 0、electronic address 为 0，
  仅作者单位串内含 2 处邮箱样式字符串——按判据邮箱不作通讯
  证据，即 PubMed 返回的元数据模式本身不含显式通讯作者指定。

结论：PubMed 对本库收录 2.5%、通讯标记 0%，且无显式通讯字段，
未过门，不批量，该源关闭。

## 请求账目

- 落地页：逻辑请求 10（doi.org 302 ×10 + 出版方终页 ×10，其中
  IEEE 202 挑战页 ×9、ACM 403 ×1 后硬停），计划 22 篇中 12 篇
  未请求。
- PubMed：HTTP 请求 45（esearch 43 + efetch 2），全 200。
- 原始响应存私有工作目录（未入仓）。

## 距 80% 判据的差距

- 当前带标记 152/8,796（1.7%，出版方脚注提取，见 STATE.md），80%
  判据需 ≥7,037 篇，差约 78.3 个百分点、约 6,885 篇。
- 本轮落地页（正文可达 0/10）与 PubMed（标记 0/40）均未补齐缺口。
  后续靠 CORE 配额恢复后查、Dimensions 获批后 200 DOI 样本验证、
  逐篇脚注核实，不降判据、不拿首/末位或邮箱冒充。

## Magpie 说明

未用 Magpie（token 0）：抽样、字段解析与计数为确定性对照，无模型
判断空间，派模型只会增加往返成本。结论由上述实测数字直接得出。
